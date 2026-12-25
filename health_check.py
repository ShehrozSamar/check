"""Check whether a website is up.

Usage: python health_check.py https://example.com
Exit code 0 = up (HTTP 200-399), 1 = down / error.
Useful in CI pipelines and cron jobs - no third-party dependencies.
"""
import sys
import urllib.request
import urllib.error


def check(url, timeout=10):
    request = urllib.request.Request(url, headers={"User-Agent": "health-check/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except Exception as error:  # DNS, connection, timeout...
        print(f"DOWN: {url} - {error}")
        return None


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else "https://github.com"
    status = check(url)
    if status is not None and 200 <= status < 400:
        print(f"UP: {url} returned HTTP {status}")
        return 0
    if status is not None:
        print(f"DOWN: {url} returned HTTP {status}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
