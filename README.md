# Bug Bounty Recon

Bug Bounty Recon is a lightweight web reconnaissance tool designed for bug bounty hunting and CTF environments.

It performs endpoint discovery using wordlists with multithreading and safe rate limiting.

---

## Features

- Endpoint discovery using wordlists
- Multithreaded scanning
- Automatic HTTP/HTTPS detection
- Detection of sensitive endpoints
- Rate limiting between requests
- Progress bar during scans
- Export results to JSON

---

## Installation

Clone the repository:

git clone https://github.com/c0k3r0/bugbounty-recon.git

cd bugbounty-recon

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

---

## Usage

python src/bbrecon.py \
-d example.com \
-w wordlists/endpoints.txt \
-t 1 \
-c 5 \
-H "Researcher"

---

## Example Output

[FOUND] http://target/index.php -> 200  
[FORBIDDEN] http://target/server-status -> 403

---

## Output

Results are saved in:

output/results.txt  
output/results.json

---

## Disclaimer

This tool is intended for educational purposes and authorized security testing only.
