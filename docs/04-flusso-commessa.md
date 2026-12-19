# 4. Il flusso di una commessa

## Dal messaggio alla consegna

```text
 [1] Richiesta       [2] Anteprima        [3] Conferma        [4] Commessa e         [5] Produzione
     arriva              e domande            cliente             pagamento              presidiata
 ───────────▶ ─────────────▶ ──────────────▶ ─────────────▶ ──────────────────▶ ──────────────────────▶
   modulo o     anteprima R1 +       revisioni R2, R3…     scheda tecnica +        coda per modulo,
   messaggio    domande in un        approvazione          incasso o eccezione     operatore avvia
                solo messaggio                                                     e sorveglia

 [6] Controllo qualità  ─────▶  [7] Confezionamento e consegna  ─────▶  [8] Chiusura e archivio
     risultato vs anteprima          manuali                               portfolio, lezioni apprese
```

### Punti di controllo umano (gate)

| Gate | Chi | Perché |
|---|---|---|
| Approvazione dell'anteprima | Responsabile commerciale | Il risultato promesso deve essere quello che si produce |
| Approvazione dell'ordine di lavoro | Responsabile commerciale | Chiude la fase di progettazione |
| Gate economico prima della produzione | Titolare, in caso di eccezioni | Nessuna lavorazione senza stato economico esplicito |
| Avvio della macchina | Operatore presente | Sicurezza fisica; nessun avvio remoto |
| Controllo qualità | Operatore | Confronto fisico con la demo approvata |
| Pubblicazione di contenuti | Titolare | Diritti di immagine e di marchio |

## Stati della commessa

La commessa attraversa stati **produttivi** e ha uno stato **economico** separato. Una commessa consegnata può avere ancora un saldo aperto.

| Stato produttivo | Significato |
|---|---|
| Idea acquisita | Scheda aperta, requisiti iniziali registrati |
| Demo / preventivo | Proposta in revisione |
| Approvata dal cliente | Revisione creativa e condizioni accettate |
| In attesa pagamento | Stato economico da verificare o eccezione da approvare |
| Autorizzata alla produzione | Gate economico superato |
| Progetto di produzione pronto | Grafica, materiale, percorsi validati |
| In attesa operatore | Controlli fisici necessari |
| In produzione | Avvio umano, lavorazione sorvegliata |
| Controllo qualità | Confronto con specifiche e demo |
| Confezionata | Confezionamento manuale completato |
| Consegnata | Consegna documentata |
| Chiusa | Consegna e situazione economica definite |
| Portfolio / catalogo | Attività commerciale separata |

Un'implementazione di esempio della macchina a stati, con le regole di gate e i test, è in [`esempi/stati_commessa.py`](../esempi/stati_commessa.py).

## Stato economico

Valori distinti dallo stato produttivo: in attesa, parziale, saldato, fallito, rimborsato. Ogni incasso è registrato con identificativo della transazione, importo atteso e ricevuto, data. Le notifiche duplicate non generano doppie registrazioni.

Regola: **la produzione non parte senza gate economico** (incasso verificato, oppure eccezione approvata con scadenza del saldo).

## Identificativo unico

Ogni commessa ha un identificativo univoco generato dal gestionale, che è anche il riferimento di:
- attività dell'orchestratore;
- cartella dei file in archivio;
- righe di tempi e materiali nel database operativo;
- nomi dei file di grafica (senza dati personali).

Tutte le operazioni che creano o modificano dati esterni (incasso, pubblicazione, creazione cartella) sono pensate per essere **idempotenti**: ripetere la stessa operazione non produce duplicati.
