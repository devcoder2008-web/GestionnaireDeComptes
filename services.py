from models import Compte
from storage import charger_comptes, sauvegarder_comptes


class GestionComptes:
    def __init__(self):
        self.__comptes = []
        self.__initialiser_comptes()
        
    def ajouter_compte(self, compte):
        if not isinstance(compte, Compte):
            raise TypeError("L'objet fourni n'est pas une instance de Compte.")
        if any(c.pseudonyme == compte.pseudonyme for c in self.__comptes):
            return False
        else:
            self.__comptes.append(compte)
            sauvegarder_comptes("comptes.json", self.__comptes)
            return True

    def modifier_compte(self, index, mot_de_passe, *args):
        if 0 <= index < len(self.__comptes):
            if not self.__comptes[index].verifier_mot_de_passe(mot_de_passe):
                return False
            self.__comptes[index].modifier_info(*args)
            sauvegarder_comptes("comptes.json", self.__comptes)
            return True
        else:
            return False
        
    def afficher_comptes(self):
        if not self.__comptes:
            print("Aucun compte disponible.")
            return
        for i, compte in enumerate(self.__comptes, start=1):
            print(f"\nCompte {i}:")
            compte.afficher_info_public()
            
    def rechercher_compte(self, pseudonyme):
        resultats = [compte for compte in self.__comptes if compte.pseudonyme.lower() == pseudonyme.lower()]
        if not resultats:
            print("Aucun compte trouvé avec ce pseudonyme.")
            return
        for i, compte in enumerate(resultats, start=1):
            print(f"\nCompte trouvé {i}:")
            compte.afficher_info_public()
            
    def supprimer_compte(self, index, mot_de_passe):
        if 0 <= index < len(self.__comptes):
            if not self.__comptes[index].verifier_mot_de_passe(mot_de_passe):
                print("Mot de passe incorrect. Aucun compte supprimé.")
                return
            pseudonyme = self.__comptes.pop(index).pseudonyme
            print(f"Compte avec le pseudonyme '{pseudonyme}' supprimé.")
            sauvegarder_comptes("comptes.json", self.__comptes)
        else:
            print("Index invalide. Aucun compte supprimé.")
            
    def __initialiser_comptes(self):
        comptes_donnees = charger_comptes("comptes.json")
        self.__comptes = [Compte(**compte) for compte in comptes_donnees]
