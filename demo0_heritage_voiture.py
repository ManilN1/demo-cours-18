# Voitures par héritage

class Voiture:
    def __init__(self,p_marque):
        self.marque = p_marque

class Voiture_Moteur (Voiture) :
    def __init__(self, p_marque, p_reservoir):
        super().__init__(p_marque)
        self.reservoir = p_reservoir

class Voiture_Electrique(Voiture) :
    def __init__(self, p_marque, p_autonomie):
        super().__init__(p_marque)
        self.autonomie = p_autonomie

class Pickup(Voiture_Moteur) :
    def __init__(self, p_marque, p_reservoir, p_puissance):
        super().__init__(p_marque, p_reservoir)
        self.puissance = p_puissance


p1 = Pickup("toyota", 150, 200)
print()