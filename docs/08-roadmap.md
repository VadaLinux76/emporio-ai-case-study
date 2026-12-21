# 8. Roadmap e limiti attuali

## Dove può arrivare il sistema

Le fasi sono in ordine di dipendenza. Ogni fase si chiude solo con un collaudo su attività reali o campione.

| Fase | Obiettivo | Risultato verificabile |
|---|---|---|
| **Consolidamento** (in corso) | Stabilizzare il flusso ordini con clienti reali; registrare ogni errore e ogni attrito | Ogni ordine tracciato dall'inizio alla fine, senza passaggi fuori sistema |
| **Sicurezza e continuità** | Accesso amministrativo tramite rete privata; copia di backup fuori dal server; prova di ripristino | Ripristino completato su un ambiente di prova |
| **Gestionale a commessa** | Modulo dedicato con stati produttivi separati dallo stato economico, revisioni numerate, tempi stimati ed effettivi | Una commessa di prova attraversa tutti gli stati; il gate economico blocca la produzione |
| **Incassi riconciliati** | Verifica dell'esito dei pagamenti da fonte affidabile, registrazione idempotente nel gestionale | Casi distinti (pagato, parziale, fallito, rimborsato) con notifiche duplicate che non creano doppie registrazioni |
| **Memoria di lavoro** | Cartelle di commessa standard in archivio; procedure e lezioni riutilizzabili; l'agente propone aggiornamenti, una persona approva | Una commessa recuperata e una simile preparata riusando la conoscenza |
| **Assistente esterno via MCP** | Un assistente AI esterno crea attività per la segretaria e legge gli esiti, con permessi limitati e log di ogni chiamata | Creazione di un'attività e lettura dell'esito; ogni altra azione rifiutata |
| **Macchina, fase 2-3** | Archivio dei file, invio alla macchina su conferma, generazione dei file dall'anteprima approvata. Per il laser: software **edo-laser** in nove fasi: L0 (materiali), L1 (percorsi, G-code, guardiano, tempo) e L2 (pagina a colori) completate il 21/12/2026 ([capitolo 11](11-software-laser.md)) | Lavorazione campione con persona presente e tempi registrati |
| **Macchina, fase 4** | Lettura dello stato reale della macchina; avvio a distanza solo con doppia conferma | Decisione documentata dopo verifica del sistema di sicurezza |
| **E-commerce** | Scheda prodotto generata da un ordine replicabile; pubblicazione idempotente; sincronizzazione catalogo e prezzo con il gestionale | Un articolo pubblicato una sola volta e coerente con il gestionale |
| **Mercati esteri** | Dopo l'apertura in Italia, un mercato alla volta. Primo la **Svizzera italiana (Ticino)**: stessa lingua, prezzi in franchi, IVA svizzera e sdoganamento spiegati prima del pagamento. Poi **Austria e Germania**, con schede in tedesco e la registrazione degli imballaggi richiesta per i privati, e il resto d'Europa paese per paese, con l'IVA del paese del cliente tramite sportello unico OSS oltre la soglia europea | Primo ordine estero consegnato senza costi a sorpresa per il cliente, registrato nel gestionale e con la documentazione fiscale in ordine |
| **Stati Uniti** | Dopo l'Europa. Dal 2025 anche i pacchi piccoli dall'Europa pagano dazio, e la spedizione costa più di molti prodotti. Si parte quindi da ciò che non viaggia: file digitali per laser e stampa 3D venduti come prodotti scaricabili, e stampa su richiesta prodotta negli USA. I pezzi del laboratorio vanno solo per ordini di valore, con dazi pagati dal venditore (DDP). Negozio in inglese e in dollari, pubblicità di prova su un solo canale | Primo file digitale venduto e scaricato da un cliente americano, registrato nel gestionale; costo della pubblicità per vendita misurato |
| **Marketing** | Fotoreportage e bozze di contenuti con coda di approvazione e pubblicazione programmata | Un contenuto approvato e programmato una sola volta |
| **Ottimizzazione basata sui dati** | Stime di tempo da storico reale, analisi degli scarti, confronto controllato tra modelli sugli stessi compiti | Riduzione misurata dei passaggi manuali e scarto tra previsto ed effettivo in calo |

## Strategia commerciale (dal 19/12/2026)

