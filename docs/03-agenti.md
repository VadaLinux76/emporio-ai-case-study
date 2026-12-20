# 3. Gli agenti

Sei agenti, ciascuno con un dominio, un set di strumenti e punti di controllo umani espliciti.

| Agente | Ruolo | Strumenti | Cosa richiede una persona |
|---|---|---|---|
| **Segretaria** | Riceve le richieste del titolare, apre attività per gli esperti, riporta gli esiti, tiene un riepilogo periodico e risponde alle domande sullo stato degli ordini | Lettura del progetto, creazione di attività, promemoria | Nessuna decisione operativa. Non crea link di pagamento, non registra incassi, non modifica documenti |
| **Accoglienza ordini** | Crea cliente e ordine nel gestionale, archivia le grafiche di riferimento, prepara l'anteprima, formula le domande in un solo messaggio, scrive l'ordine di lavoro | Strumento ordini, strumento anteprima | L'approvazione dell'anteprima da parte della responsabile commerciale |
| **Laboratorio** | Scrive la scheda tecnica, organizza la coda per modulo, registra tempi e materiali, gestisce il magazzino materiali | Strumento tempi, strumento magazzino, comandi di coda della macchina | L'avvio della lavorazione è sempre manuale e presidiato |
| **Amministrazione** | Prepara link di pagamento, registra incassi, prepara le schede per la fattura, registra le spese con lo scontrino, propone aggiornamenti di listino | Strumento amministrazione | Emissione delle fatture e ogni rimborso sono fatti a mano |
| **Ricerca prodotti** | Esegue ricerche periodiche di mercato con un rapporto strutturato; propone prodotti per il negozio proprio, con scheda in italiano e prezzo, da confermare sul mercato locale | Strumento di ricerca con tetto di spesa per ciclo; dal 24/12/2026 anche il server MCP del servizio di analisi, con la quota mensile del piano | Nessuna pubblicazione. Le proposte sono proposte, non ordini |
| **Grafica laser** | Trasforma i disegni ricevuti in file a linea singola per il laser, con il taglio e l'incisione in file separati, l'anteprima e i punti da controllare | Convertitore laser (vedi [capitolo 9](09-convertitore-laser.md)); il testo della risposta lo genera lo strumento | Il controllo dell'anteprima prima di tagliare. Non invia nulla alla macchina |

## Come lavora un agente

1. Riceve un'attività (o un messaggio) e legge il contesto: commenti precedenti, documenti di riferimento, stato del gestionale.
2. Se mancano dati indispensabili, chiede **tutto ciò che manca in un solo messaggio**, con proposte concrete ("come l'ultima volta?") invece di domande aperte.
3. Esegue le azioni tramite gli strumenti, mai con accesso diretto al database.
4. Lascia traccia: ogni azione rilevante produce un commento o un campo aggiornato.
5. Se un'azione è irreversibile o ha conseguenze esterne, si ferma e chiede conferma.

## Regole comuni a tutti gli agenti

- Non inventano dati mancanti: chiedono.
- Non usano parametri tecnici non verificati; i profili di lavorazione sono documenti approvati.
- Non scrivono segreti, chiavi o dati personali nei commenti, nei documenti o nei nomi dei file.
- Non pubblicano, non inviano messaggi a clienti e non spendono denaro senza un'approvazione esplicita.
- Quando un'attività è di sistema (non di lavoro), è creata **senza assegnatario**, per evitare riattivazioni involontarie.

## Due modelli di lavoro

Fino al 19/12/2026 il modello si sceglieva per ruolo:
- gli agenti **rivolti alla persona** (segretaria, accoglienza, amministrazione) usavano un modello più capace, perché tono, precisione e casi ambigui contano più del costo;
- gli agenti **di esecuzione** (laboratorio, ricerca, grafica laser) usavano un modello più economico per compiti ben definiti.

La scelta era confrontata con prove A/B su casi reali.

**Dal 20/12/2026** tutti gli agenti usano lo stesso instradamento del proxy interno, pensato per il lavoro tecnico. È il proxy a scegliere il modello di volta in volta. Il cambio è stato provato prima su una copia di un agente. Il compromesso è dichiarato: si guadagna in semplicità e si perde il controllo del modello esatto. Per questo tono e precisione degli agenti rivolti alle persone vanno ricontrollati al primo uso reale.
