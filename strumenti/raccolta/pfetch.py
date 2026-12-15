"""Fetcher parallelo per host: un solo worker per host (quindi richieste in serie
verso ciascun sito, con pausa), più host in parallelo, fino a 3 tentativi sugli errori di rete.

Uso:  python3 -I pfetch.py OUTDIR urls.txt
"""
import os
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # solo la cartella degli script
import fetch  # noqa: E402


def worker(outdir, urls):
    lines = []
    for u in urls:
        status, path = "?", None
        for attempt in range(3):
            status, path = fetch.fetch(u, outdir)
            if not status.startswith("ERR"):
                break
            time.sleep(3 + attempt * 3)
        line = f"{status}\t{u}\t{path or ''}"
        print(line, flush=True)
        lines.append(line)
        if status != "cached":
            time.sleep(fetch.DELAY)
    return lines


def main():
    outdir, listfile = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    by_host = defaultdict(list)
    with open(listfile) as f:
        for l in f:
            l = l.strip()
            if l and not l.startswith("#"):
                by_host[urlparse(l).netloc].append(l)
    with ThreadPoolExecutor(max_workers=max(1, len(by_host))) as ex:
        list(ex.map(lambda kv: worker(outdir, kv[1]), by_host.items()))


if __name__ == "__main__":
    main()
