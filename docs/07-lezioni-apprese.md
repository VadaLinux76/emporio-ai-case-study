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

### Un server MCP con regole proprie, non un accesso diretto
Per dare agli agenti sito e negozio non si è usato l'accesso completo delle API, ma due piccoli server MCP con poche operazioni definite. I controlli stanno nel server: si modificano solo bozze e prodotti disattivati, e un'operazione su un contenuto già pubblicato viene rifiutata con il motivo. Anche le utenze usate dal server hanno permessi minimi.
*Conseguenza:* l'agente prepara il lavoro in autonomia, e la pubblicazione resta un gesto umano anche se l'agente sbaglia o riceve istruzioni malevole.

### Un permesso non è un test
La chiave di accesso aveva permessi di lettura su catalogo e categorie, ma non di scrittura su categorie né su pagine informative. Prima di scrivere il codice si è verificato ogni permesso con una chiamata reale, e poi si è chiesta conferma per l'ampliamento. Un collaudo che crea e rimuove un elemento di prova ha anche mostrato un errore di lettura nel controllo della categoria madre: corretto e ricollaudato.
*Conseguenza:* ogni nuovo strumento parte da una chiamata reale all'API, non dalla documentazione.

### I messaggi di errore vanno pensati per l'agente
In una prima versione i rifiuti arrivavano all'agente come un generico "errore nell'esecuzione". La libreria nasconde il testo delle eccezioni impreviste e mostra solo quello degli errori dichiarati. Riscritti come errori dichiarati, in italiano e con l'indicazione di chi deve agire, permettono all'agente di spiegare il rifiuto alla persona invece di riprovare.
*Conseguenza:* ogni rifiuto dello strumento dice cosa non si può fare, perché, e chi può farlo.

### Spostare un dominio porta con sé i vecchi record
Spostando il dominio al nuovo DNS sono stati copiati anche i record del vecchio registrar, che puntavano alla pagina di parcheggio. Per questo il collegamento al tunnel non veniva creato, e il sito mostrava ancora il "dominio parcheggiato". La diagnosi è venuta dal confronto tra la configurazione attiva del tunnel, letta sul server, e la risposta pubblica del dominio.
*Conseguenza:* dopo ogni migrazione DNS si controlla cosa risponde davvero il dominio, non solo che la configurazione sia salvata.

### Stesso servizio, due canali, due modi di pagare
Il servizio di analisi del marketplace offre due accessi agli stessi dati: un'API con chiavi di un'applicazione e un server MCP con accesso tramite login. Hanno gli stessi prezzi per dato, ma la quota mensile compresa nell'abbonamento vale solo per l'MCP. Un agente costruito sull'API avrebbe continuato a pagare a consumo anche con l'abbonamento attivo.
*Conseguenza:* prima di cambiare piano si legge da quale canale viene scalata ogni voce, e l'agente usa il canale che consuma per primo ciò che è già pagato.

### Una quota che non si accumula va pianificata
La quota mensile si azzera al rinnovo: quello che avanza si perde. Per questo è stata aggiunta una ricerca programmata il giorno prima del rinnovo, che usa il residuo su compiti già in lista (parole chiave degli annunci, feste in arrivo, prodotti da riverificare). Quando un server MCP è globale, tutti gli agenti ne vedono gli strumenti: l'uso è riservato all'agente di ricerca, e gli strumenti che cancellano o cambiano impostazioni vengono disattivati.
*Conseguenza:* ogni risorsa a quota ha un responsabile, un tetto e un momento previsto per usare il residuo.

### I dati di un marketplace internazionale non sono la domanda locale
La prima ricerca ha mostrato che i termini in italiano sul marketplace hanno volumi quasi nulli, mentre gli stessi prodotti descritti in inglese vendono nel mondo. I dati restano utili per capire quali tipi di prodotto, fasce di prezzo e stagioni funzionano. Non bastano però a decidere cosa produrre per clienti italiani.
*Conseguenza:* la ricerca all'estero propone, il mercato locale conferma. Ogni scheda del negozio passa da entrambi i controlli.

## Processo di sviluppo

### Collaudo su copie
Ogni modifica agli agenti si prova su copie con attività di prova in backlog, poi si archiviano copie e attività. Nessun agente in uso riceve una modifica non provata.

### Registro delle modifiche obbligatorio
Ogni modifica registra data, motivo, collaudo e "da verificare al primo uso reale". La lista dei punti da verificare è spesso più utile della lista delle cose fatte.

### Più agenti di sviluppo, un solo registro
Le modifiche sono fatte da agenti di coding diversi, ma tutti scrivono nello stesso registro e seguono la stessa procedura. Il confine di responsabilità tra i due è scritto esplicitamente, per evitare di modificare la stessa parte del sistema in parallelo.

### Chi arriva dopo integra, non sovrascrive
Durante un aggiornamento della documentazione, un altro agente stava modificando gli stessi file del repository. Prima di scrivere si è controllato lo stato del repository, si è aspettato che l'altro pubblicasse e si è ripartiti dalla sua versione.
*Conseguenza:* prima di modificare un repository condiviso si controlla `git status`.

### Procedure scritte per essere eseguite da un agente
Il prompt di passaggio di manutenzione è una procedura: cosa leggere, cosa non toccare, come collaudare, come documentare. Rende la manutenzione ripetibile anche se cambia l'agente che la esegue.

### I numeri nelle risposte li scrive il codice
Un modello economico ha riportato in un commento numeri diversi da quelli calcolati dallo strumento. Il testo che contiene numeri ora lo genera lo strumento. Dettagli nel [capitolo 9](09-convertitore-laser.md).

### Un'interfaccia si collauda usandola

Lo Studio a crediti superava i test automatici, ma la prima prova nel browser ha trovato tre errori: inizializzazione della lavagna, accesso al database da più thread, un campo del report di tipo inatteso. Dettagli nel [capitolo 10](10-studio-laser.md).

## Dati

### La conoscenza sta nei documenti, non nel modello
Profili, cataloghi, parametri e listini sono documenti versionati. Il modello è intercambiabile; la conoscenza no.

### Separare dati personali e conoscenza riutilizzabile
Dati identificativi nel gestionale; procedure e lezioni nei documenti riutilizzabili, senza nomi. Questa separazione va progettata prima, non sistemata dopo.

### Prima di tarare, confrontare con i valori predefiniti
I valori di velocità e potenza "del titolare", letti dai file archiviati, sembravano personalizzati. Il confronto automatico con i preset del costruttore ha mostrato che erano preset usati tali e quali, uno dei quali pensato per un altro legno. Cambia cosa va davvero tarato con un test materiale. Dettagli nel [capitolo 11](11-software-laser.md).

### Rifare i conti dell'altro prima di correggerli
La stima del tempo del costruttore è ottimista. Invece di correggerla a occhio, il calcolo è stato rifatto da zero fino a coincidere con il suo (accelerazione della macchina, pausa di ogni punto). Solo dopo si applica la correzione imparata dai tempi reali. Una correzione costruita su una base riprodotta si può collaudare; una correzione a occhio no. Dettagli nel [capitolo 11](11-software-laser.md).

### Guardare come lavora davvero la persona
Il progetto della pagina laser pensava a disegni vettoriali. I file di lavoro del laboratorio hanno mostrato che le incisioni nascono quasi sempre da immagini JPEG. Prima di costruire uno strumento conviene leggere che cosa la persona fa davvero, non che cosa si immagina che faccia. Dettagli nel [capitolo 11](11-software-laser.md).
