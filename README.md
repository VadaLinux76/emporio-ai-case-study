# Emporio Delle Occasioni: un caso reale di AI in azienda

![Laboratorio artigianale Emporio Delle Occasioni](docs/img/copertina.jpg)

**Pagine temporanee di Emporio Delle Occasioni** · [Sito web](https://www.emporiodelleoccasioni.it) · [Shop](https://shop.emporiodelleoccasioni.it)

Il sito e lo shop sono in preparazione. Lo shop non accetta ancora ordini.

**Strumento gratuito:** [rast2vector](https://rast2vector.emporiodelleoccasioni.it) trasforma un disegno PNG o JPG in file a linea singola per il laser (SVG e DXF, taglio e incisione separati). Come funziona: [docs/09-convertitore-laser.md](docs/09-convertitore-laser.md).

**[Scarica la sintesi tecnica (PDF, 8 pagine)](https://github.com/VadaLinux76/emporio-ai-case-study/raw/refs/heads/main/docs/Emporio-Delle-Occasioni-AI-sintesi.pdf)** · [Leggi su GitHub](docs/Emporio-Delle-Occasioni-AI-sintesi.pdf)

Questo repository documenta, in forma tecnica, un sistema reale che usa agenti di intelligenza artificiale per automatizzare parte dei processi di una piccola azienda artigianale: oggetti personalizzati realizzati con una **Snapmaker Artisan 3 in 1** (laser, CNC e stampa 3D, con un modulo alla volta), venduti su ordinazione.

L'obiettivo non è "sostituire le persone con l'AI", ma mostrare come un sistema di agenti coordinati possa:

- raccogliere e strutturare gli ordini da messaggi liberi;
- preparare anteprime, schede tecniche e pianificazione della produzione;
- tenere traccia di tempi, materiali, pagamenti e stato delle commesse;
- ricordare scadenze e avvisi, senza che nulla venga deciso o inviato all'esterno senza una persona che approva.

> **Ambito del repository.** Solo informazioni tecnologiche: architettura, ruoli degli agenti, flussi, regole di sicurezza, lezioni apprese e roadmap. Non contiene dati di clienti, dati personali, credenziali, indirizzi di rete, identificativi di account, prezzi o scelte economiche e di investimento.

## Indice della documentazione

| Documento | Contenuto |
|---|---|
| [docs/01-panoramica.md](docs/01-panoramica.md) | Cosa fa il sistema oggi e con quali numeri |
| [docs/02-architettura.md](docs/02-architettura.md) | Livelli del sistema e come dialogano |
| [docs/03-agenti.md](docs/03-agenti.md) | I sei agenti: ruolo, strumenti, punti di controllo umani |
| [docs/04-flusso-commessa.md](docs/04-flusso-commessa.md) | Il percorso di un ordine e gli stati della commessa |
| [docs/05-governance.md](docs/05-governance.md) | Principi per far lavorare l'AI in sicurezza in azienda |
| [docs/06-osservatore-macchina.md](docs/06-osservatore-macchina.md) | Lettura in sola lettura dello stato della macchina |
| [docs/07-lezioni-apprese.md](docs/07-lezioni-apprese.md) | Problemi reali incontrati e come sono stati risolti |
| [docs/08-roadmap.md](docs/08-roadmap.md) | Dove può arrivare il sistema e limiti attuali |
| [docs/09-convertitore-laser.md](docs/09-convertitore-laser.md) | Da disegno a file a linea singola per il laser: agente dedicato e pagina pubblica protetta |
| [docs/10-studio-laser.md](docs/10-studio-laser.md) | Area clienti a crediti: progettare con AI, lavagna o immagine, produrre su appuntamento (in prova) |
| [docs/11-software-laser.md](docs/11-software-laser.md) | edo-laser, software laser scritto da zero: piano, fasi e diario dei collaudi (in sviluppo) |

## Esempio eseguibile

[`esempi/stati_commessa.py`](esempi/stati_commessa.py) è una versione minima della macchina a stati della commessa: mostra come rendere esplicite, nel codice, le regole di gate economico e di conferma umana prima che un agente possa far avanzare un ordine. I test si lanciano così:

```bash
cd esempi
python3 -m unittest test_stati_commessa -v
```

## Principio guida

> L'AI prepara, verifica, ricorda e registra. Le decisioni che toccano clienti, denaro, sicurezza e macchine restano a una persona.

## Stato

Sistema in esercizio dal 18 dicembre 2026, con modifiche documentate e collaudate su copie degli agenti prima di toccare quelli in uso. Alcune integrazioni (pagamenti completi, gestionale a commessa, produzione assistita) sono ancora in roadmap e sono indicate come tali.

## Licenza

- **Codice** in `esempi/`: [Apache License 2.0](LICENSE). Vedi [NOTICE](NOTICE).
- **Documentazione**, README e PDF di sintesi: [Creative Commons Attribuzione-NoDerivati 4.0](LICENSE-DOCS). Il PDF si può scaricare e condividere, citando autore e repository, ma non modificare.
