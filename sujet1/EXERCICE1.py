noms = ["alami", "kabiri", "rami", "morabit", "JAAFARI"]

with open("noms.txt", "w") as fichier:
    for i, nom in enumerate(noms, start=1):
        fichier.write(f"{i}. {nom.upper()}\n")