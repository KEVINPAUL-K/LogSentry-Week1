# LogSentry — Week 1

A beginner Python authentication log parser. It reads generated login events and extracts timestamps, usernames, IP addresses and results into dictionaries.

## Ethics and legal use

Only analyse logs from systems you own or have written permission to use. Scanning or attacking systems without authorization is illegal. This project uses only generated sample logs and makes no network requests.

## Run locally

Requires Python 3. No third-party packages are needed.

```bash
python logsentry.py
python logsentry.py --show-lines
python logsentry.py path/to/auth.log
python -m unittest -v
```

The included sample has 51 lines. Of the 50 valid events, 37 are successful and 13 failed. One deliberately malformed line is skipped and counted. Run `python generate_sample.py` to regenerate the sample.

## How it works

`logsentry.py` reads the file line by line using `with open` through `Path.open`. A regular expression with named groups extracts the four fields. Valid records are stored in a list of dictionaries. Unmatched lines are counted and skipped. The summary helps verify the results against the sample.

## Demo

Run `python logsentry.py --show-lines` to view the input and summary. Run `python -m unittest -v` to verify the counts and malformed-line handling. Use screenshots of the terminal and parser for the internship submission.
