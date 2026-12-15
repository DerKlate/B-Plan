"""Fetcher "educato": scarica URL, salva il file grezzo e il testo estratto.

Uso:  python3 -I fetch.py OUTDIR URL [URL ...]
      python3 -I fetch.py OUTDIR -f urls.txt

Regole (vedi README e CLAUDE.md §7):
- user agent onesto, mai camuffato;
- pausa tra le richieste (DELAY);
- rispetto di robots.txt (gli URL vietati sono saltati con stato ROBOTS);
- nessun tentativo di aggirare blocchi.
"""
import hashlib
import os
import re
import subprocess
import sys
import time
import urllib.robotparser
from urllib.parse import urlparse

import requests
import trafilatura

UA = "B-Plan-research/0.1 (+internal study)"
DELAY = 1.0
_ROBOTS = {}


def robots_ok(url):
    """True se robots.txt consente l'URL. None se robots.txt non è raggiungibile ora."""
    p = urlparse(url)
    base = f"{p.scheme}://{p.netloc}"
    if base not in _ROBOTS:
        try:
            r = requests.get(base + "/robots.txt", headers={"User-Agent": UA}, timeout=(20, 40))
        except Exception:  # noqa: BLE001
            return None
        rp = urllib.robotparser.RobotFileParser()
        if r.status_code == 200:
            rp.parse(r.text.splitlines())
        elif 400 <= r.status_code < 500:
            rp.parse([])  # nessun robots.txt: tutto consentito
        else:
            return None
        _ROBOTS[base] = rp
    return _ROBOTS[base].can_fetch(UA, url)


def slug(url):
    p = urlparse(url)
    s = (p.netloc + p.path).strip("/")
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s)[:150]
    h = hashlib.md5(url.encode()).hexdigest()[:6]
    return f"{s}__{h}"


def fetch(url, outdir):
    name = slug(url)
    txt_path = os.path.join(outdir, name + ".txt")
    if os.path.exists(txt_path):
        return "cached", txt_path
    allowed = robots_ok(url)
    if allowed is None:
        return "ERR robots.txt non raggiungibile", None
    if not allowed:
        return "ROBOTS", None
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=(20, 40))
    except Exception as e:  # noqa: BLE001
        return f"ERR {e.__class__.__name__}", None
    if r.status_code != 200:
        return f"HTTP {r.status_code}", None
    ctype = r.headers.get("content-type", "")
    if "pdf" in ctype or url.lower().endswith(".pdf"):
        pdf_path = os.path.join(outdir, name + ".pdf")
        with open(pdf_path, "wb") as f:
            f.write(r.content)
        subprocess.run(["pdftotext", "-layout", pdf_path, txt_path], check=False)
        if os.path.exists(txt_path):
            with open(txt_path, "r+", encoding="utf-8", errors="replace") as f:
                body = f.read()
                f.seek(0)
                f.write(f"SOURCE: {url}\nTYPE: pdf\n\n" + body)
        return f"pdf {len(r.content)//1024}KB", txt_path
    html = r.text
    with open(os.path.join(outdir, name + ".html"), "w", encoding="utf-8") as f:
        f.write(html)
    text = trafilatura.extract(html, include_links=False, include_tables=True,
                               favor_recall=True, url=url) or ""
    meta = trafilatura.extract_metadata(html)
    title = meta.title if meta and meta.title else ""
    date = meta.date if meta and meta.date else ""
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(f"SOURCE: {url}\nTITLE: {title}\nDATE: {date}\n\n{text}\n")
    return f"html {len(text)} chars", txt_path


def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    args = sys.argv[2:]
    if args and args[0] == "-f":
        with open(args[1]) as f:
            urls = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    else:
        urls = args
    for u in urls:
        status, path = fetch(u, outdir)
        print(f"{status}\t{u}\t{path or ''}", flush=True)
        if status != "cached":
            time.sleep(DELAY)


if __name__ == "__main__":
    main()
