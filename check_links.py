#!/usr/bin/env python3
"""Check HTTP(S) links from a text file, with bounded network requests."""
import argparse
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse


def check(url, timeout):
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        return 'INVALID'
    req = urllib.request.Request(url, headers={'User-Agent': 'PersonalLinkChecker/1.0'}, method='GET')
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return str(response.status)
    except urllib.error.HTTPError as exc:
        return f'HTTP {exc.code}'
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return f'ERROR {exc}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Text file with one URL per line')
    parser.add_argument('--timeout', type=float, default=10)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error('timeout must be positive')
    try:
        with open(args.input, encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.lstrip().startswith('#')]
    except OSError as exc:
        parser.exit(1, f'Error: {exc}\n')
    bad = False
    for url in urls:
        result = check(url, args.timeout)
        print(f'{result}\t{url}')
        bad |= not (result.isdigit() and 200 <= int(result) < 400)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
