# LogSentry — Weeks 1 and 2

## Week 2 — Detecting repeated failed logins

Run `python week2.py` to see the top five IPs and users by failure count and the IPs that meet the sliding-window rule. The fictional `sample_week2.log` includes six failures from `192.168.1.99` within 100 seconds. The first alert appears at the fifth failure.

Change `FAILURE_THRESHOLD` and `WINDOW_SECONDS` in `detector.py` to adjust the rule. Events are sorted by timestamp. Both endpoints of the window are included. Each IP receives its first qualifying alert. The optional spray rule flags failures against at least five distinct usernames in the same window.

Run `python -m pytest -v` after installing pytest with `python -m pip install pytest`. To regenerate the Week 2 log, run `python generate_week2.py`. You can also pass a local log path to `python week2.py path/to/log`.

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
