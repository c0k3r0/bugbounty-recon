# BUG BOUNTY RECOON by c0k3r0

Bug Bounty Recon is a safe reconnaissance tool designed to help security researchers discover web endpoints during bug bounty programs.

The tool performs controlled endpoint discovery with rate limiting and custom HTTP headers.

---

## Features

- Custom HTTP User-Agent for bug bounty identification
- Endpoint discovery using wordlists
- Rate limiting between requests
- Automatic result logging
- Controlled multithreading
- Detection of common sensitive endpoints (.git, .env, backups)

---

## Requirements

Python 3  
Requests library

Install dependencies:

pip install -r requirements.txt

---

## Usage

python src/bbrecon.py -d DOMAIN -w WORDLIST -t DELAY -c THREADS -H USER_AGENT

Example:

python src/bbrecon.py \
-d example.com \
-w wordlists/endpoints.txt \
-t 1 \
-c 5 \
-H "BugBountyResearcher"

---

## Arguments

-d   Target domain  
-w   Wordlist path  
-t   Delay between requests (seconds)  
-c   Number of concurrent threads  
-H   Custom User-Agent header

---

## Output

Results are automatically saved in:

output/results.txt

Example output:

https://example.com/admin -> 200  
https://example.com/api -> 403
