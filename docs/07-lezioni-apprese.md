# 7. Lezioni apprese

Problemi reali incontrati costruendo il sistema, e cosa cambia nel design.

## Orchestrazione e agenti

### Un agente si riattiva solo se menzionato
Cambiare lo stato di un'attività, o commentarla senza menzione, non riattiva l'agente assegnato. Le istruzioni di ogni agente chiedono quindi sempre la menzione esplicita del destinatario.
*Conseguenza:* il "passaggio di mano" tra agenti è un evento da progettare, non un effetto collaterale.

### Un commento umano può far partire un agente
Un commento di un membro del team su un'attività **assegnata a un agente** avvia l'esecuzione dell'agente. Per questo le attività di sistema (tracciamento macchina, eventi) si creano **senza assegnatario**, e i commenti automatici li scrive un'utenza di servizio.
*Conseguenza:* ogni attività ha un proprietario esplicito, e chi scrive su di essa è sempre noto.

### Le istruzioni si congelano nella conversazione
Un agente che parla su un canale di messaggistica salva le istruzioni nel momento in cui la conversazione comincia. Le modifiche successive non si vedono nella chat già aperta. Il comando di azzeramento della conversazione ricarica le istruzioni e conserva storia e promemoria; un'altra conversazione nuova, invece, lascia i promemoria nella vecchia.
*Conseguenza:* ogni pubblicazione di istruzioni è seguita da una nota operativa su quali chat azzerare.

### I promemoria hanno limiti
La durata massima di un promemoria ricorrente è di 48 ore, e va rinnovata dall'agente. Alcune opzioni di pianificazione non sono compatibili tra loro.
*Conseguenza:* ogni promemoria è rinnovato dall'agente stesso, con un controllo ricorrente come rete di sicurezza.

### Il filtro sulle etichette non è nativo
Il comando di elenco delle attività non filtra per etichetta: si leggono i campi e si filtra in codice.
*Conseguenza:* gli strumenti di lettura fanno il filtraggio, non l'agente.

## Strumenti e dati

### Lo strumento deve contenere le regole
Affidare i controlli di sicurezza alle sole istruzioni significa affidarli a un testo che il modello può interpretare male. Limiti, stati validi e conferme vanno dentro lo strumento.

### Output JSON, non testo libero
Gli strumenti restituiscono JSON stabile. L'agente legge dati, non prosa da interpretare, e i test verificano la struttura.

### Gli esempi nelle istruzioni diventano modelli
Un esempio di comando scritto male nelle istruzioni viene copiato alla lettera. Gli esempi vanno verificati come il codice.

### Nessun parametro inventato
Quando un parametro tecnico non era noto, la regola è stata: chiederlo, non stimarlo. Le stime di tempo si calcolano solo da lavori reali registrati.

## Processo di sviluppo

### Collaudo su copie
Ogni modifica agli agenti si prova su copie con attività di prova in backlog, poi si archiviano copie e attività. Nessun agente in uso riceve una modifica non provata.

### Registro delle modifiche obbligatorio
Ogni modifica registra data, motivo, collaudo e "da verificare al primo uso reale". La lista dei punti da verificare è spesso più utile della lista delle cose fatte.

### Più agenti di sviluppo, un solo registro
Le modifiche sono fatte da agenti di coding diversi, ma tutti scrivono nello stesso registro e seguono la stessa procedura. Il confine di responsabilità tra i due è scritto esplicitamente, per evitare di modificare la stessa parte del sistema in parallelo.

### Procedure scritte per essere eseguite da un agente
Il prompt di passaggio di manutenzione è una procedura: cosa leggere, cosa non toccare, come collaudare, come documentare. Rende la manutenzione ripetibile anche se cambia l'agente che la esegue.

## Dati

### La conoscenza sta nei documenti, non nel modello
Profili, cataloghi, parametri e listini sono documenti versionati. Il modello è intercambiabile; la conoscenza no.

### Separare dati personali e conoscenza riutilizzabile
Dati identificativi nel gestionale; procedure e lezioni nei documenti riutilizzabili, senza nomi. Questa separazione va progettata prima, non sistemata dopo.