- **Il canale principale è il negozio online dell'azienda**, per clienti italiani e della zona, insieme al gruppo di messaggistica in cui oggi arrivano le richieste. Il marketplace internazionale resta chiuso per ora.
- **Il marketplace serve come fonte di dati.** Tramite il servizio di analisi in abbonamento si vede quali tipi di prodotto vendono nel mondo, a che prezzo, in che stagione e con quali caratteristiche.
- **I dati del marketplace sono internazionali e in inglese.** Dicono che cosa funziona, non quanti clienti italiani lo cercano. Ogni idea si conferma quindi sul mercato locale prima di produrla: con un sondaggio nel gruppo dei clienti e, quando disponibili, con i volumi di ricerca in italiano.
- **Il risultato della ricerca è una scheda per il negozio**: nome, descrizione e prezzo IVA inclusa in italiano, categoria e stagione. Dopo l'approvazione del titolare, l'agente la crea come prodotto disattivato.
- **Dopo l'Italia, l'estero vicino.** Svizzera italiana prima, poi Austria e Germania e il resto d'Europa, un paese alla volta. Ogni mercato si apre solo dopo il controllo fiscale e degli obblighi sugli imballaggi.
- **Poi gli Stati Uniti**, partendo da file digitali e stampa su richiesta prodotta sul posto, perché dazi e costi di spedizione penalizzano gli oggetti piccoli spediti dall'Europa.
- **Prodotti senza macchina.** È in preparazione una prova con un servizio di stampa su richiesta (poster, biglietti, stampe) usando grafiche proprie, con al massimo tre prodotti e una spesa contenuta. In questa fase gli ordini si passano a mano al fornitore, e il collegamento con il gestionale si valuta dopo la prova.

## Prossimi passi (prossimi giorni)

Aree da completare subito dopo il consolidamento del flusso ordini. Stato verificato sul server.

