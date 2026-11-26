from abc import ABC, abstractmethod
import re


def verifier_luhn_simplifie(numero_carte: str) -> bool:
    """Vérification simplifiée d'un numéro de carte via l'algorithme de Luhn."""
    chiffres = re.sub(r"\D", "", numero_carte)
    if len(chiffres) < 12 or len(chiffres) > 19:
        return False

    total = 0
    chiffres_inverses = chiffres[::-1]
    for index, caractere in enumerate(chiffres_inverses):
        chiffre = int(caractere)
        if index % 2 == 1:
            double = chiffre * 2
            total += double - 9 if double > 9 else double
        else:
            total += chiffre

    return total % 10 == 0


class Paiement(ABC):
    """Classe abstraite représentant un paiement."""

    def __init__(self, montant: float):
        if not isinstance(montant, (int, float)) or isinstance(montant, bool) or montant <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        self._montant = float(montant)

    @property
    def montant(self) -> float:
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        """Exécute le paiement et retourne un message de confirmation."""
        pass


class CarteBancaire(Paiement):
    """Paiement par carte bancaire."""

    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        numero_nettoye = re.sub(r"\s+", "", str(numero))
        cvv_str = str(cvv).strip()

        if not verifier_luhn_simplifie(numero_nettoye):
            raise ValueError("Numéro de carte bancaire invalide (échec Luhn ou longueur incorrecte).")
        if not re.fullmatch(r"\d{3,4}", cvv_str):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")

        self._numero = numero_nettoye
        self._cvv = cvv_str

    def payer(self) -> str:
        masque = f"**** **** **** {self._numero[-4:]}"
        return f"Paiement par CarteBancaire de {self._montant:.2f} EUR effectué avec la carte {masque}."


class PayPal(Paiement):
    """Paiement via PayPal."""

    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        email_str = str(email).strip()
        token_str = str(token).strip()

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email_str):
            raise ValueError("Adresse e-mail PayPal invalide.")
        if len(token_str) < 6:
            raise ValueError("Le token d'API PayPal est invalide ou trop court.")

        self._email = email_str
        self._token = token_str

    def payer(self) -> str:
        return f"Paiement par PayPal de {self._montant:.2f} EUR effectué pour le compte {self._email}."


class Crypto(Paiement):
    """Paiement en cryptomonnaie."""

    RESEAUX_VALIDES = {"BTC", "ETH", "SOL", "LTC", "USDT"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        wallet_str = str(wallet_id).strip()
        reseau_str = str(reseau).strip().upper()

        if len(wallet_str) < 10:
            raise ValueError("Identifiant de portefeuille (wallet_id) invalide.")
        if reseau_str not in self.RESEAUX_VALIDES:
            raise ValueError(f"Réseau crypto non supporté : {reseau_str}.")

        self._wallet_id = wallet_str
        self._reseau = reseau_str

    def payer(self) -> str:
        wallet_court = f"{self._wallet_id[:6]}...{self._wallet_id[-4:]}"
        return f"Paiement par Crypto ({self._reseau}) de {self._montant:.2f} EUR envoyé vers {wallet_court}."


def traiter_paiements(liste: list[Paiement]) -> list[str]:
    """Parcourt une liste de paiements, appelle payer() sur chacun et affiche la confirmation."""
    confirmations = []
    for paiement in liste:
        message = paiement.payer()
        print(message)
        confirmations.append(message)
    return confirmations


if __name__ == "__main__":
    # Numéros valides selon l'algorithme de Luhn pour la démonstration
    carte_1 = CarteBancaire(120.50, "4532015112830366", "123")
    carte_2 = CarteBancaire(49.99, "4916458932145670", "456")

    paypal_1 = PayPal(75.00, "client1@exemple.com", "tok_live_987654321")
    paypal_2 = PayPal(15.25, "client2@exemple.com", "tok_live_123456789")

    crypto_1 = Crypto(250.00, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH")
    crypto_2 = Crypto(500.00, "bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh", "BTC")

    paiements = [carte_1, carte_2, paypal_1, paypal_2, crypto_1, crypto_2]
    traiter_paiements(paiements)