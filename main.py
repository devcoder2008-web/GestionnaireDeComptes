from models import Compte
from services import GestionComptes
from utils import creer_compte

gestion_comptes = GestionComptes()
commandes = ["Ajouter un compte", "Modifier un compte", "Afficher les comptes", "Rechercher un compte", "Supprimer un compte", "Quitter"]

while True:
    print("\nMenu:")
    for i, commande in enumerate(commandes, start=1):
        print(f"{i}. {commande}")

    choix = input("Veuillez choisir une option (1-6): ")
    
    if choix == "1":
        nouveau_compte = Compte(*creer_compte()) # jutilise "*" pour transmettre les informations de "creer_compte() -> tuple" à Compte
        try:
            if gestion_comptes.ajouter_compte(nouveau_compte):
                print("Compte ajouté avec succès.")
            else:
                print("Un compte avec ce pseudonyme existe déjà.")
        except ValueError as e:
            print(f"Erreur: {e}")
            
    elif choix == "2":
        index = int(input("Entrez l'index du compte à modifier: ")) - 1
        mot_de_passe = input("Entrez le mot de passe: ")
        
        if not gestion_comptes.modifier_compte(index, mot_de_passe):
            print("Modification échouée, vérifiez les informations fournies.")
        else:
            nouvelles_infos = creer_compte()
            gestion_comptes.modifier_compte(index, mot_de_passe, *nouvelles_infos)
            print("Compte modifié avec succès.")
        
    elif choix == "3":
        gestion_comptes.afficher_comptes()
        
    elif choix == "4":
        recherche = input("Entrez le pseudonyme à rechercher: ")
        gestion_comptes.rechercher_compte(recherche)
        
    elif choix == "5":
        index = int(input("Entrez l'index du compte à supprimer: ")) - 1
        mot_de_passe = input("Entrez le mot de passe: ")
        gestion_comptes.supprimer_compte(index, mot_de_passe)
        
    elif choix == "6":
        print("Au revoir!")
        break
    else:
        print("Option invalide. Veuillez choisir une option valide.")
