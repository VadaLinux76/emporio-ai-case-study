# 11. edo-laser: un software laser scritto da zero

Caso di studio su come portare un sistema AI da **osservare** la macchina ([capitolo 6](06-osservatore-macchina.md)) a **prepararle il lavoro**, senza mai darle il via da solo. Questo capitolo è un **diario**: si aggiorna a ogni fase, con quello che è stato fatto, cosa si è scoperto e come è stato collaudato.

## Il problema

Il laboratorio lavora soprattutto con il laser da 10 W della Snapmaker Artisan. Oggi ogni lavoro si prepara a mano nel software del costruttore (Luban):
- importare il disegno;
- scegliere materiale, velocità e potenza;
- posizionare il disegno sulla foto del piano;
- mandarlo alla macchina.

Il titolare vuole automatizzare tutto **tranne due cose**: caricare il materiale e dare il via. Chiede un software scritto da zero che:
- riprenda le funzioni di Luban;
- gestisca i colori come LightBurn, dove ogni colore del disegno è uno strato con i suoi parametri;
- parta dai valori dei materiali che Luban già contiene.

## Le scelte di progetto

| Scelta | Perché |
|---|---|
| **Prima il piano, poi il codice.** Piano scritto e approvato dal titolare prima di qualsiasi riga | Su una macchina laser un errore di progetto è un rischio fisico |
| **Luban come riferimento, non come base.** Si studia il suo sorgente aperto e la libreria del protocollo di comunicazione per capire *cosa* fa; il codice si riscrive | Indipendenza dagli aggiornamenti del costruttore; codice nostro, senza copiare quello del costruttore |
| **Un solo processo parla con la macchina** (il "ponte"). Ogni altro componente passa da lui | La macchina accetta una sola connessione: due programmi collegati insieme sarebbero un guasto in attesa di succedere |
| **Comandi divisi in categorie**: lettura, accessori, movimento, file, stop/pausa, avvio, vietati | Ogni categoria ha chi la può usare. Gli agenti leggono e preparano, i movimenti richiedono la persona presente, i comandi che accendono il laser fuori da un lavoro non esistono nel codice |
| **L'avvio non esiste** finché non si arriva alla fase della doppia conferma (codice a 4 cifre e sportello aperto e richiuso dopo la richiesta) | La regola più sicura è quella che non si può violare per errore |
| **Convivenza con Luban.** Prima solo file preparati e aperti in Luban, poi "passaggio di mano" esplicito: uno solo alla volta, e la pagina dice sempre chi ha la macchina | Luban resta la riserva finché il nuovo software non è collaudato |
| **Riuso del convertitore** ([capitolo 9](09-convertitore-laser.md)): i suoi file rosso = taglio e blu = incisione diventano subito due strati | Un solo motore di geometria per tutto il laboratorio |

## Le fasi

Ogni fase si chiude con un collaudo e con l'ok del titolare prima della successiva. Le prime quattro non toccano la macchina.

| Fase | Cosa | Dove si prova | Stato |
|---|---|---|---|
| L0 | Database dei materiali: preset del costruttore + valori usati davvero | solo computer | **completata il 21/12/2026** |
| L1 | Percorsi, G-code compatibile, anteprima, tempo previsto, "guardiano" che rifiuta file pericolosi | solo computer | **completata il 21/12/2026** (anteprima approvata dal titolare) |
| L2 | Pagina a colori stile LightBurn, piano 400 × 400 mm con la foto | solo computer | **completata il 21/12/2026** (manca la prova del titolare con un lavoro vero) |
| L3 | Il file arriva alla macchina passando da Luban | computer + persona | da fare |
| L4 | Il ponte si collega e **solo legge** (stato, moduli, sportello) | macchina ferma, persona presente | da fare |
| L5 | Ventola e fotocamera, riconoscimento del pezzo sul piano | macchina ferma, persona presente | da fare |
| L6 | Spessore del materiale, altezza, caricamento del file **senza avvio** | persona presente | da fare |
| L7 | Stato reale del lavoro; poi avvio protetto con doppia conferma | persona presente, decisione documentata | da fare |
| L8 | Gli agenti preparano il lavoro e mandano anteprima e tempo al titolare | copie degli agenti, poi reale | da fare |

## Diario

### 21/12/2026: analisi e piano
- **Durante l'analisi la macchina stava lavorando.** Lo studio è stato fatto senza contatto: sorgente, libreria installata, registro di Luban e file archiviati dall'osservatore. Nessuna connessione e nessun pacchetto verso la macchina.
- **Il protocollo è ricostruito dalla libreria del costruttore:**
  - formato del pacchetto, controlli di integrità, "battito" con lo stato della macchina;
  - comandi per ventola, fotocamera, spessore, caricamento, avvio, pausa e stop;
  - lettura dello sportello.
