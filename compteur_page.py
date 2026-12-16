"""Exercice 1 : attribut de classe et attribut d'instance."""


class CompteurPage:
    total_visites = 0  # Attribut de classe : partagé par toutes les instances

    def __init__(self, nom_page):
        self.nom_page = nom_page  # Attributs d'instance : propres à chaque objet
        self.visites = 0
        # Créer une page n'est pas une visite : on n'incrémente pas le total ici

    def ajouter_visite(self):
        self.visites += 1
        CompteurPage.total_visites += 1

    def afficher_statistiques(self):
        return f"Page '{self.nom_page}': {self.visites} visites. Total global: {CompteurPage.total_visites}"


if __name__ == "__main__":
    page1 = CompteurPage("Accueil")
    page2 = CompteurPage("Contact")
    page1.ajouter_visite()
    page1.ajouter_visite()
    page2.ajouter_visite()
    print(page1.afficher_statistiques())
    print(page2.afficher_statistiques())
    print(CompteurPage.total_visites)  # 3
