from dataclasses import dataclass


@dataclass
class Compte:
    __nom: str
    __prenom: str
    __age: int
    __pseudonyme: str
    __Email: str
    __mot_de_passe: str
    __numero_telephone: str = None
    
    def __post_init__(self):
        if not self.__nom or not self.__prenom or not self.__pseudonyme:
            raise ValueError("Le nom ,le prénom et le pseudonyme ne peuvent pas être vides.")
        if self.__age < 0:
            raise ValueError("L'âge ne peut pas être négatif.")
        if self.__numero_telephone is not None and len(self.__numero_telephone) < 3 and not self.__numero_telephone.isdigit():
            raise ValueError("Le numéro de téléphone est invalide.")
        if not self.__Email or "@" not in self.__Email:
            raise ValueError("Adresse e-mail invalide.")
        if len(self.__mot_de_passe) < 6:
            raise ValueError("Le mot de passe doit contenir au moins 6 caractères.")
    
    @property
    def pseudonyme(self):
        return self.__pseudonyme

    def afficher_info_public(self):
        print(f"Pseudonyme: {self.__pseudonyme}")
        print(f"Email: {self.__Email}")
        
    def afficher_info_privee(self):
        print(f"Nom: {self.__nom}")
        print(f"Prénom: {self.__prenom}")
        print(f"Âge: {self.__age}")
        print(f"Numéro de téléphone: {self.__numero_telephone}")
        
    def verifier_mot_de_passe(self, mot_de_passe):
        return self.__mot_de_passe == mot_de_passe
        
    def modifier_info(self, nom=None, prenom=None, age=None, pseudonyme=None, Email=None, mot_de_passe=None, numero_telephone=None):
        if nom is not None:
            self.__nom = nom
        if prenom is not None:
            self.__prenom = prenom
        if age is not None:
            if age < 0:
                raise ValueError("L'âge ne peut pas être négatif.")
            self.__age = age
        if pseudonyme is not None:
            self.__pseudonyme = pseudonyme
        if Email is not None:
            if not Email or "@" not in Email:
                raise ValueError("Adresse e-mail invalide.")
            self.__Email = Email
        if mot_de_passe is not None:
            if len(mot_de_passe) < 6:
                raise ValueError("Le mot de passe doit contenir au moins 6 caractères.")
            self.__mot_de_passe = mot_de_passe
        if numero_telephone is not None:
            if numero_telephone < 3:
                raise ValueError("Le numéro de téléphone est invalide.")
            self.__numero_telephone = numero_telephone

    def returner_info(self):
        return {
            "nom": self.__nom,
            "prenom": self.__prenom,
            "age": self.__age,
            "pseudonyme": self.__pseudonyme,
            "Email": self.__Email,
            "mot_de_passe": self.__mot_de_passe,
            "numero_telephone": self.__numero_telephone
        }
