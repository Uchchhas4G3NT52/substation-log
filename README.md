# Substation Fault & Alarm Log Parser

Reads feeder, relay, and breaker event logs, groups rapid repeat alarms (chatter), and outputs a readable Markdown report and JSON summary.

## Folder Structure

```text
substation-log/
├── data/
│   └── sample_feeder_fault.log
├── output/
│   ├── report.md
│   └── report.json
├── src/
│   ├── parser.py
│   ├── analyzer.py
│   └── reporter.py
├── main.py
└── README.md
```

## How to Run

No extra packages needed—uses standard Python 3:

```bash
python main.py
```

Terminal output:

```text
Done. Status: LOCKOUT | Trips: 2
```

## Sample Output (`output/report.md`)

```markdown
# Fault Summary

- **Status:** LOCKOUT
- **Start:** 2026-12-01 14:02:11.105000
- **End:** 2026-12-01 14:02:16.450000
- **Trips:** 2

## Timeline

| Time | Feeder | Device | Event | Count | Details |
| --- | --- | --- | --- | --- | --- |
| 14:02:11.105 | FDR-04 | RELAY-50/51 | PICKUP | 3 | Overcurrent Phase B (1850 A) |
| 14:02:11.210 | FDR-04 | RELAY-50/51 | TRIP | 1 | Breaker CB-04 Opened |
| 14:02:11.250 | FDR-04 | CB-04 | STATUS | 1 | Breaker Open Confirmed |
| 14:02:16.250 | FDR-04 | RELAY-79 | RECLOSE | 1 | Auto-Reclose Shot 1 |
| 14:02:16.410 | FDR-04 | RELAY-50/51 | TRIP | 1 | Fault Persists - Breaker Opened |
| 14:02:16.450 | FDR-04 | RELAY-79 | LOCKOUT | 1 | Recloser Locked Out - Manual Reset Required |
```
