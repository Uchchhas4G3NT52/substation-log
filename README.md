# Substation Fault & Alarm Log Parser

Turns noisy feeder/relay event logs into a clean fault timeline and summary.

## Folder Structure

```text
substation-log/
├── data/
│   └── sample_feeder_fault.log
├── output/
├── src/
│   ├── parser.py
│   ├── analyzer.py
│   └── reporter.py
└── main.py
```

## Status
Work in progress — building the log parser and chatter filter.
