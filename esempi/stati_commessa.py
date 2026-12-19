"""Macchina a stati di una commessa: versione di esempio, senza dati reali.

Gli stati e le regole riprendono il modello descritto in
docs/04-flusso-commessa.md. Il codice mostra come rendere esplicite, nel
software, le regole di gate prima che un agente possa far avanzare un ordine:

* la produzione non parte senza un gate economico (incasso verificato
  oppure eccezione approvata);
* l'avvio di una lavorazione richiede la conferma di una persona presente;
* la chiusura richiede saldo chiuso oppure una pendenza documentata;
* lo stato economico è separato dallo stato produttivo.

Nessun dato di clienti, nessun parametro di macchina, nessuna chiave.
Eseguire con:  python3 stati_commessa.py   (demo)
               python3 -m unittest test_stati_commessa -v   (test)
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone

STATI = (
    "idea_acquisita",
    "demo_preventivo",
    "approvata_cliente",
    "in_attesa_pagamento",
    "autorizzata_produzione",
    "progetto_pronto",
    "in_attesa_operatore",
    "in_produzione",
    "controllo_qualita",
    "confezionata",
    "consegnata",
    "chiusa",
    "portfolio",
)

# Transizioni consentite: da ogni stato, l'insieme degli stati raggiungibili.
TRANSIZIONI = {
    "idea_acquisita": {"demo_preventivo"},
    "demo_preventivo": {"approvata_cliente"},
    "approvata_cliente": {"in_attesa_pagamento", "demo_preventivo"},  # torna in revisione
    "in_attesa_pagamento": {"autorizzata_produzione"},
    "autorizzata_produzione": {"progetto_pronto"},
    "progetto_pronto": {"in_attesa_operatore"},
    "in_attesa_operatore": {"in_produzione"},
    "in_produzione": {"controllo_qualita", "in_attesa_operatore"},  # anomalia: si ferma e si ricontrolla
    "controllo_qualita": {"confezionata", "in_produzione"},  # esito negativo: rilavorazione
    "confezionata": {"consegnata"},
    "consegnata": {"chiusa"},
    "chiusa": {"portfolio"},
    "portfolio": set(),
}

STATI_ECONOMICI = ("in_attesa", "parziale", "saldato", "fallito", "rimborsato")


class TransizioneNegata(Exception):
    """Transizione non prevista oppure gate non superato."""


@dataclass
class Commessa:
    id: str
    stato: str = "idea_acquisita"
    stato_economico: str = "in_attesa"
    storico: list = field(default_factory=list)

    def __post_init__(self):
        if self.stato not in STATI:
            raise ValueError(f"stato sconosciuto: {self.stato}")
        if self.stato_economico not in STATI_ECONOMICI:
            raise ValueError(f"stato economico sconosciuto: {self.stato_economico}")


def _ora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def avanza(
    c: Commessa,
    nuovo: str,
    *,
    pagamento_verificato: bool = False,
    deroga_approvata: bool = False,
    operatore_confermato: bool = False,
    saldo_chiuso: bool = False,
    pendenza_documentata: bool = False,
) -> Commessa:
    """Fa avanzare la commessa verso `nuovo`, applicando i gate.

    Lancia TransizioneNegata se la transizione non è prevista o un gate
    non è superato. In caso di errore la commessa resta invariata.
    """
    if nuovo not in STATI:
        raise TransizioneNegata(f"stato sconosciuto: {nuovo}")
    if nuovo not in TRANSIZIONI[c.stato]:
        raise TransizioneNegata(f"{c.stato} -> {nuovo} non consentito")

    if nuovo == "autorizzata_produzione" and not (pagamento_verificato or deroga_approvata):
        raise TransizioneNegata("produzione senza gate economico")

    if nuovo == "in_produzione" and not operatore_confermato:
        raise TransizioneNegata("avvio senza conferma di una persona presente")

    if nuovo == "chiusa" and not (saldo_chiuso or pendenza_documentata):
        raise TransizioneNegata("chiusura con saldo aperto e senza pendenza documentata")

    precedente = c.stato
    c.stato = nuovo
    c.storico.append({"ts": _ora(), "da": precedente, "a": nuovo})
    return c


def registra_stato_economico(c: Commessa, nuovo: str) -> Commessa:
    """Aggiorna lo stato economico. Non modifica lo stato produttivo."""
    if nuovo not in STATI_ECONOMICI:
        raise ValueError(f"stato economico sconosciuto: {nuovo}")
    c.storico.append({"ts": _ora(), "economico": nuovo})
    c.stato_economico = nuovo
    return c


def _demo() -> None:
    c = Commessa(id="DEMO-0001")
    passi = [
        ("demo_preventivo", {}),
        ("approvata_cliente", {}),
        ("in_attesa_pagamento", {}),
        ("autorizzata_produzione", {"pagamento_verificato": True}),
        ("progetto_pronto", {}),
        ("in_attesa_operatore", {}),
        ("in_produzione", {"operatore_confermato": True}),
        ("controllo_qualita", {}),
        ("confezionata", {}),
        ("consegnata", {}),
    ]
    for nuovo, gate in passi:
        avanza(c, nuovo, **gate)
        print(f"{c.id}: -> {c.stato}")
    registra_stato_economico(c, "saldato")
    avanza(c, "chiusa", saldo_chiuso=True)
    print(f"{c.id}: -> {c.stato} (economico: {c.stato_economico})")


if __name__ == "__main__":
    _demo()
