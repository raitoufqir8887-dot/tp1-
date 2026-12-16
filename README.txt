EXERCICES DE POO EN PYTHON (Python 3.7 ou plus)

Lancer un exercice depuis ce dossier :  python compteur_page.py

 1. compteur_page.py   Attribut de classe / attribut d'instance
 2. article.py         Données métier et calculs
 3. contact.py, carnet.py (lancer carnet.py)   Listes d'objets, propriétés
 4. cercle.py          Propriétés avec validation
 5. journal.py         Gestionnaire de contexte (with)
 6. convertisseur.py   Méthodes statiques et de classe
 7. ressource.py       __del__ et cycle de vie
 8. vecteur.py         Surcharge d'opérateurs
 9. produit.py         dataclasses
10. validateurs.py     Décorateurs de validation

CORRECTIONS PAR RAPPORT A L'ENONCE
- Ex 1 : le code incrémentait le total à la création de chaque page (résultat 5 au
  lieu des 3 attendus). Cette ligne a été retirée.
- Ex 3 : ajout de "from contact import Contact" dans carnet.py.
- Ex 5 : encodage utf-8 à la relecture ; self.fichier remis à None après fermeture.
- Ex 8 : ajout de __hash__.
- Ex 10 : @valider_positif(1, 2) sur aire() ne validait pas largeur et hauteur.
  Il est placé sur __init__, et aire() valide facteur.
  Limite : les arguments nommés (facteur=-1) ne sont pas vérifiés.
