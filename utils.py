
def creer_compte():
    nom = input("Entrez le nom: ")
    prenom = input("Entrez le prénom: ")
    age = int(input("Entrez l'âge: "))
    pseudonyme = input("Entrez le pseudonyme: ")
    Email = input("Entrez l'Email: ")
    mot_de_passe = input("Entrez le mot de passe: ")
    numero_telephone = input("Entrez le numéro de téléphone: ")
    
    return nom, prenom, age, pseudonyme, Email, mot_de_passe, numero_telephone # envoie un tuple contenant toutes les informations du compte
