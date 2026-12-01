def group_alarms(events, window_sec=1.0):
    ordered = sorted(events, key=lambda x: x["ts"])
    grouped = []

    for ev in ordered:
        if not grouped:
            item = dict(ev)
            item["count"] = 1
            item["end_ts"] = ev["ts"]
            grouped.append(item)
            continue

        prev = grouped[-1]
        gap = (ev["ts"] - prev["end_ts"]).total_seconds()
        same_key = (
            ev["feeder"] == prev["feeder"]
            and ev["device"] == prev["device"]
            and ev["event"] == prev["event"]
        )

        if same_key and gap <= window_sec:
            prev["count"] += 1
            prev["end_ts"] = ev["ts"]
        else:
            item = dict(ev)
            item["count"] = 1
            item["end_ts"] = ev["ts"]
            grouped.append(item)

    return grouped


def summarize_fault(events, window_sec=1.0):
    timeline = group_alarms(events, window_sec=window_sec)
    if not timeline:
        return {
            "start_ts": None,
            "end_ts": None,
            "trip_count": 0,
            "status": "NO_EVENTS",
            "timeline": [],
        }

    trips = sum(e["count"] for e in timeline if e["event"] == "TRIP")
    locked_out = any(e["event"] == "LOCKOUT" for e in timeline)

    return {
        "start_ts": timeline[0]["ts"],
        "end_ts": timeline[-1]["end_ts"],
        "trip_count": trips,
        "status": "LOCKOUT" if locked_out else "CLEARED",
        "timeline": timeline,
    }