| # | Area | Stato verificato | Obiettivo | Criterio di chiusura |
|---|---|---|---|---|
| 1 | **Marketing e social con Zernio** | Non integrato | Coda di contenuti approvati e pubblicazione programmata sui canali social | Un contenuto passa da bozza ad approvazione e viene programmato una sola volta |
| 2 | **Sito web con WordPress** | [Pagina temporanea del sito](https://www.emporiodelleoccasioni.it) | Sostituire la pagina di prossima apertura con il sito del laboratorio | Il sito presenta le lavorazioni e offre un modo per contattare il laboratorio |
| 3 | **E-commerce con PrestaShop** | [Pagina temporanea dello shop](https://shop.emporiodelleoccasioni.it). Catalogo in preparazione, ordini non ancora disponibili | Pubblicare il catalogo con le opzioni di personalizzazione; le prime schede nascono dalla ricerca di mercato confermata sul mercato locale, più una prova di prodotti stampati su richiesta | Il primo prodotto personalizzabile è ordinabile e corrisponde alla scheda del gestionale |
| 4 | **Web radio e video per i social** | Non avviata | Contenuti audio e video per promuovere il laboratorio sui social | Primo contenuto video e audio pubblicato tramite il canale approvato |
| 5 | **Ricerca di mercato in abbonamento** | Dal 24/12/2026 piano annuale del servizio di analisi del marketplace, al posto del solo credito a consumo. Il piano comprende una quota mensile di ricerche, usabile solo tramite MCP | Usare i dati del marketplace per riempire il negozio proprio, non per vendere sul marketplace. L'agente di ricerca passa all'MCP e consuma prima la quota compresa. Il credito prepagato resta come riserva, con un tetto. Una ricerca "di fine ciclo" il giorno prima del rinnovo usa la quota avanzata | La quota mensile è usata quasi tutta, la spesa extra resta sotto il tetto e ogni rapporto riporta quota usata e residua |
| 6 | **Studio Laser a crediti** | Installato in prova sulla rete del laboratorio ([capitolo 10](10-studio-laser.md)): account, crediti, lavagna, AI da attivare, richieste con codice, agenda e videochiamata | Aprirlo al pubblico con pagamento online, email, testi legali e un solo modello AI scelto dopo una prova | Un cliente esterno progetta un pezzo, prenota la chiamata e riceve il preventivo; i crediti tornano con l'incasso |

## Cose da fare prima di aprire il negozio

Stato al 19/12/2026. Il lavoro è affidato a un agente di sviluppo (Hermes) che lavora con il titolare. L'agente prepara; il titolare decide, inserisce credenziali e dati aziendali, e apre.

| # | Attività | Prepara l'agente | Decide o inserisce il titolare |
|---|---|---|---|
| 1 | **Email del negozio** | Record DNS da creare per ricevere posta e per l'autenticazione dei messaggi (SPF, DKIM, DMARC); prova di invio | Indirizzo, record su Cloudflare, credenziali SMTP |
| 2 | **Pagine legali e informative** | Strumento pronto e collaudato: crea pagine disattivate. Le pagine già presenti nel negozio sono attive con testi non approvati, da verificare. Bozze di condizioni di vendita, recesso (escluso per i prodotti personalizzati), garanzia, privacy, cookie, spedizioni, chi siamo, con le fonti normative | Dati aziendali, approvazione, controllo di un professionista |
| 3 | **Categorie** | Strumento pronto e collaudato: crea categorie disattivate. Proposta dell'albero basata sui prodotti veri e sulle ricerche di mercato | Approvazione e attivazione |
| 4 | **Spedizioni** | Modulo dell'aggregatore di spedizioni da fonte ufficiale, misure dei pacchi, ritiro in laboratorio, disattivazione dei corrieri di esempio | Account e chiave API del servizio |
| 5 | **Pagamenti** | Disattivazione dei metodi inutili, testi, ordini di prova in modalità test, poi annullati | Scelta dei metodi, account, chiavi, IBAN |
| 6 | **Rifiniture e primi prodotti** | Logo, favicon, banner cookie, email in italiano; primi prodotti creati disattivati e coerenti con il gestionale | Controllo e attivazione |
| 7 | **Apertura** | Lista di controllo finale e un ordine di prova completo | Decisione e rimozione della pagina "coming soon" |

Il sito segue la stessa strada: le pagine del laboratorio sono preparate in bozza dall'agente e pubblicate dal titolare.

Regole del lavoro:
- ogni modifica al database è preceduta da un backup;
- gli script hanno sempre una prova a vuoto prima dell'esecuzione;
- i moduli si installano solo da fonti ufficiali e dopo l'approvazione del titolare;
- l'agente non vede né scrive password, chiavi o coordinate bancarie.

## Come misurare il valore

Indicatori che il progetto si propone di misurare su dati reali, senza valori target inventati:

- tempo dal messaggio del cliente alla conferma dell'ordine;
- quota di ordini completi al primo messaggio (nessuna domanda di ritorno);
- numero di revisioni per ordine e motivo della revisione;
- tempo previsto contro tempo effettivo di lavorazione, per modulo e per tipo di lavoro;
- numero di passaggi manuali digitali eliminati;
- errori rilevati prima della produzione contro errori rilevati dopo.

## Limiti attuali

Dichiarati esplicitamente, perché sono parte del quadro:

- **Sistema giovane**: pochi giorni di esercizio. Il campione di dati è piccolo e le conclusioni statistiche sono premature.
- **Integrazioni parziali**: i pagamenti sono registrati in parte a mano; la riconciliazione automatica è in roadmap.
- **Canale WhatsApp non automatizzato**: la comunicazione con i clienti passa ancora da una persona. Un'integrazione ufficiale richiede verifiche del fornitore.
- **Backup senza copia fuori sede** e con procedura di ripristino non ancora collaudata.
- **Accesso amministrativo da completare** con una rete privata dedicata.
- **Anteprima grafica indicativa**: per i disegni a linee il file di produzione vettoriale si ottiene con il convertitore laser ([capitolo 9](09-convertitore-laser.md)); per le anteprime generate da specifica è ancora in sviluppo.
- **Dipendenza da fornitori di modelli**: l'inferenza è remota. Cambi di prezzo, disponibilità o comportamento dei modelli impattano il sistema.
- **Macchina non integrata**: oggi l'osservatore legge soltanto; il controllo resta alla persona.

## Domande aperte

- Fino a dove può arrivare l'autonomia di un agente su attività che hanno conseguenze esterne?
- Come si misura la qualità di un'anteprima o di una scheda tecnica in modo oggettivo?
- Come si garantisce che la conoscenza accumulata non contenga dati personali nel tempo?
- Quando conviene un modello più piccolo e specializzato rispetto a uno generico più capace?
