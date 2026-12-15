# CLAUDE.md — Protocollo di lavoro del progetto B-Plan

Questo file viene letto da Claude all'inizio di ogni sessione. Stabilisce **come** si lavora in questa repo.
Il **cosa** (le conoscenze) sta in `brain/`.

## 1. Che cos'è B-Plan

B-Plan è la raccolta e la *coscienza* di una nuova "wave" della formazione professionale salesiana.
Il caso di studio è **CNOS-FAP Regione Piemonte**, letto in prospettiva italiana ed europea.
Lo scopo finale è **un piano in più punti** che renda evidente e praticabile l'unicità salesiana nel sistema formativo.
Il piano deve dire cosa va bene, cosa va cambiato e come.

Le priorità dichiarate dall'utente sono tre:

1. **i formatori**: chi sono, come si formano, come vivono la loro identità;
2. **i modi di stare in aula**: laboratorio, cortile e relazione educativa;
3. **le assunzioni**: quali caratteristiche cercare e come selezionare.

## 2. Architettura: brain e sotto-brain

```
brain/BRAIN.md                 ← cervello centrale: tesi, sintesi trasversale, mappa, priorità, registro consolidamenti
brain/00-glossario.md          ← sigle e termini
brain/01-identita-carisma/     ← Don Bosco, sistema preventivo, Proposta Formativa, carte, etica
brain/02-associazione/         ← struttura, governance, sedi, numeri, economia, comunicazione
brain/03-contesto-normativo/   ← IeFP Piemonte, Italia, UE, CCNL, finanziamenti
brain/04-procedure-qualita/    ← accreditamento, qualità, 231, monitoraggi, organizzazione interna
brain/05-formatori/            ← profilo, ruoli, orari, aggiornamento, identità   (PRIORITÀ)
brain/06-aula/                 ← modi di stare in aula e in laboratorio           (PRIORITÀ)
brain/07-reclutamento/         ← assunzioni, caratteristiche, selezione, ingresso (PRIORITÀ)
brain/08-allievi-esiti/        ← allievi, tenuta, successo formativo, dispersione
brain/09-benchmark/            ← altri enti, rete salesiana europea, modelli esteri
brain/10-piano/                ← il piano in più punti (output, in costruzione)
sessioni/                      ← diario di ogni sessione (il "pensiero in corso")
input/                         ← spunti, riflessioni, dialoghi dell'utente, conservati così come arrivano
fonti/REGISTRO.md              ← registro delle fonti con ID citabili
fonti/dati/                    ← dati estratti (CSV), mai dati personali
strumenti/raccolta/            ← script per raccogliere di nuovo le fonti web
```

Ogni sotto-brain ha un `BRAIN.md` con la stessa struttura (vedi §5) e può avere file di approfondimento accanto, ad esempio `02-associazione/sedi.md`.

## 3. Il ciclo di una sessione

> Regola d'oro: **durante la sessione si ragiona; il brain si modifica solo alla fine, e solo se serve.**

### Apertura
1. Leggere questo file, `brain/BRAIN.md` e l'ultima sessione in `sessioni/`.
2. Leggere i sotto-brain toccati dal tema del giorno.
3. Creare il file di sessione `sessioni/AAAA-MM-GG_Snnn_<tema>.md` dal modello in `sessioni/README.md`.

### Durante
- Gli input dell'utente (spunti, riflessioni, dialoghi, appunti) vanno salvati **così come arrivano** in `input/AAAA-MM-GG_<titolo>.md`, se sono più di qualche riga. Nel file di sessione basta un rimando.
- Il ragionamento si scrive nel file di sessione: letture, collegamenti, ipotesi, dubbi, obiezioni e proposte.
- Nuove fonti vanno in `fonti/REGISTRO.md` con un ID. I dati estratti vanno in `fonti/dati/`.
- **Non toccare `brain/`** durante la sessione. Fanno eccezione le correzioni di errori materiali, da segnalare nel file di sessione.

