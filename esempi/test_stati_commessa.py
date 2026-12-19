import unittest

from stati_commessa import (
    Commessa,
    TransizioneNegata,
    avanza,
    registra_stato_economico,
)


def porta_a(c: Commessa, stato: str) -> Commessa:
    """Porta la commessa fino a `stato` con i gate superati."""
    percorso = [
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
        ("chiusa", {"saldo_chiuso": True}),
        ("portfolio", {}),
    ]
    for nuovo, gate in percorso:
        avanza(c, nuovo, **gate)
        if nuovo == stato:
            break
    return c


class PercorsoCommessa(unittest.TestCase):
    def test_percorso_completo_con_gate_superati(self):
        c = porta_a(Commessa(id="T-1"), "portfolio")
        self.assertEqual(c.stato, "portfolio")
        self.assertEqual(len(c.storico), 12)  # ogni transizione è registrata

    def test_salto_di_stato_negato(self):
        c = Commessa(id="T-2")
        with self.assertRaises(TransizioneNegata):
            avanza(c, "consegnata")
        self.assertEqual(c.stato, "idea_acquisita")  # invariata dopo l'errore

    def test_produzione_bloccata_senza_gate_economico(self):
        c = porta_a(Commessa(id="T-3"), "in_attesa_pagamento")
        with self.assertRaises(TransizioneNegata):
            avanza(c, "autorizzata_produzione")
        self.assertEqual(c.stato, "in_attesa_pagamento")

    def test_deroga_approvata_sblocca_la_produzione(self):
        c = porta_a(Commessa(id="T-4"), "in_attesa_pagamento")
        avanza(c, "autorizzata_produzione", deroga_approvata=True)
        self.assertEqual(c.stato, "autorizzata_produzione")

    def test_avvio_senza_persona_presente_negato(self):
        c = porta_a(Commessa(id="T-5"), "in_attesa_operatore")
        with self.assertRaises(TransizioneNegata):
            avanza(c, "in_produzione")
        self.assertEqual(c.stato, "in_attesa_operatore")

    def test_revisione_riporta_alla_demo(self):
        c = porta_a(Commessa(id="T-6"), "approvata_cliente")
        avanza(c, "demo_preventivo")
        self.assertEqual(c.stato, "demo_preventivo")

    def test_esito_negativo_porta_a_rilavorazione(self):
        c = porta_a(Commessa(id="T-7"), "controllo_qualita")
        avanza(c, "in_produzione", operatore_confermato=True)
        self.assertEqual(c.stato, "in_produzione")


class ChiusuraEStatoEconomico(unittest.TestCase):
    def test_chiusura_con_saldo_aperto_negata(self):
        c = porta_a(Commessa(id="E-1"), "consegnata")
        with self.assertRaises(TransizioneNegata):
            avanza(c, "chiusa")

    def test_chiusura_con_pendenza_documentata(self):
        c = porta_a(Commessa(id="E-2"), "consegnata")
        avanza(c, "chiusa", pendenza_documentata=True)
        self.assertEqual(c.stato, "chiusa")

    def test_stato_economico_non_altera_lo_stato_produttivo(self):
        c = porta_a(Commessa(id="E-3"), "consegnata")
        registra_stato_economico(c, "parziale")
        self.assertEqual(c.stato, "consegnata")
        self.assertEqual(c.stato_economico, "parziale")

    def test_stato_economico_sconosciuto_rifiutato(self):
        c = Commessa(id="E-4")
        with self.assertRaises(ValueError):
            registra_stato_economico(c, "gratis")


if __name__ == "__main__":
    unittest.main()
