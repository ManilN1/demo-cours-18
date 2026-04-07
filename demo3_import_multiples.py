# Plutôt que d'accumuler TOUTES mes classes dans un même répertoire,
# nous allons les placer dans un répertoire "ressources"

from ressources import *

m_e = Moteur_Electrique(2700)
r = Reservoir(60)

v1 = Voiture("Volvo", m_e, r)

# Cette voiture faire réellement de la composition d'objet. Les objets moteurs et reservoirs n'existent pas hors l'instance "v2"
v2 = Voiture("Audi", Moteur_Essence(1800), Reservoir(70))





print(f"Voiture 1. Marque : {v1.marque}, avec un moteur de {v1.moteur.puissance} HP !")
print(f"Voiture 2. Marque : {v2.marque}, avec un moteur de {v2.moteur.puissance} HP !")

