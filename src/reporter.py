import json
from pathlib import Path


def save_json(summary, out_path="output/report.json"):
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "start_ts": summary["start_ts"].isoformat() if summary["start_ts"] else None,
        "end_ts": summary["end_ts"].isoformat() if summary["end_ts"] else None,
        "trip_count": summary["trip_count"],
        "status": summary["status"],
        "timeline": [
            {
                "start_ts": item["ts"].isoformat(),
                "end_ts": item["end_ts"].isoformat(),
                "feeder": item["feeder"],
                "device": item["device"],
                "event": item["event"],
                "count": item["count"],
                "msg": item["msg"],
            }
            for item in summary["timeline"]
        ],
    }

    with open(dest, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def save_markdown(summary, out_path="output/report.md"):
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Fault Summary",
        "",
        f"- **Status:** {summary['status']}",
        f"- **Start:** {summary['start_ts']}",
        f"- **End:** {summary['end_ts']}",
        f"- **Trips:** {summary['trip_count']}",
        "",
        "## Timeline",
        "",
        "| Time | Feeder | Device | Event | Count | Details |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    for row in summary["timeline"]:
        t_str = row["ts"].strftime("%H:%M:%S.%f")[:-3]
        lines.append(
            f"| {t_str} | {row['feeder']} | {row['device']} | "
            f"{row['event']} | {row['count']} | {row['msg']} |"
        )

    with open(dest, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
