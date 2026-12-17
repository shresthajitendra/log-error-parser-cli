# Log Error Parser CLI

A modular Python CLI tool that streams `.log` or `.txt` files line by line, filters `WARNING`, `ERROR`, and `CRITICAL` entries, counts recurring messages, and exports a structured summary report—using **zero external dependencies**.

## Features

- **Memory-efficient streaming:** Reads log files one line at a time so even large files stay lightweight.
- **Severity filtering:** Detects `WARNING`, `ERROR`, and `CRITICAL` entries while ignoring normal `INFO`/`DEBUG` lines.
- **Line-number tracking:** Records the exact line number for every matched entry.
- **Frequency analysis:** Uses `collections.Counter` to highlight recurring warnings and errors.
- **Summary report export:** Saves a clean, human-readable report file using `pathlib`.
- **Standard library only:** No `pip install` required.

## Project Structure

```text
log-error-parser-cli/
├── main.py        # CLI entry point, streaming parser, and report generator
├── sample.log     # Sample log file for quick testing
├── reports/       # Generated summary reports (ignored by Git)
├── .gitignore
└── README.md