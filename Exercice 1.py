class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"

class Vache(Animal):
    def parler(self):
        return "Meuh !"
class Robot:
    def __init__(self, nom="R2-D2"):
        self.nom = nom

    def parler(self):
        return f"[{self.nom}] Bip boop !"

def faire_parler(animal):
    print(animal.parler())

animaux = [Chien(), Chat(), Chien(), Vache(),Robot("Atlas")]
for a in animaux:
    faire_parler(a)