- **Dal registro di Luban si leggono i dati reali** della testa laser (lunghezza focale e altezza della piattaforma), gli spessori usati e la posizione della foto. Serviranno per calcolare l'altezza di lavoro.
- **Un rischio trovato studiando:** la foto del piano si scatta con la testa a un'altezza fissa. Con un pezzo molto alto la testa potrebbe urtarlo. Nel piano lo spessore diventa obbligatorio *prima* della foto.

### 21/12/2026: L0 completata, database dei materiali
- **Cosa fa:**
  - legge i 45 preset del costruttore per la Artisan con il laser 10 W, sempre in sola lettura (materiale, tipo di lavoro, spessore, velocità, potenza, passate, passo);
  - risolve l'eredità dei valori fra i tre livelli di definizione;
  - li salva in un database con l'impronta di ogni file, così un aggiornamento di Luban si vede subito;
  - legge i G-code archiviati e ricava, percorso per percorso, i valori usati davvero.
- **Scoperte:**
  - **Il titolare usa i preset del costruttore tali e quali.** Il taglio è il preset "compensato 3 mm"; l'incisione è il preset "tiglio a punti", usato anche su pioppo e faggio. Senza il confronto automatico si sarebbe pensato a valori personalizzati.
  - **Il pioppo non esiste fra i preset.** Il software propone i valori dei lavori riusciti e li segna "da confermare con un test materiale".
  - **Un file di Luban contiene più percorsi**, e solo il primo ha l'intestazione completa. Velocità e potenza vanno lette dal corpo di ogni percorso.
  - **Le stime di tempo del costruttore sono ottimiste:** dal 13 al 43 % in meno del tempo reale nei lavori misurati dall'osservatore. Lo stimatore della fase L1 si correggerà con i tempi veri.
- **Collaudo, 10 prove automatiche superate:**
  - 45 preset importati, tre controllati a mano;
  - reimportare non crea doppioni;
  - un preset modificato viene segnalato;
  - **i file del costruttore e il database dell'osservatore restano identici** (impronta e data controllate prima e dopo);
  - lettura di un G-code a due percorsi;
  - proposta per il pioppo;
  - lettura dell'archivio vero: 80 percorsi da 11 lavori, nessuno senza velocità o potenza.

### 21/12/2026: L1, dal disegno al G-code (solo computer)
- **Cosa fa:** da un disegno SVG o DXF a colori produce quattro cose: il G-code nel formato che la macchina conosce, un'anteprima del piano, il tempo previsto e un resoconto. Per ogni colore:
  - rosso = taglio, blu = incisione, come nei file del [convertitore](09-convertitore-laser.md);
  - velocità e potenza arrivano dal database della fase L0;
  - tre modi di lavorare, come nel software del costruttore: seguire la linea, riempire a righe, incidere a punti.
- **Ordine dei lavori:** prima le incisioni e poi i tagli. Nei tagli i fori interni vengono prima del contorno che li contiene, così il pezzo non si stacca prima di essere finito. Fra un tracciato e l'altro si va al più vicino.
- **Formato copiato dai file veri.** Intestazione, blocchi, passate con discesa in Z, potenza da 0 a 255 e miniatura per il touchscreen vengono dai G-code che il costruttore ha scritto per il laboratorio. Alcune righe hanno un significato non documentato: si scrivono identiche e il controllo non ne accetta altre.
- **Il "guardiano".** Ogni file viene controllato prima di poter andare alla macchina. Rifiuta:
  - coordinate fuori dal piano;
  - potenze oltre quella dichiarata o oltre il 100 %;
  - comandi non previsti;
  - spostamenti a vuoto con il laser acceso;
  - una testa che non torna all'altezza di partenza;
  - un file che finisce con il laser acceso.
