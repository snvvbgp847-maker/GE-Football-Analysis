# GE Football Analysis

**[Dati avanzati e avvio su Mac](MAC.md)** · La dashboard Python aggiunge le quattro integrazioni alla versione offline descritta sotto.

Edizione italiana per l’analisi video e tattica di una partita. Il file [GE_Football_Analysis.html](GE_Football_Analysis.html) funziona in locale. Salvalo con **Download raw file** e aprilo in un browser aggiornato. Non richiede connessione, server o installazione. Il modello pubblico è vuoto.

## Prima partita

1. Da LiveTag Pro esporta i tag della gara in XML Sportscode. Il file di configurazione .ltp3 non sostituisce il registro degli eventi.
2. Scegli **Importa XML**, assegna la squadra osservata, l’avversaria, il titolo e la data. Importa separatamente i file con orologi diversi.
3. In **Video ed eventi** collega un filmato locale con lo stesso montaggio. Il clic sul minuto apre l’intervallo. Il clic sul tag consente di correggere fase, direzione, secondo iniziale e finale, categoria e posizione. Con la stella selezioni gli episodi per lo staff.
4. In **Palle inattive** separa angoli, punizioni e rigori. Una clip non certifica l’assegnazione o l’esito di un rigore. Controlla eventuali ripetizioni e serie finali.
5. In **Team Studio** indica osservazioni, minuti e controesempi. In **Pre-partita** inserisci fino a tre contromisure. **Report staff** genera il riepilogo dei tag e le note. Usa la stampa di sistema per ottenere un PDF.
6. In **Archivio** esporta il backup JSON dopo ogni sessione. Le modifiche dipendono dalla memoria locale del browser, che può variare in base al percorso e al profilo. Il ripristino aggiunge solo gli ID assenti, senza sovrascrivere. I video restano esterni. Non pubblicare dati, backup o video riservati in questo repository pubblico.

## Interpretazione

- I minuti sono relativi al filmato. Ogni sessione mantiene il suo orologio. Le durate sono unioni di intervalli, senza doppio conteggio delle sovrapposizioni entro ciascuna categoria. Non equivalgono al possesso effettivo.
- I tag sono unità di codifica. Le istanze uguali in tutti i dati letti salvo ID vengono considerate duplicati. Inizio o fine mancanti, non numerici o invertiti vengono scartati. Le categorie senza tag sono indicate con un trattino.
- Le indicazioni esplicite a favore o contro hanno la precedenza sulla squadra XML. Le fasi senza squadra si intendono riferite alla squadra osservata. Per i casi dubbi verifica manualmente la direzione.
- Le coordinate pos_x e pos_y sono interpretate su un campo 105 × 68, origine in alto a sinistra. Verifica scala e orientamento del provider. Non si ricavano posizioni dal video. Il disegno su una pausa è temporaneo.
- Il CSV usa UTF-8 con BOM, punto e virgola e decimali con virgola. Il file XML per l’editor traduce le categorie in Corner, Free kick, Penalty, Shot e Goal. Imposta gli stessi nomi squadra nell’editor. Le etichette personalizzate non garantiscono la riconciliazione dei giocatori. L’XML normalizzato non è un backup integrale.
- La versione offline non esporta montaggi MP4, non calcola xG, non riconosce automaticamente i giocatori e non invia dati a servizi esterni.

## Editor video originario facoltativo

Il codice originario di [MyFootballLens](https://github.com/as13af/MyFootballLens) è separato dall’edizione italiana. Per usarlo su Mac con Python 3.11+ con Tk, FFmpeg e ffprobe, dalla radice del progetto esegui `bash GE/Avvia_editor_Mac.command`. Il programma controlla i prerequisiti, crea un ambiente Python locale e scarica le dipendenze alla prima esecuzione. Richiede accesso a Internet per questo passaggio. Per interromperlo usa Ctrl+C. L’interfaccia originale è in inglese. La compatibilità completa con macOS non è certificata.

L’editor può importare l’XML normalizzato e include funzionalità di montaggio aggiuntive. Mantieni i progetti privati fuori dai file versionati. La sola edizione HTML funziona senza dipendenze esterne. Per i test dei dati esegui `node --test GE/test.mjs` con Node 20 o successivo.

Edizione GE basata sullo schema di importazione Sportscode di MyFootballLens, © 2026 Ali Shidqie. Vedi [licenza MIT](../LICENSE) e [marchi](../TRADEMARKS.md). Nessun logo del progetto originario è usato nell’edizione GE.
