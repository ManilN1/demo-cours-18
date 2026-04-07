class Cegep :
    def __init__(self, p_nom, p_departements:list['Departement'] = []):
        self.nom = p_nom
        self.departements = p_departements


class Departement :
    def __init__(self, p_nom, p_employes:list["Professeur"]):
        self.nom = p_nom
        self.employes = p_employes
    

class Professeur :
    def __init__(self, p_nom) :
        self.nom = p_nom


if __name__ == '__main__' :
    p1 = Professeur("Pierre-Paul Gallant")
    p2 = Professeur("Joris Deguet")
    p3 = Professeur("Maxime Lanthier")
    p4 = Professeur("Gabriel Jean")

    d1 = Departement("Info", p_employes=[p1,p2])
    d2 = Departement("Data", p_employes=[p3, p4])

    C = Cegep("Édouard-Montpetit", [d1, d2])