- **Scoperta sul tempo.** Il calcolo della stima del costruttore è stato rifatto da zero: ogni movimento parte e arriva fermo, con l'accelerazione della macchina, più la pausa di ogni punto. Così la stima coincide con la sua entro lo 0,1 % su 9 lavori su 11 e al massimo entro il 3,6 % sugli altri. Una volta riprodotta, si può correggere: il software dà anche la **stima reale**, moltiplicata per quanto i lavori veri sono durati in più (+19 % per le incisioni a punti, +43 % per l'unico taglio misurato, un dato ancora da confermare).
- **Collaudo, 14 nuove prove automatiche superate** (24 in tutto con quelle di L0):
  - **tre tagli veri rifatti:** dal G-code del costruttore si ricostruisce il disegno e lo si ripassa nel nuovo software. L'ingombro coincide entro 0,005 mm (richiesto 0,1), la lunghezza di taglio è identica, il tempo è entro il 3,4 % (richiesto 5 %);
  - il guardiano approva tutti gli 11 G-code del costruttore e rifiuta 8 file "cattivi" preparati apposta;
  - lo stimatore resta entro il 5 % dal costruttore su tutti gli 11 lavori;
  - colori, trasformazioni e forme SVG; livelli e colori DXF;
  - riempimento con fori lasciati vuoti; fori prima dei contorni; disegno centrato; avviso se il disegno esce dal piano;
  - un'incisione su linee aperte passa da sola al modo a linea, con un avviso;
  - **durante il collaudo le connessioni di rete sono bloccate**, e si verifica che il database dell'osservatore e la cartella di lavoro del costruttore restino identici.
- **Cosa manca:** il controllo a occhio dell'anteprima da parte del titolare. La prova sulla macchina vera arriva con la fase L3, passando dal software del costruttore.

### 21/12/2026: L2, la pagina a colori (solo computer)
- **Cosa fa:** una pagina web che gira solo su questo computer. Il titolare:
  - trascina un disegno;
  - sceglie materiale e spessore;
  - posiziona il disegno sulla foto del piano, spostandolo, ridimensionandolo e ruotandolo;
  - controlla gli strati per colore.

  Con un clic ottiene il lavoro pronto: tempo totale e per strato (stima del costruttore e **tempo reale probabile**), metri di taglio, esito del guardiano, miniatura per il touchscreen, percorso animato e file da scaricare.
- **Gli strati come LightBurn.** Ogni colore del disegno è uno strato, con il numero standard (00 nero, 01 blu incisione, 02 rosso taglio) e i valori del materiale. Accanto a ogni valore c'è da dove viene: lavori già fatti, preset del costruttore o "a mano". I colori sconosciuti restano spenti finché il titolare non li imposta.
- **Scoperta: il lavoro vero parte da immagini, non da vettori.** Dai file del software del costruttore si vede che le incisioni del laboratorio nascono da immagini JPEG, ricalcate e incise a punti. La pagina quindi accetta anche immagini: i pixel scuri diventano punti. Su un lavoro vero, alla stessa misura e nella stessa posizione, il risultato è 23.083 punti contro 24.926, e 21,8 minuti contro 22,4. Il costruttore ricalca l'immagine in contorni e così ingrossa un po' le linee.
- **Seconda scoperta: la foto raddrizzata c'è già.** Il software del costruttore salva la foto del piano già raddrizzata, 1200 × 1200 pixel per 400 × 400 mm. La pagina la usa come sfondo, letta senza modificarla. Il raddrizzamento fatto da noi arriva con la fase L5.
- **Sicurezza della pagina:**
  - ascolta solo sull'indirizzo locale;
  - rifiuta richieste che arrivano da altri siti;
  - accetta solo i formati previsti;
  - scrive solo nella sua cartella dei lavori;
  - controlla spessore e potenza;
  - non ha nessun collegamento alla macchina.
- **Collaudo:**
  - **36 prove automatiche** in tutto, di cui 12 nuove, superate. La pagina vera viene avviata su copie del database e di una cartella temporanea, con le connessioni non locali bloccate. Si provano strati proposti, lavoro preparato e scaricato, immagini, scala e rotazione, e le richieste sbagliate (formato, spessore, potenza, percorsi che escono dalla cartella).
  - **Prova nel browser:** la posizione scelta sulla pagina coincide al centesimo con l'ingombro del file prodotto, anche con il disegno ruotato. La stessa prova ha fatto correggere una tabella troppo larga.
- **Cosa manca:** la prova del titolare. Prepara un lavoro vero dalla pagina, apre il file nel software del costruttore e confronta tempo e anteprima.

### 21/12/2026: correzione del titolare e studio della fotocamera
- **La correzione.** La pagina proponeva di partire da un pannello di legno da 3 mm. Il titolare ha corretto: il pezzo può essere uno qualsiasi dei materiali del database, con qualsiasi forma, una penna come un pannello, alto fino a 400 mm. Ora la pagina non presume niente: materiale e altezza del pezzo si scelgono ogni volta.
- **Lo studio, fatto mentre la macchina lavorava** e quindi senza usarla: sorgente aperto del costruttore, registro del suo programma, manuale online, foto già salvate sul computer.
  - La calibrazione della fotocamera vive nella macchina: un quadrato di 100 mm inciso su carta. Il programma del costruttore la legge e raddrizza la foto con una sola trasformazione prospettica.
  - Confrontando la foto grezza con quella raddrizzata, che il programma lascia sul disco, si è ricostruita la calibrazione della macchina. Il raddrizzamento rifatto coincide con l'originale a meno della compressione JPEG.
  - **Scoperta:** il registro mostra che tutte le foto sono state scattate nel "modo normale", adatto solo ai pezzi sottili, anche per un pezzo di 50 mm. Con un pezzo alto la foto lo mostra più grande e spostato. Il costruttore offre una compensazione che alza la fotocamera di quanto è alto il pezzo, esatta però solo fino a 90 mm.
  - Per i pezzi più alti serve una misura (la distanza fra fotocamera e piano) da fare con il titolare presente.
