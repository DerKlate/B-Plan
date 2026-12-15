"""Costruisce in locale l'elenco delle news più recenti per host, a partire dai
file TSV prodotti da sitemaps.py.

L'elenco delle news NON si salva nella repo: gli indirizzi delle news possono
contenere nomi di allievi o di persone (vedi CLAUDE.md §6). Va generato al momento,
in una cartella fuori dalla repo.

Uso:  python3 -I seleziona_news.py SITEMAPS_DIR N > /percorso/fuori/repo/urls_news.txt
      (N = numero di post più recenti per host; ad es. 25)
"""
import glob
import os
import sys


def main():
    sdir, n = sys.argv[1], int(sys.argv[2])
    for tsv in sorted(glob.glob(os.path.join(sdir, "*.urls.tsv"))):
        posts = []
        with open(tsv) as f:
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) == 3 and parts[0].startswith("post-sitemap"):
                    posts.append((parts[2], parts[1]))
        posts.sort(reverse=True)  # lastmod decrescente
        for _, url in posts[:n]:
            print(url)


if __name__ == "__main__":
    main()
