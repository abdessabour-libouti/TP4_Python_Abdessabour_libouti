import unittest
from paiements import CarteBancaire, PayPal, Crypto, traiter_paiements


class TestPaiements(unittest.TestCase):
    def setUp(self):
        self.carte = CarteBancaire(85.00, "4532015112830366", "123")
        self.paypal = PayPal(40.50, "acheteur@mail.com", "secret_token_123")
        self.crypto = Crypto(199.99, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH")

    def test_message_carte_bancaire(self):
        msg = self.carte.payer()
        self.assertIn("CarteBancaire", msg)
        self.assertIn("85.00", msg)

    def test_message_paypal(self):
        msg = self.paypal.payer()
        self.assertIn("PayPal", msg)
        self.assertIn("40.50", msg)

    def test_message_crypto(self):
        msg = self.crypto.payer()
        self.assertIn("Crypto", msg)
        self.assertIn("199.99", msg)

    def test_montant_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(0, "test@mail.com", "token_valide_123")
        with self.assertRaises(ValueError):
            Crypto(-10.0, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "BTC")

    def test_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(50.0, "4532015112830367", "123")  # Chiffre de contrôle Luhn faux
        with self.assertRaises(ValueError):
            CarteBancaire(50.0, "4532015112830366", "12")    # CVV trop court

    def test_traiter_paiements(self):
        resultats = traiter_paiements([self.carte, self.paypal, self.crypto])
        self.assertEqual(len(resultats), 3)


if __name__ == "__main__":
    unittest.main()