- **Prova dopo il riavvio:** scegliendo l'acrilico nero la pagina non mostrava gli strati. Il database del costruttore non ha l'incisione per l'acrilico nero, e a dieci materiali manca un'operazione. Ora lo strato resta vuoto e spento, con l'invito a scrivere i valori dopo un test materiale: nessun valore inventato.

### 21–22/12/2026: prova della fotocamera sulla macchina

Il titolare era presente e il laser spento. Le foto le ha scattate lui, con il programma del costruttore. Il nuovo software ha solo letto i file che quel programma salva sul computer: nessuna connessione alla macchina e nessun comando.

- **Un foglio stampato apposta.** È una scacchiera A4 di quadrati da 20 mm, con 88 incroci che il computer ritrova al decimo di pixel, più un righello di controllo da 100 mm. Il titolare ha misurato il righello: la stampa è giusta.
- **Due foto dello stesso foglio, con la testa a due altezze diverse (50 mm di differenza).** Dal rimpicciolimento dei quadrati si ricavano:
  - la distanza fra fotocamera e piano, 338,9 mm;
  - il punto che resta fermo quando la testa sale.

  Non sono scritti in nessun manuale.
- **Una verifica che poteva fallire.** La previsione è stata scritta prima di vedere la foto. Poi il titolare ha alzato il foglio su un supporto:
  - dalla foto risulta un'altezza di **46,4 mm**;
  - il metro dava **46,5 mm**.

  Al primo tentativo il foglio era rimasto sul piano, e la misura lo ha detto subito: altezza zero. Quella foto è servita a stimare l'errore del metodo, circa 1 mm.
- **Cosa cambia.** Un oggetto alto 5 cm fotografato nel modo pensato per i pezzi sottili appare più grande del 16 %: fino a 3,5 cm fuori posto vicino ai bordi del piano. La correzione del programma del costruttore è esatta fino a 9 cm di altezza; oltre sbaglia, di 2,6 cm a 20 cm. Il nuovo software potrà fare il conto giusto fino al limite della macchina. Sopra i 30 cm circa la fotocamera vede solo una zona piccola, e lì servono il puntatore rosso o un segno di prova.

## Lezioni

- **Leggere prima di scrivere.** Il sorgente aperto del costruttore e i suoi stessi file di registro hanno dato protocollo, parametri e dati reali senza toccare la macchina.
- **Confrontare i dati con i valori predefiniti.** "I valori del titolare" erano i preset del costruttore: questo cambia cosa proporre come partenza e cosa va davvero tarato.
- **La sicurezza si mette nel codice, non nelle istruzioni.** Comandi vietati assenti, avvio assente fino alla fase che lo prevede, e prove automatiche che lo verificano a ogni modifica.
- **Rifare i conti dell'altro prima di correggerli.** Riprodurre esattamente la stima del costruttore dà una base certa; solo dopo si applica la correzione imparata dai tempi veri. Correggere a occhio una stima che non si sa ricalcolare non si può collaudare.
- **Il collaudo migliore usa i lavori veri.** Ricostruire il disegno dai file già eseguiti e ripassarlo nel nuovo software confronta i due programmi sullo stesso lavoro, al centesimo di millimetro.
- **Guardare come lavora davvero la persona.** Il piano prevedeva disegni vettoriali; i file del laboratorio hanno mostrato che si parte quasi sempre da immagini. Una pagina perfetta per i vettori sarebbe stata inutile per il lavoro di tutti i giorni.
- **Le impostazioni predefinite sono decisioni.** Mettere "pannello di legno da 3 mm" come valore di partenza sembrava comodo, ma escludeva metà dei lavori veri. Dove l'errore costa (fuoco, urti), meglio chiedere ogni volta.
- **Una prova vale se può fallire.** La previsione scritta prima di guardare la foto ha reso la verifica onesta. Quando il foglio non era stato sollevato, i numeri lo hanno mostrato invece di adattarsi a quello che ci si aspettava.
