from src.analyzer import summarize_fault
from src.parser import load_log
from src.reporter import save_json, save_markdown


def run(log_file="data/sample_feeder_fault.log"):
    events = load_log(log_file)
    summary = summarize_fault(events, window_sec=1.0)
    save_markdown(summary, "output/report.md")
    save_json(summary, "output/report.json")
    print("Done. Status:", summary["status"], "| Trips:", summary["trip_count"])


if __name__ == "__main__":
    run()
