# Strumenti di raccolta delle fonti web

Script per raccogliere di nuovo, in modo ripetibile e rispettoso, le fonti pubbliche usate nel brain.

## Regole (vedi anche `CLAUDE.md` §6–7)
- **User agent onesto**: `B-Plan-research/0.1 (+internal study)`. Mai camuffarlo da browser.
- **Pausa** di almeno 1 secondo tra le richieste allo stesso host. `pfetch.py` usa un solo worker per host.
- **robots.txt rispettato**: `fetch.py` salta gli URL vietati, con stato `ROBOTS`.
- **Nessun aggiramento** di blocchi, login o limiti.
- **Domini**: l'ambiente cloud ammette solo i domini autorizzati (cnos-fap.it, cnosfap.net e sottodomini delle sedi, afpdronero.it, regione.piemonte.it). Un dominio nuovo va autorizzato dall'utente.
- **Il materiale grezzo scaricato NON entra nella repo.** Pagine e news contengono nomi di allievi e di persone. Nella repo vanno solo sintesi, dati aggregati (`fonti/dati/`) e il registro (`fonti/REGISTRO.md`). Scaricare sempre in una cartella **fuori dalla repo**.

## Requisiti
```bash
pip install requests trafilatura
```
```bash
apt-get install -y poppler-utils
```
Per i PDF scansionati (OCR), facoltativo:
```bash
apt-get install -y tesseract-ocr tesseract-ocr-ita
```

## Script
| File | Cosa fa |
|---|---|
| `sitemaps.py` | Legge le sitemap WordPress (Yoast) degli host e scrive `<host>.urls.tsv` (tipo, url, lastmod) |
| `seleziona_news.py` | Dai TSV, elenca le N news più recenti per host. L'elenco si genera al momento e non si salva nella repo |
| `fetch.py` | Scarica gli URL, salva HTML o PDF e un `.txt` con il testo estratto (trafilatura, pdftotext). Ha una cache |
| `pfetch.py` | Come `fetch.py`, ma un worker per host in parallelo e fino a 3 tentativi sugli errori di rete |

## Elenchi di URL (versionati)
| File | Contenuto |
|---|---|
| `urls_nazionali.txt` | Pagine e PDF di cnos-fap.it usati in S001 (fonti N) |
| `urls_pagine_sedi.txt` | Pagine istituzionali del sito regionale, delle 13 sedi e di AFP Dronero (fonti R, S). Senza le news |
| `urls_documenti.txt` | PDF regionali (carte, statuto, MOG, L.124, progetto educativo di Savigliano) e atti della Regione (fonti R, P) |

## Esempio di uso
```bash
OUT=/tmp/bplan_raw
```
```bash
python3 -I strumenti/raccolta/pfetch.py $OUT/naz strumenti/raccolta/urls_nazionali.txt
```
```bash
python3 -I strumenti/raccolta/pfetch.py $OUT/sedi strumenti/raccolta/urls_pagine_sedi.txt
```
```bash
python3 -I strumenti/raccolta/sitemaps.py $OUT/sitemaps cnosfap.net valdocco.cnosfap.net bra.cnosfap.net
```
```bash
python3 -I strumenti/raccolta/seleziona_news.py $OUT/sitemaps 25 > $OUT/urls_news.txt
```
```bash
python3 -I strumenti/raccolta/pfetch.py $OUT/news $OUT/urls_news.txt
```

## Note di S001
- I siti delle sedi a volte chiudono la connessione ("connection reset"). `pfetch.py` riprova.
- Il download dei media di regione.piemonte.it (P02–P04) non è riuscito in S001: va ritentato.
- La Carta d'identità europea (N04) è un PDF scansionato: per leggerla serve l'OCR (`pdftoppm` più `tesseract -l ita`).
