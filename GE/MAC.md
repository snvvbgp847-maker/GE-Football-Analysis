# GE Football Analysis sul Mac

Scarica [il progetto in ZIP](https://github.com/snvvbgp847-maker/GE-Football-Analysis/archive/refs/heads/main.zip). Estrailo e conserva l’intera cartella. Per i moduli avanzati non occorre scaricare i quattro fork né installare Git. Gli script usano il Python 3.12 separato da quello di macOS.

## 1. Conserva i dati

Nella versione privata che usavi finora apri **Archivio → Backup JSON**. Conserva il file e i video in una cartella privata, separata dal codice. Per sicurezza conserva anche il vecchio HTML e continua a usare lo stesso browser fino alla verifica del trasferimento.

## 2. Prepara il Mac

Apri Terminale. Su Apple Silicon usa [Homebrew](https://brew.sh/it/). Se non è già presente, installalo tramite il pacchetto ufficiale o il comando del sito. Segui le indicazioni finali dell’installatore. Se sono richiesti gli strumenti di sviluppo di Apple, esegui `xcode-select --install` e completa l’operazione.

Per attivare Homebrew nella finestra attuale su Apple Silicon e installare il necessario per i quattro moduli esegui

```bash
eval "$(/opt/homebrew/bin/brew shellenv)"
brew install python@3.12
python3.12 --version
```

Per l’editor avanzato di montaggio video installa anche Tk, FFmpeg e ffprobe. Il lettore video della dashboard usa il browser e funziona anche senza questo passaggio.

```bash
brew install python-tk@3.12 ffmpeg-full
python3.12 -c 'import tkinter; print(tkinter.TkVersion)'
"$(brew --prefix ffmpeg-full)/bin/ffmpeg" -version
"$(brew --prefix ffmpeg-full)/bin/ffprobe" -version
```

## 3. Avvia la dashboard

Nella finestra del Terminale scrivi `bash` seguito da uno spazio, trascina il file **GE/Avvia_GE_Mac.command** nella finestra e premi Invio. Il primo avvio richiede Internet per installare i pacchetti nell’ambiente dedicato all’interno della Libreria utente. Lascia aperto il Terminale. Se il browser non parte, visita [la dashboard locale](http://127.0.0.1:8765/). Per fermarla premi Ctrl+C nel Terminale. Ripeti il comando di avvio per riaprirla.

Per il montaggio video puoi avviare nello stesso modo **GE/Avvia_editor_Mac.command** da una seconda finestra. Usa **XML normalizzato** nella sintesi di GE e importa il risultato nell’editor originale con gli stessi nomi di squadra. L’editor ha un archivio separato e un’interfaccia inglese. La prima esecuzione richiede la rete. L’editor non è stato collaudato su macOS.

## 4. Ripristina e verifica

In **Archivio → Recupera backup** seleziona il JSON. Seleziona una sessione importata e ricollega il video da **Video ed eventi**. Il ripristino aggiunge solo gli ID assenti, quindi non sincronizza modifiche successive. Se cambi computer, profilo o porta, ripeti il trasferimento. Per conservare gli aggiornamenti crea periodicamente un nuovo backup.

Apri **Dati avanzati**. I risultati vengono ricalcolati su richiesta. Salva PNG o stampa in PDF prima di cambiare scheda.

- **Analizza sessione** raggruppa con Kloppy i tag normalizzati ed esclude le copie identiche per codice, intervallo, squadra ed etichette. I filtri agiscono sulla mappa. Per le posizioni che mancano, clicca il nome di un tag in Video ed eventi, apri Posizione sul campo, indica il punto e salva. Verifica orientamento e scala del campo.
- **StatsBomb Open Data** carica un JSON eventi locale oppure scarica per ID da una revisione fissa del fork pubblico. Il pulsante di download richiede Internet. Solo l’ID è usato nella URL. I dati di riferimento restano separati dalle sessioni. Per pubblicarli rispetta [attribuzione e logo StatsBomb](https://github.com/statsbomb/open-data#terms--conditions).
- **Prova simulata** usa le 24 gare fittizie di esempio. Per una stima reale scarica il modello CSV, sostituisci tutte le righe con i risultati di un unico campionato, seleziona il file, indica casa e ospite esattamente come nel CSV e inserisci la data della gara futura. Usa punteggi finali senza serie di rigori. Il modello considera solo date precedenti e scarta le repliche identiche di una partita. Le soglie GE di 20 gare, 3 squadre e 4 gare per ciascuna delle due squadre sono controlli minimi sul campione. Non attestano l’accuratezza delle previsioni. Non si tratta di xG dei tiri.

## Versioni e verifiche

I quattro adattatori sono inclusi nella cartella analisi. Sono state utilizzate le versioni pubblicate di mplsoccer 1.8.2, Kloppy 3.19.1 e penaltyblog 1.14.0. I dati di partita vengono letti dal fork StatsBomb Open Data. Le modifiche future nei singoli fork non sono propagate automaticamente.

- [mplsoccer](https://github.com/snvvbgp847-maker/mplsoccer/blob/95b32d1854181d579eec62ba74a33ac6ca975dc1/GE/ge_mplsoccer.py)
- [kloppy](https://github.com/snvvbgp847-maker/kloppy/blob/517b31f182e1286d4cbcba5c09225dba106a1851/GE/ge_kloppy.py)
- [open-data](https://github.com/snvvbgp847-maker/open-data/blob/672a1128b7919de4c51cec4ec331bb76a7380316/GE/ge_statsbomb.py)
- [penaltyblog](https://github.com/snvvbgp847-maker/penaltyblog/blob/d242abe94ab2caca6e078795856ad95c76ed13d3/GE/ge_penaltyblog.py)

Per eseguire i test da Terminale nella cartella principale, dopo la prima configurazione

```bash
"$HOME/Library/Application Support/GE Football Analysis/py312/bin/python" GE/analisi/test_ge.py
```

La dashboard è stata collaudata su Linux con Python 3.12 e Chromium. Il controllo dei pacchetti per Apple Silicon non equivale a una prova su un Mac fisico.
