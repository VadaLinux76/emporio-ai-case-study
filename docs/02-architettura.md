# 2. Architettura

Il sistema è organizzato in sei livelli. Ogni livello ha una responsabilità chiara, e il passaggio tra livelli è sempre tracciato.

```text
 PERSONE           CANALI                ORCHESTRAZIONE               AGENTI (runtime Hermes)
 ───────           ──────                ──────────────               ───────────────────────
 Titolare  ──────▶ Telegram  ──────────▶ Multica                ──▶ Segretaria (smista, riassume)
                   (un bot per agente)   issue · progetti ·          Accoglienza ordini
 Resp. commerciale ── WhatsApp ───────▶  etichette · menzioni ·     Laboratorio
 (il modulo arriva                       promemoria                 Amministrazione
  dal titolare)                                                     Ricerca prodotti
                                                │
                                                ▼
              STRUMENTI  (programmi Python, CLI, output JSON, sola lettura per gli agenti)
                                                │
   ┌───────────────┬──────────────┬─────────────┼──────────────┬──────────────┬─────────────┐
 Odoo 20 +     Archivio       Provider       API analisi     WordPress     PrestaShop    Database
 PostgreSQL    documenti      pagamenti      marketplace     (sito)        (e-commerce)  dei tempi
 (gestionale)  (Nextcloud)    (via API)      (ricerca)     └─ server MCP ─┘            (SQLite)
                                                             (bozze e prodotti
                                                              disattivati)

 MACCHINA      Software del costruttore ──log──▶ Osservatore (sola lettura) ──▶ Multica + database tempi
               (generazione e controllo)
```

## Livelli

### 1. Persone
- **Titolare / tecnico**: supervisiona, approva, produce a mano sulla macchina.
- **Responsabile commerciale**: rapporto con i clienti, raccolta requisiti, approvazione delle anteprime.
- **Cliente**: non interagisce con gli agenti in questa fase; riceve messaggi preparati e approvati.

### 2. Canali
- Ogni agente ha un proprio canale di messaggistica con la persona di riferimento (un bot per agente, ricezione in *long polling*, quindi nessun indirizzo pubblico esposto).
- Foto, file e note vocali arrivano come allegati dell'attività corrispondente.
- Le conversazioni restano tracciate nell'orchestratore.

### 3. Orchestrazione (Multica)
- Gestisce **progetti**, **attività (issue)**, **etichette**, **assegnatari** e **promemoria**.
- Ogni attività ha un identificativo univoco e uno storico di commenti: è la memoria operativa condivisa.
- Un agente si riattiva su un'attività solo quando viene **menzionato** esplicitamente in un commento (vedi [07-lezioni-apprese.md](07-lezioni-apprese.md)).

### 4. Agenti (runtime Hermes)
- Ogni agente ha istruzioni (`ISTRUZIONI.md`) e una skill (`SKILL.md`) versionate nel repository di progetto.
- Il modello è **fissato per agente**, non scelto da un router a ogni richiesta, per rendere il comportamento confrontabile nel tempo.
- Lo stesso runtime può ospitare agenti diversi, con permessi e strumenti diversi.

### 5. Strumenti
- Programmi Python con interfaccia a riga di comando e **output JSON**.
- Gli agenti **non** compongono query o chiamate libere: usano comandi con argomenti definiti.
- I controlli di sicurezza stanno **dentro lo strumento** (es. limiti, conferme, stato valido), non solo nelle istruzioni.
- Sono in sola lettura per gli agenti: per modificarli serve una procedura esplicita.

### 6. Sistemi esterni e dati
- **Gestionale** (Odoo 20 su PostgreSQL): riferimento per clienti, ordini, fatture, magazzino. Gli agenti usano un utente dedicato con permessi limitati.
- **Archivio documenti** (Nextcloud): grafiche, documenti di progetto, conoscenza condivisa. Struttura con cartelle separate per dati operativi e per materiale riutilizzabile.
- **Provider di pagamento** e **API di analisi**: integrazioni via API con chiavi in file protetti.
- **Sito ed e-commerce** (WordPress e PrestaShop): gli indirizzi del [sito](https://www.emporiodelleoccasioni.it) e dello [shop](https://shop.emporiodelleoccasioni.it) mostrano pagine temporanee. La [roadmap](08-roadmap.md) distingue l’apertura del negozio dalla pubblicazione automatica dei contenuti.
- **Accesso degli agenti a sito ed e-commerce**: due server MCP dedicati, raggiungibili solo dal server. Ognuno usa un'utenza con permessi minimi: un redattore per il sito, una chiave webservice limitata per il negozio. Le regole stanno nel codice del server:
  - sul sito si lavora solo su bozze, che si possono proporre per la revisione;
  - sul negozio si lavora solo su bozze disattivate (prodotti, categorie e pagine informative), con prezzi IVA inclusa calcolati sulle aliquote italiane;
  - una checklist in sola lettura dice cosa manca prima dell'apertura;
  - gli ordini sono in sola lettura;
  - non si può pubblicare né cancellare;
  - le immagini si prendono solo dall'archivio grafiche.
  Una richiesta vietata torna all'agente con la spiegazione, e la pubblicazione resta un gesto di una persona.
- **Database operativi** (SQLite): tempi di macchina, incassi, ricerche. Copiati ogni notte.

## Infrastruttura

- Server locale Linux con Docker. Le pagine temporanee del sito e dello shop sono pubbliche. L’accesso ai servizi interni resta separato. Sito e shop arrivano all'esterno solo tramite un tunnel in uscita verso Cloudflare, che gestisce HTTPS e DNS: sul router non ci sono porte aperte.
- Stack Docker separati per applicazione, con volumi nominati per i dati e file di configurazione dedicati.
- Backup notturno automatico (dump, archivi, storico), con una procedura di ripristino da collaudare.
- Avvio automatico dei servizi e dell'orchestratore al riavvio del server.

## Principio di separazione

| Chi decide | Chi esegue | Chi approva |
|---|---|---|
| L'agente propone | Lo strumento, con controlli interni | La persona di riferimento |

Questa separazione è il cuore del design: l'agente ha il ragionamento e la preparazione, lo strumento ha l'esecuzione deterministica, la persona ha l'ultima parola sugli atti che hanno conseguenze esterne.
