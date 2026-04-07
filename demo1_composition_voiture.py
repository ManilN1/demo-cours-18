# Voitures par héritage
from abc import ABC, abstractmethod

class Voiture:
    def __init__(self,p_marque, p_moteur:'Moteur', p_reservoir:'Reservoir'):
        self.marque = p_marque

class Moteur(ABC):
    def __init__(self, p_puissance):
        self.puissance = p_puissance
    @abstractmethod
    def demarrer(self) : pass

class Moteur_Electrique(Moteur) : pass

class Moteur_Essence(Moteur): pass

class Reservoir :
    def __init__(self, p_volume_max):
        self.volume_max = p_volume_max
        self._volume_actuel = 0
    
    def remplir(self, qte) :
        pass


if __name__ == '__main__' :
    pass
    # crée une voiture électrique
    # crée une voiture à moteur