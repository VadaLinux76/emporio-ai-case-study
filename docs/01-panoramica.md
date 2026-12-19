# 1. Panoramica: cosa fa oggi il sistema

## Il contesto

Un'azienda artigianale che produce oggetti personalizzati su ordinazione. La produzione avviene con una **Snapmaker Artisan 3 in 1**, una macchina con tre moduli intercambiabili (laser, CNC e stampa 3D); ne è montato uno alla volta. Gli ordini arrivano da messaggi liberi, spesso a voce, con grafiche di riferimento, testi da incidere e richieste di modifica.

Prima del sistema, il lavoro era tutto manuale:

- ordini raccolti in chat e riportati a mano in fogli e file;
- grafiche e revisioni sparse tra telefono e computer;
- tempi di macchina non misurati, quindi preventivi "ad occhio";
- incassi verificati a mano nei portali dei fornitori di pagamento;
- nessuna memoria strutturata delle lavorazioni già fatte.

## Cosa fa il sistema oggi

| Area | Funzione | Automazione |
|---|---|---|
| **Acquisizione ordine** | Un agente riceve il modulo d'ordine o il messaggio libero, chiede in un solo messaggio ciò che manca, crea cliente e ordine nel gestionale | Estrazione di dati strutturati da testo libero; domande mirate invece di domande aperte |
| **Anteprima grafica** | Genera un'anteprima tecnica (fronte/retro in scala, misure, testo nel font scelto) e la archivia con nome parlante | Generazione deterministica da specifica JSON; ogni modifica diventa una revisione numerata |
| **Gestionale** | Odoo 20 con numerazione ordini automatica, prodotti di servizio, IVA, magazzino materiali, utenti dedicati per gli agenti | Configurazione scritta come script, riapplicabile |
| **Scheda tecnica** | Un agente di laboratorio prepara scheda con materiale, ordine delle lavorazioni, allineamento fronte/retro, tempo stimato | Pianificazione e documentazione; l'avvio macchina resta manuale |
| **Tempi di macchina** | Database dei tempi reali, alimentato dall'avvio e dalla fine lavorazione; base per le stime future | Registrazione automatica dal software della macchina (sola lettura) |
| **Pagamenti** | Link di pagamento SumUp collaudato su un ordine di prova; registrazione degli incassi e scheda pronta per la fattura. Incassi reali in fase di avvio | Nessun rimborso automatico; le fatture si emettono a mano |
| **Spedizioni online** | Spedizioni degli ordini online con Packlink Pro | Spedizione gestita dalla persona con la piattaforma |
| **Ricerca di mercato** | Una ricerca programmata a settimana, a rotazione su quattro aree di lavorazione, con rapporto strutturato | Interrogazione di API di analisi, con tetto di spesa per ciclo |
| **Coordinamento** | Un agente segretaria riceve le richieste del titolare, le smista agli esperti, riporta gli esiti e produce un riepilogo | Avvisi periodici e riepilogo mattutino, solo se c'è qualcosa da dire |
| **Conoscenza** | Documenti versionati (profilo del cliente tipo, catalogo, parametri macchina, listino) che gli agenti leggono e aggiornano | Copia notturna in archivio versionato |
| **Backup** | Dump dei database, archivi dei volumi, storico ordini rigenerato ogni notte | Timer di sistema alle 02:30 |
| **Manutenzione del sistema** | Un agente sviluppatore cura le istruzioni e le skill degli altri agenti, con procedura scritta e registro delle modifiche | Pubblicazione controllata, collaudo su copie |

## Dimensione del sistema (dicembre 2026)

| Indicatore | Valore |
|---|---|
| Agenti AI operativi | 5 (una segretaria, quattro esperti di dominio) |
| Strumenti deterministici per gli agenti | 8 programmi con output JSON; i file di codice sono protetti dalla modifica da parte degli agenti |
| Servizi applicativi containerizzati | 4 (gestionale, orchestratore, sito, e-commerce) |
| Modifiche al sistema documentate | Ciascuna con data, motivo, collaudo e punti da verificare al primo uso reale |

Il sistema è in fase pilota: i volumi sono ancora bassi e i dati sono troppo pochi per conclusioni statistiche. Il valore dichiarato è metodologico (come si automatizza in sicurezza), non di scala.

## Cosa il sistema **non** fa, di proposito

- Non avvia la macchina laser, né da remoto né in autonomia.
- Non invia messaggi ai clienti senza che una persona li abbia approvati.
- Non pubblica prodotti o contenuti sui canali di vendita senza approvazione.
- Non emette fatture e non effettua rimborsi.
- Non inventa parametri di lavorazione: i valori arrivano da misure reali o da profili approvati.
- Non conserva credenziali nelle istruzioni degli agenti, nelle chat o nei documenti.
