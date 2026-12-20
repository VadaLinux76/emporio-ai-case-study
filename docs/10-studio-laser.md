# 10. Studio Laser: progettare a crediti, produrre su appuntamento

Caso di studio su un'area clienti che mette insieme AI generativa, strumenti deterministici e una persona che decide. **Stato al 20/12/2026: installata in prova, solo sulla rete del laboratorio.**

## L'idea

Il convertitore del [capitolo 9](09-convertitore-laser.md) parte da un disegno che esiste già. Lo Studio fa un passo prima: aiuta il cliente a **creare** il disegno, poi lo accompagna fino alla produzione.

1. Il cliente crea un **account gratuito** e riceve qualche credito di benvenuto quando conferma l'email.
2. Progetta il pezzo in tre modi:
   - lo **descrive all'AI**, con un'immagine di esempio facoltativa. Spende pochi crediti e riceve quattro varianti.
   - lo **disegna a mano** su una lavagna nel browser. È gratis.
   - **carica un'immagine**. È gratis.
3. Sceglie il tipo di lavorazione: taglio, incisione o tutti e due. Riceve i file **a linea singola**, con taglio e incisione separati.
4. Se vuole farlo produrre, crea una **richiesta con un codice** e prenota una **videochiamata gratuita di 30 minuti**. La chiamata viene registrata, con consenso, per scrivere il resoconto.
5. Dalla chiamata nasce un **preventivo su misura**, che dipende soprattutto dal tempo macchina. **Prima si paga, poi si produce.**

Il sito non fa preventivi automatici e non vende la produzione: quella resta una decisione del titolare, dopo aver parlato con il cliente.

## Perché i crediti

- Il credito prepagato è anche un **tetto di spesa**: chi usa l'AI paga prima, quindi i costi del fornitore restano coperti.
- **Un solo fornitore e un solo modello** di immagini per il pubblico: una chiave, una fattura, risultati prevedibili. Gli abbonamenti personali usati internamente non servono a clienti paganti.
- I crediti valgono solo per i servizi digitali dello Studio. Come trattarli dal punto di vista fiscale è da confermare con il commercialista.
- Se l'AI non produce nessuna immagine, i crediti tornano indietro in automatico.

## Un solo motore per tutto

Lavagna, caricamento e varianti dell'AI finiscono tutti nello **stesso convertitore** del capitolo 9. Ne riceve anche le misure, i metri di taglio e di incisione, l'anteprima e il controllo di compatibilità con il software della macchina. Il server non ha GPU: in remoto gira solo la generazione delle immagini.

## Come è protetta

| Area | Scelta |
|---|---|
| Account | Password con hash scrypt e regole minime. Sessioni salvate sul server, che "Esci" chiude davvero. Cookie non leggibili dagli script |
| Moduli | Controllo CSRF su ogni modulo e su ogni chiamata dell'interfaccia |
| Tentativi | Blocco temporaneo dopo troppe password sbagliate. Limiti per indirizzo e per cliente. Messaggi che non rivelano se un'email esiste |
| File caricati | Antivirus prima di tutto, poi verifica del formato vero e ricodifica pulita, come nella pagina pubblica |
| Isolamento | Ogni cliente vede solo i suoi file. Quelli degli altri rispondono "non trovato". I file per il laser si scaricano solo come allegati |
| Browser | Regole strette: niente script esterni o in linea, niente incorporamento in altre pagine |
| Denaro | I crediti si muovono in transazioni: niente doppia spesa, e una ricarica si carica una volta sola anche se confermata due volte |
| Gestione | La pagina del titolare risponde solo dal computer del laboratorio. Dal tunnel pubblico risulta inesistente, anche con la password giusta |
| Contenitore | Utente senza privilegi, disco in sola lettura, nessuna capability, memoria e processi limitati |

Una prova automatica esercita il servizio dal vivo e oggi supera **35 controlli su 35**. Tra questi: CSRF falsi, blocco dei tentativi, file di altri clienti, un file di prova antivirus, la gestione chiamata dal tunnel, ricariche confermate due volte e l'AI spenta che non deve scalare crediti.

## Cosa manca prima di aprirla

- Chiave e modello del fornitore AI. Li inserisce il titolare in un file protetto, mai in chat.
- Pagamento online. Finché non c'è, il titolare conferma a mano le ricariche dopo aver visto l'incasso.
- Invio delle email.
- Testi legali definitivi e informativa per la registrazione delle chiamate.
- Pubblicazione dell'area insieme ad agenda e videochiamate. Per le videochiamate serve una porta UDP aperta: il tunnel non trasporta l'audio e il video.
- Avviso alla segretaria e opportunità nel gestionale per ogni nuova richiesta.

## Lezione

I test automatici passavano, ma la prima prova nel browser ha trovato tre errori che solo l'uso reale mostrava:
- la lavagna non si inizializzava se la pagina si apriva direttamente sulla sua scheda;
- il database rifiutava le richieste che arrivavano da thread diversi;
- il report del convertitore conteneva un campo di un tipo non previsto.

Per un'interfaccia, il collaudo vero è usarla: disegnare, salvare, scaricare.
