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
| **Macchina, fase 2-3** | Archivio dei file, invio alla macchina su conferma, generazione dei file dall'anteprima approvata | Lavorazione campione con persona presente e tempi registrati |
| **Macchina, fase 4** | Lettura dello stato reale della macchina; avvio a distanza solo con doppia conferma | Decisione documentata dopo verifica del sistema di sicurezza |
| **E-commerce** | Scheda prodotto generata da un ordine replicabile; pubblicazione idempotente; sincronizzazione catalogo e prezzo con il gestionale | Un articolo pubblicato una sola volta e coerente con il gestionale |
| **Marketing** | Fotoreportage e bozze di contenuti con coda di approvazione e pubblicazione programmata | Un contenuto approvato e programmato una sola volta |
| **Ottimizzazione basata sui dati** | Stime di tempo da storico reale, analisi degli scarti, confronto controllato tra modelli sugli stessi compiti | Riduzione misurata dei passaggi manuali e scarto tra previsto ed effettivo in calo |

## Prossimi passi (prossimi giorni)

Quattro aree da completare subito dopo il consolidamento del flusso ordini. Stato verificato sul server.

| # | Area | Stato verificato | Obiettivo | Criterio di chiusura |
|---|---|---|---|---|
| 1 | **Marketing e social con Zernio** | Non integrato | Coda di contenuti approvati e pubblicazione programmata sui canali social | Un contenuto passa da bozza ad approvazione e viene programmato una sola volta |
| 2 | **Sito web con WordPress** | [Pagina temporanea del sito](https://www.emporiodelleoccasioni.it) | Sostituire la pagina di prossima apertura con il sito del laboratorio | Il sito presenta le lavorazioni e offre un modo per contattare il laboratorio |
| 3 | **E-commerce con PrestaShop** | [Pagina temporanea dello shop](https://shop.emporiodelleoccasioni.it). Catalogo in preparazione, ordini non ancora disponibili | Pubblicare il catalogo con le opzioni di personalizzazione | Il primo prodotto personalizzabile è ordinabile e corrisponde alla scheda del gestionale |
| 4 | **Web radio e video per i social** | Non avviata | Contenuti audio e video per promuovere il laboratorio sui social | Primo contenuto video e audio pubblicato tramite il canale approvato |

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
- **Anteprima grafica indicativa**: il file di produzione in formato vettoriale è in sviluppo.
- **Dipendenza da fornitori di modelli**: l'inferenza è remota. Cambi di prezzo, disponibilità o comportamento dei modelli impattano il sistema.
- **Macchina non integrata**: oggi l'osservatore legge soltanto; il controllo resta alla persona.

## Domande aperte

- Fino a dove può arrivare l'autonomia di un agente su attività che hanno conseguenze esterne?
- Come si misura la qualità di un'anteprima o di una scheda tecnica in modo oggettivo?
- Come si garantisce che la conoscenza accumulata non contenga dati personali nel tempo?
- Quando conviene un modello più piccolo e specializzato rispetto a uno generico più capace?
