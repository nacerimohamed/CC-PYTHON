# Création de la liste de dictionnaires
personnes = [
    {"nom": "ALAMI", "age": 25, "ville": "Agadir"},
    {"nom": "RAMI", "age": 30, "ville": "Ouarzazate"},
    {"nom": "KABIRI", "age": 35, "ville": "Tanger"}
]
def exporter(personnes):
    with open("personnes.txt", "w") as fichier:
        for personne in personnes:
            fichier.write(f"Nom: {personne['nom']}, Age: {personne['age']}, Ville: {personne['ville']}\n")

# Appel de la fonction pour exporter les données
exporter(personnes)
print("Les données des personnes ont été exportées dans personnes.txt.")
def importer():
    personnes_importees = []
    with open("personnes.txt", "r") as fichier:
        for ligne in fichier:
            # Suppression des espaces et des sauts de ligne
            ligne = ligne.strip()
            # Extraction des informations
            parts = ligne.split(", ")
            nom = parts[0].split(": ")[1]
            age = int(parts[1].split(": ")[1])
            ville = parts[2].split(": ")[1]
            personnes_importees.append({"nom": nom, "age": age, "ville": ville})
    return personnes_importees

# Appel de la fonction pour importer les données
personnes_importees = importer()
print("Les données des personnes ont été importées :", personnes_importees)