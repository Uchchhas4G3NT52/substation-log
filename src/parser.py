from datetime import datetime
from pathlib import Path


def parse_line(line):
    line = line.strip()
    if not line or line.startswith("#"):
        return None

    cols = [c.strip() for c in line.split("|")]
    if len(cols) < 5:
        raise ValueError("Bad log line: " + line)

    ts = datetime.strptime(cols[0], "%Y-%m-%d %H:%M:%S.%f")
    return {
        "ts": ts,
        "feeder": cols[1],
        "device": cols[2],
        "event": cols[3],
        "msg": cols[4],
    }


def load_log(file_path):
    rows = []
    with open(Path(file_path), "r", encoding="utf-8") as f:
        for line in f:
            item = parse_line(line)
            if item:
                rows.append(item)
    return rows


if __name__ == "__main__":
    data = load_log("data/sample_feeder_fault.log")
    print("Loaded events:", len(data))
    for r in data:
        print(r["ts"], r["feeder"], r["device"], r["event"], r["msg"])