### Chiusura (consolidamento)
1. In fondo al file di sessione, compilare la sezione **"Proposta di consolidamento"**: per ogni sotto-brain, cosa entra, cosa cambia e cosa esce, con il tag epistemico e la fonte.
2. Il consolidamento si fa solo **se serve**, cioè se c'è conoscenza stabile: un fatto verificato, una decisione presa, un'ipotesi maturata o una domanda chiusa. Una sessione può chiudersi senza toccare il brain.
3. Claude propone e l'utente conferma, oppure dice "consolida".
4. Si applicano le modifiche, si aggiorna il **Registro consolidamenti** in `brain/BRAIN.md` e il campo "Ultimo consolidamento" di ogni sotto-brain toccato.
5. Commit con messaggio `Sxxx: <tema> — consolidamento` (oppure `Sxxx: <tema> — solo sessione`) e push sul branch di lavoro.

## 4. Tag epistemici (obbligatori nel brain)

Ogni affermazione nel brain porta un tag che dice **quanto è solida**:

| Tag | Significato | Requisito |
|-----|-------------|-----------|
| **[F]** | Fatto documentato | ID fonte, ad esempio `[F · N01]` |
| **[D]** | Dato quantitativo | ID fonte e anno di riferimento |
| **[I]** | Interpretazione, lettura | va motivata; dire di chi è (Claude o utente) |
| **[H]** | Ipotesi o proposta | da verificare o discutere; non è una decisione |
| **[U]** | Esperienza o posizione dell'utente | testimonianza interna; rimando al file in `input/` |
| **[?]** | Domanda aperta | chi o cosa può rispondere |
| **[✓]** | Decisione presa | sessione in cui è stata presa |

Non trasformare mai un [I] o un [H] in [F]. Quando un'ipotesi viene verificata, va riscritta con la nuova fonte.

## 5. Struttura standard di un sotto-brain

```
# NN · Titolo
> Scopo · Stato (embrionale / in crescita / maturo) · Ultimo consolidamento: Sxxx (data)
## 1. Cosa sappiamo          — fatti e dati [F]/[D]
## 2. Come lo leggiamo        — interpretazioni [I]
## 3. Bilancio provvisorio    — cosa funziona / cosa non funziona
## 4. Ipotesi e piste         — [H]
## 5. Domande aperte          — [?]
## 6. Collegamenti            — altri sotto-brain
```

## 6. Riservatezza (IMPORTANTE)

- **Al 15/12/2026 la repo GitHub risulta PUBBLICA.** Finché resta tale:
  - i documenti interni (area SSO Google, Drive, verbali, dati del personale) **non si copiano** nella repo; entrano solo come sintesi aggregate e non identificative, con conferma dell'utente e con il marcatore `[INT]`;
  - le riflessioni dell'utente in `input/` sono visibili a chiunque; l'utente decide cosa caricare.
- In nessun caso entrano nella repo:
  - nomi di allievi;
  - valutazioni di persone identificabili, siano formatori, dirigenti o colleghi;
  - dati personali e credenziali.
- Le persone si citano **per ruolo** ("direttore di sede", "delegato regionale"), salvo figure storiche o pubbliche citate nelle fonti carismatiche (don Bosco e simili).
- Le fonti web pubbliche si citano con l'URL. I testi integrali non si ripubblicano: solo estratti brevi e sintesi.
- Se la repo diventa privata, aggiornare questa sezione.

## 7. Raccolta fonti

- Gli script sono in `strumenti/raccolta/` (vedi il README lì).
- Si usa uno user agent onesto, uno o due secondi di pausa tra le richieste a ogni host e si rispetta `robots.txt`. Non si aggirano blocchi.
- La rete dell'ambiente cloud "Piano B" ammette solo i domini autorizzati (cnos-fap.it, cnosfap.net con i sottodomini delle sedi, afpdronero.it, regione.piemonte.it). Per un dominio nuovo bisogna chiederne l'autorizzazione.
- I documenti dell'area riservata Google (SSO) si leggono solo quando l'utente concede l'accesso. Valgono le regole del §6.

## 8. Stile

- Lingua: **italiano**. Tono analitico, rispettoso della tradizione e franco sui problemi.
- Distinguere sempre **ciò che è dichiarato** (carte, siti, statuti) da **ciò che è vissuto** (testimonianze, dati di esito). La distanza tra i due è uno degli oggetti di studio.
- Prospettiva a tre livelli: **Piemonte → Italia → Europa**.
- Brevità nel brain, ampiezza nelle sessioni.
