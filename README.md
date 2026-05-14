# Website Uptime & Security Header Checker

A Python script that checks if websites are up and whether they have basic security headers set.

I made this to practice working with HTTP requests and learn more about web security headers.

---

## What it does

For each URL in `websites.txt` it will:

- Check if the site is reachable and print the status code
- Check if the site uses HTTPS
- Check for these security headers:
  - `Content-Security-Policy`
  - `X-Frame-Options`
  - `X-Content-Type-Options`
  - `Strict-Transport-Security`

Results are printed to the terminal and saved to `report.txt`.

---

## How to run

Install the dependency:

```bash
pip install requests
```

Add your URLs to `websites.txt` (one per line), then run:

```bash
python checker.py
```

---

## Example output

```
Website Uptime & Security Header Checker
==================================================
Checking 3 website(s)...

[1/3] https://www.github.com
--------------------------------------------------
URL: https://www.github.com
Status: 200
HTTPS: Yes
Security Headers:
  [FOUND] Content-Security-Policy
  [FOUND] X-Frame-Options
  [FOUND] X-Content-Type-Options
  [FOUND] Strict-Transport-Security

[2/3] http://www.example.com
--------------------------------------------------
URL: http://www.example.com
Status: 200
HTTPS: No
Security Headers:
  [MISSING] Content-Security-Policy
  [MISSING] X-Frame-Options
  [FOUND] X-Content-Type-Options
  [MISSING] Strict-Transport-Security

[3/3] https://this-site-does-not-exist.com
--------------------------------------------------
URL: https://this-site-does-not-exist.com
Status: UNREACHABLE - Could not connect to the site.

==================================================
Summary
==================================================
Total checked : 3
Reachable     : 2
Unreachable   : 1
Fully secure  : 1

Report saved to report.txt
```

---

## Files

```
checker.py       - main script
websites.txt     - list of URLs to check
report.txt       - output report (generated after running)
requirements.txt - dependencies
```

---

## Requirements

- Python 3.x
- requests (`pip install requests`)

---

## Author

Davud Mustafazade  
davudmustafazade9@gmail.com
