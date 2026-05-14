import requests
import datetime

INPUT_FILE = "websites.txt"
OUTPUT_FILE = "report.txt"
TIMEOUT = 10

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
]


def load_urls(filename):
    urls = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    urls.append(line)
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
        exit(1)
    return urls


def check_website(url):
    result = {
        "url": url,
        "reachable": False,
        "status_code": None,
        "uses_https": url.startswith("https://"),
        "headers_found": [],
        "headers_missing": [],
        "error": None,
    }

    try:
        response = requests.get(url, timeout=TIMEOUT)
        result["reachable"] = True
        result["status_code"] = response.status_code

        for header in SECURITY_HEADERS:
            if header in response.headers:
                result["headers_found"].append(header)
            else:
                result["headers_missing"].append(header)

    except requests.exceptions.ConnectionError:
        result["error"] = "Could not connect to the site."
    except requests.exceptions.Timeout:
        result["error"] = "Request timed out."
    except requests.exceptions.MissingSchema:
        result["error"] = "Invalid URL format."
    except requests.exceptions.RequestException as e:
        result["error"] = str(e)

    return result


def format_result(result):
    lines = []
    lines.append("-" * 50)
    lines.append(f"URL: {result['url']}")

    if result["error"]:
        lines.append(f"Status: UNREACHABLE - {result['error']}")
        lines.append("")
        return "\n".join(lines)

    lines.append(f"Status: {result['status_code']}")
    lines.append(f"HTTPS: {'Yes' if result['uses_https'] else 'No'}")
    lines.append("Security Headers:")

    for header in SECURITY_HEADERS:
        status = "FOUND" if header in result["headers_found"] else "MISSING"
        lines.append(f"  [{status}] {header}")

    lines.append("")
    return "\n".join(lines)


def main():
    print("Website Uptime & Security Header Checker")
    print("=" * 50)

    urls = load_urls(INPUT_FILE)
    print(f"Checking {len(urls)} website(s)...\n")

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_lines = [
        "Website Uptime & Security Header Checker",
        f"Generated: {timestamp}",
        "=" * 50,
        "",
    ]

    all_results = []

    for i, url in enumerate(urls, start=1):
        print(f"[{i}/{len(urls)}] {url}")
        result = check_website(url)
        all_results.append(result)

        formatted = format_result(result)
        print(formatted)
        report_lines.append(formatted)

    total = len(all_results)
    reachable = sum(1 for r in all_results if r["reachable"])
    fully_secure = sum(
        1 for r in all_results
        if r["reachable"] and r["uses_https"] and not r["headers_missing"]
    )

    summary = [
        "=" * 50,
        "Summary",
        "=" * 50,
        f"Total checked : {total}",
        f"Reachable     : {reachable}",
        f"Unreachable   : {total - reachable}",
        f"Fully secure  : {fully_secure}",
        "",
    ]

    print("\n".join(summary))
    report_lines.extend(summary)

    with open(OUTPUT_FILE, "w") as f:
        f.write("\n".join(report_lines))

    print(f"Report saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
