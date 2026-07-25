from json import dump, load


def sauvegarder_comptes(nom_fichier, comptes):
    with open(nom_fichier, 'w+') as fichier:
        dump([compte.returner_info() for compte in comptes], fichier, indent=4)


def charger_comptes(nom_fichier):
    try:
        with open(nom_fichier, 'r') as fichier:
            return load(fichier)
    except FileNotFoundError:
        print(f"Le fichier '{nom_fichier}' n'existe pas.")
        return []
