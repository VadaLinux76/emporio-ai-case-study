# 6. L'osservatore della macchina

Caso di studio su come collegare un sistema AI a un macchinario senza dargli il controllo del macchinario.

## Il problema

Il software del costruttore (Luban, per la Snapmaker Artisan 3 in 1) genera i file di lavorazione e invia i lavori alla macchina. Non registra però la fine del lavoro, non archivia i file in modo strutturato e non lascia tracce utili per le stime future.

## La soluzione in fase 1: solo osservazione

Un servizio di sistema, eseguito in background, che:

1. **legge** il registro del software di controllo, dove compaiono avvio del caricamento, avvio della lavorazione, modulo montato e spessore del materiale;
2. **archivia** i file di lavorazione generati, con la stima di tempo che il software stesso riporta nell'intestazione;
3. **registra** l'avvio in un database dei tempi;
4. **aggiorna** un'attività di tracciamento nell'orchestratore, con una riga per lavoro, senza assegnatario;
5. **avvisa** la segretaria dell'agente quando un lavoro parte, con la fine prevista e la richiesta di collegamento alla commessa.

Il servizio **non invia nulla alla macchina**, non apre connessioni proprie alla macchina e non modifica il software del costruttore.

## Perché in sola lettura

- È il modo di misurare tempi reali senza alcun rischio sulla macchina.
- Crea uno storico su cui calibrare le stime prima di automatizzare qualsiasi comando.
- Permette di verificare che la logica di riconoscimento dei lavori sia corretta.

## Le fasi successive (non ancora attive)

| Fase | Cosa aggiunge | Condizione per passare |
|---|---|---|
| 2 | Archivio dei file e comando di invio del file alla macchina, con avvio dal pannello | Collaudo su lavori campione, persona presente |
| 3 | Generazione dei file di lavorazione direttamente da un'anteprima approvata | Parametri da profili validati, mai inventati |
| 4 | Lettura dello stato reale della macchina (fine, errori, sportello) e avvio a distanza solo con doppia conferma | Verifica fisica del sistema di sicurezza; decisione documentata |

Anche nella fase 4, l'avvio a distanza richiede una conferma distinta da parte della persona davanti alla macchina.

Le fasi 3 e 4 per il laser sono diventate un progetto a sé, **edo-laser**, raccontato fase per fase nel [capitolo 11](11-software-laser.md).

## Lezione di progetto

Separare **osservare** da **agire** è la scelta che ha permesso di iniziare subito, senza rischi, producendo già dati utili. L'automazione vera arriva dopo, quando i dati sono affidabili.
