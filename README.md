substation-log-parser/
├── data/
│   └── sample_feeder_fault.log   # Synthetic test log
├── output/                       # Generated reports go here
├── src/
│   ├── parser.py                 # Reads raw lines into Python dictionaries
│   ├── analyzer.py               # Removes chatter & builds the fault timeline
│   └── reporter.py               # Saves clean Markdown and JSON summaries
├── main.py                       # Runs the full pipeline
└── README.md                     # Explains the problem, setup, and example output
