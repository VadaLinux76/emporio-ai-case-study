# 5. Governance: come far lavorare l'AI in sicurezza in azienda

Un sistema con agenti AI è utile solo se si può fidare di ciò che fa. Questi sono i principi applicati nel progetto, con il motivo di ciascuno.

## 1. Chi propone non esegue, chi esegue non decide

L'agente ragiona e prepara. Lo strumento esegue con regole deterministiche. La persona approva gli atti con conseguenze esterne.

*Perché:* un modello linguistico può sbagliare in modo plausibile. Il sistema deve essere progettato in modo che un errore del modello non arrivi mai direttamente a un cliente, a un pagamento o a una macchina.

## 2. Privilegio minimo

- Ogni agente ha un utente dedicato nel gestionale, con solo i modelli necessari.
- Gli strumenti sono in sola lettura per gli agenti.
- L'accesso amministrativo ai sistemi resta alle persone.

*Perché:* un agente compromesso, o semplicemente confuso, può fare solo ciò che i suoi permessi consentono.

## 3. Nessun segreto nel contesto del modello

- Chiavi e token vivono in file protetti (permessi ristretti), fuori dalle istruzioni degli agenti e dai repository.
- Gli script non stampano mai i valori delle chiavi.
- I token dei canali di messaggistica si inseriscono nell'interfaccia dell'orchestratore, non in chat.

*Perché:* ciò che l'agente legge può finire nei log, nelle risposte e nella memoria della conversazione.

## 4. Conferma per le azioni irreversibili

Azioni che spendono denaro, inviano messaggi a terzi, pubblicano o avviano macchine richiedono conferma esplicita. Le azioni reversibili (creare un'attività, aggiornare una scheda) possono procedere, con traccia.

*Perché:* la differenza tra un errore annullabile e uno non annullabile determina quanto controllo serve.

## 5. Nessun dato inventato

- Parametri di lavorazione: solo da profili approvati o da misure reali.
- Tempi: stime calcolate da lavori già eseguiti, non da supposizioni.
- Quando un dato manca, l'agente lo chiede.

*Perché:* un parametro sbagliato su una macchina laser è un rischio fisico, e una stima sbagliata sui prezzi è un rischio economico.

## 6. Tracciabilità

- Ogni attività ha storico di commenti.
- Ogni modifica alle istruzioni degli agenti è registrata con data, motivo, collaudo e cosa resta da verificare.
- Le revisioni di grafica sono numerate; la versione approvata è sempre riconoscibile.

## 7. Collaudo su copie

Prima di modificare un agente in uso, si crea una **copia** con gli stessi modelli e istruzioni, si assegna un'attività di prova in stato "da fare senza assegnatario" (che non fa partire nessuno), si verifica il comportamento e poi si archiviano le copie e le attività di prova.

*Perché:* il comportamento di un agente cambia con le sue istruzioni, e va verificato come si verificherebbe un software.

## 8. Dati personali separati

- I dati dei clienti stanno nel gestionale, non nei documenti degli agenti né nei nomi dei file.
- I nomi di file usano l'identificativo di commessa, non il nome del cliente.
- I documenti riutilizzabili (procedure, lezioni, profili di prodotto) non contengono dati identificativi.
- La pubblicazione di foto o personalizzazioni richiede un'autorizzazione documentata.

## 9. Il limite dell'autonomia

Il sistema non avvia lavorazioni laser, non sostituisce parametri di sicurezza, non modifica gli interblocchi della macchina e non esegue operazioni fisiche. L'autonomia cresce per gradi, solo dopo collaudo su attività campione.

## Checklist per un nuovo agente o una nuova automazione

- [ ] Quali dati legge e quali scrive? Il minimo necessario?
- [ ] Quali azioni sono irreversibili? Chi le approva?
- [ ] Gli strumenti hanno controlli interni o si affidano alle istruzioni?
- [ ] Un'esecuzione ripetuta produce duplicati?
- [ ] Esiste un modo per fermarlo senza intervento tecnico?
- [ ] Il comportamento è stato collaudato su una copia?
- [ ] La modifica è documentata con cosa resta da verificare?
