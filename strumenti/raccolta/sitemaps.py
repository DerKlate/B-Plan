"""List URLs from WordPress (Yoast) sitemaps of the given hosts.

Usage: python3 -I sitemaps.py OUTDIR host1 host2 ...
Writes OUTDIR/<host>.urls.tsv with columns: sitemap_kind, url, lastmod
"""
import os
import re
import sys
import time

import requests

UA = "B-Plan-research/0.1 (+internal study)"


def get(url):
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
        time.sleep(0.5)
        return r.status_code, r.text
    except Exception as e:  # noqa: BLE001
        return 0, str(e)


def locs(xml):
    out = []
    for block in re.findall(r"<(?:url|sitemap)>(.*?)</(?:url|sitemap)>", xml, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", block, re.S)
        lm = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", block, re.S)
        if loc:
            out.append((loc.group(1).replace("&amp;", "&"), lm.group(1) if lm else ""))
    return out


def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    for host in sys.argv[2:]:
        rows = []
        status = None
        for idx in ("sitemap_index.xml", "wp-sitemap.xml", "sitemap.xml"):
            code, xml = get(f"https://{host}/{idx}")
            if code == 200 and "<loc>" in xml:
                status = idx
                break
        if not status:
            print(f"{host}\tNO-SITEMAP\t{code}")
            continue
        for sm, _ in locs(xml):
            if not sm.endswith(".xml") and "sitemap" not in sm:
                rows.append(("root", sm, ""))
                continue
            kind = re.sub(r".*/", "", sm).replace(".xml", "")
            code, sub = get(sm)
            if code != 200:
                continue
            for u, lm in locs(sub):
                rows.append((kind, u, lm))
        with open(os.path.join(outdir, f"{host}.urls.tsv"), "w") as f:
            for r in rows:
                f.write("\t".join(r) + "\n")
        kinds = {}
        for k, _, _ in rows:
            kinds[k] = kinds.get(k, 0) + 1
        print(f"{host}\t{status}\t{len(rows)}\t{kinds}")


if __name__ == "__main__":
    main()
