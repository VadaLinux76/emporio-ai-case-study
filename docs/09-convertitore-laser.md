# 9. Il convertitore laser (rast2vector)

Caso di studio su uno strumento deterministico che lavora per gli agenti e per le persone, e che è anche aperto al pubblico.

**Provalo:** [rast2vector.emporiodelleoccasioni.it](https://rast2vector.emporiodelleoccasioni.it). È gratuito e accetta PNG e JPG.

## Il problema

Molti disegni per il laser arrivano come immagini: pagine da colorare, schizzi, grafiche scaricate. Le linee hanno uno spessore. Un tracciamento classico produce un **doppio contorno**, cioè due linee parallele per ogni tratto. Il laser passerebbe quindi due volte, oppure staccherebbe una striscia sottile al posto di un taglio. Serve la **linea centrale** di ogni tratto, a linea singola, con le misure in millimetri.

Il software della macchina (Snapmaker Luban) ha anche un altro limite: **non ha i livelli**. Non distingue taglio e incisione in base al colore, come fanno altri programmi.

## Cosa fa

- Riconosce i tratti a doppio contorno e ricostruisce la linea centrale. Usa l'asse mediale, calcolato con un diagramma di Voronoi sul contorno.
- Pulisce il risultato: toglie le sbavature agli angoli, unisce i tratti attraverso gli incroci, ripristina gli spigoli vivi e tiene distinti percorsi aperti e chiusi.
- Le forme davvero piene, per esempio un anello largo, restano a due contorni: decide lo spessore della forma.
- Produce **due file separati**, uno per il taglio e uno per l'incisione, in SVG e DXF con misure in millimetri. Si può anche scegliere "tutto da tagliare" o "tutto da incidere".
- Produce un'**anteprima** con originale, risultato e sovrapposizione. Accanto c'è l'elenco numerato delle **geometrie ambigue** da controllare prima di tagliare: spessori al limite, contorni quasi chiusi, piccole forme interne.
- Verifica la **compatibilità** facendo leggere i file al parser di Luban, offline e in sola lettura, oltre a un controllo strutturale per LightBurn.
- Non manda mai niente alla macchina.

La misura dell'immagine di partenza spesso non è nota. Il convertitore la segnala come "indicativa" e si ridimensiona dopo, nel programma della macchina: chiedere la misura a ogni conversione rallentava solo il lavoro.

## Tre modi di usarlo, un solo motore

| Chi | Come | Dove finisce il lavoro |
|---|---|---|
| Il titolare, dal computer del laboratorio | Pagina web interna: tutti i formati (PNG, JPG, SVG, PDF, DXF) | Archivio del laboratorio |
| Il titolare, dal telefono | Manda il disegno alla segretaria. Lei apre un'attività per l'agente **Grafica Laser**, che converte e risponde con anteprima e file. La segretaria glieli rigira. | Archivio del laboratorio |
| Chiunque | Pagina pubblica rast2vector, solo PNG e JPG | Cartella separata, mai mescolata con il lavoro interno |

La segretaria **non converte**: delega. Questa regola tiene ogni agente nel suo mestiere, e il compito è documentato in un solo posto.

## La pagina pubblica: come è protetta

Ogni file caricato attraversa una catena di controlli **prima** della conversione:

1. **Antivirus** (ClamAV, open source, in locale) sui byte così come arrivano. Se l'antivirus non risponde il file viene rifiutato: non si converte mai senza controllo.
2. **Formato vero**: la firma del file deve essere davvero PNG o JPG e coincidere con il contenuto.
3. **Limiti**: 10 MB, 30 megapixel, poche conversioni all'ora per persona e una coda breve.
4. **Ri-codifica pulita**: l'immagine viene decodificata e salvata di nuovo come PNG. Si perdono metadati, dati in coda e qualsiasi contenuto nascosto. Restano solo i pixel e la risoluzione.

Il resto:
- **Archivio**: i file puliti e i risultati restano in una cartella a parte, con il registro dei controlli. Dei file rifiutati resta solo una riga con impronta e motivo, mai il file.
- **Isolamento**: la pagina pubblica non vede i lavori interni e non espone l'API degli agenti. I link ai risultati non si possono indovinare e le pagine non vengono indicizzate.
- **Contenitore**: il servizio gira con file system in sola lettura, senza privilegi e con limiti di memoria e processi.

## Lezioni apprese

### Il testo con i numeri lo scrive lo strumento, non il modello
Al primo collaudo l'agente Grafica Laser girava su un modello economico. La conversione era giusta, ma nel commento il modello ha scritto a memoria numeri e cartella sbagliati. Ora il testo della risposta lo genera lo strumento a partire dal risultato. L'agente lo allega così com'è e può solo aggiungere righe.
*Conseguenza:* quando una risposta contiene numeri, la deve comporre il codice.

### Pubblico per errore: decide l'indirizzo, non la buona volontà
Il percorso pubblico è stato attivato mentre la pagina era ancora pensata solo per l'uso interno. Si è rimediato in pochi minuti con una regola nel codice. Tutto ciò che arriva dal tunnel pubblico è trattato come pubblico, e solo le richieste dal computer stesso sono interne.
*Conseguenza:* uno strumento interno va scritto fin dall'inizio come se un giorno fosse raggiungibile da fuori.

### Un fornitore di modelli si ferma: lo strumento no
Il giorno del collaudo un fornitore di modelli ha smesso di rispondere. Gli agenti che lo usavano si sono fermati. Il convertitore no: è codice deterministico. L'agente Grafica Laser è stato spostato su un altro modello con una sola modifica.
*Conseguenza:* il lavoro tecnico va messo negli strumenti. L'agente coordina e può cambiare modello.

### Ri-salvare un'immagine toglie anche ciò che serve
La ri-codifica di sicurezza eliminava anche la risoluzione dichiarata, e la misura indicativa cambiava. Ora si conserva solo quel dato, controllato.
