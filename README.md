# Purdue Engineering Directory Scraper

A Python web scraper that collects **publicly available** faculty/staff directory
information from the Purdue Engineering people directory and exports it to a clean CSV.
Built and presented as part of an **Honors course** project at Purdue University
Indianapolis.

---

## What it does

Walks the public directory page-by-page (A–Z), parses each person's entry, and extracts:

`First Name` · `Last Name` · `Position` · `Department` · `Campus` · `Phone` · `Email` · `Profile URL`

A full run produces **~1,485 records**. This repo ships only a small **synthetic**
[`sample_output.csv`](sample_output.csv) with made-up placeholder people — I intentionally
do **not** publish any real harvested contact details. Aggregating a large set of
individuals' contact info, even from a public page, is a privacy consideration worth
respecting, so the sample exists only to show the output *schema*.

## How it works

| Step | Technique |
|------|-----------|
| Fetch each directory page | `requests` looping over `letter=A … Z` |
| Parse the HTML | `BeautifulSoup` (`html.parser`) locating each person's `div.row` |
| Split full names | `re` regex `[A-Z][^A-Z]*` to separate first / last names |
| Deduplicate | a `set` of seen profile URLs (people appear under multiple letters) |
| Handle missing fields | defensive `if/else` → `"N/A"` instead of crashing |
| Save | `csv.writer` with a header row and UTF-8 encoding |

## Run it

```bash
pip install -r requirements.txt
python purdue_scraper.py
# -> writes purdue_directory.csv
```

## Sample output (synthetic)

```csv
First Name,Last Name,Position,Department,Campus,Phone,Email,Profile URL
Taylor,Nguyen,Associate Professor,Computer and Information Technology,Indianapolis,(765) 555-0102,example2@purdue.edu,https://engineering.purdue.edu/Engr/People/ptProfile?resource_id=100002
```

## Notes & ethics

- Only touches **publicly accessible** directory pages — no authentication, no scraping
  behind logins.
- Uses a per-request timeout and skips pages that don't return HTTP 200.
- For heavier use I'd add a rate-limit/delay and honor `robots.txt`; this was a scoped
  academic exercise.

## Skills demonstrated

`Python` · `requests` · `BeautifulSoup` · `regex` · `csv` · HTML parsing · data
extraction/ETL · defensive error handling · OSINT-style reconnaissance

---

*Part of my B.S. in Cybersecurity (Honors) coursework at Purdue University Indianapolis.*
