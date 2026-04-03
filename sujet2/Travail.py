import csv
import json


# Tâche 1 :
def lire_csv():
    employes = []
    with open('employes.csv', 'r', encoding='utf-8') as fichier:
        lecteur = csv.DictReader(fichier)
        for ligne in lecteur:
            # Conversion des valeurs textuelles en nombres
            ligne['salaire'] = float(ligne['salaire'])
            ligne['prime'] = float(ligne['prime'])
            employes.append(ligne)
    return employes


# Affichage des informations des employés
def afficher_employes(employes):
    print("\nInformations des employés:")
    for emp in employes:
        print(f"ID: {emp['id']}, Nom: {emp['nom']}, Prénom: {emp['prenom']}, "
              f"Poste: {emp['poste']}, Salaire: {emp['salaire']}, Prime: {emp['prime']}")


# Tâche 2 :
def calculer_salaire_total(employes):
    for emp in employes:
        emp['salaire_total'] = emp['salaire'] + emp['prime']
    return employes


def afficher_salaires_totaux(employes):
    print("\nEmployés avec leurs salaires totaux:")
    for emp in employes:
        print(f"{emp['nom']} {emp['prenom']}: {emp['salaire_total']}")


# Tâche 3 :
def exporter_json(employes):
    with open('employes_salaire.json', 'w', encoding='utf-8') as fichier:
        json.dump(employes, fichier, indent=2, ensure_ascii=False)


# Tâche 4 :
def calculs_supplementaires(employes):
    # a) le salaire total moyen
    moyenne = sum(emp['salaire_total'] for emp in employes) / len(employes)
    print(f"\na) Salaire total moyen: {moyenne:.2f}")

    # b)  le salaire total maximum
    emp_max = max(employes, key=lambda x: x['salaire_total'])
    print(f"b) Salaire maximum: {emp_max['salaire_total']} "
          f"(Employé: {emp_max['nom']} {emp_max['prenom']})")

    # c)  salaire > 4500
    count_sup_4500 = sum(1 for emp in employes if emp['salaire_total'] > 4500)
    print(f"c) Nombre d'employés avec salaire > 4500: {count_sup_4500}")

    # d) ordre décroissant
    employes_tries = sorted(employes, key=lambda x: x['salaire_total'], reverse=True)
    print("\nd) Employés triés par salaire total:")
    for emp in employes_tries:
        print(f"{emp['nom']} {emp['prenom']}: {emp['salaire_total']}")


def main():
    # Lecture des données
    employes = lire_csv()

    # Affichage des informations initiales
    afficher_employes(employes)

    # Calcul et affichage des salaires totaux
    employes = calculer_salaire_total(employes)
    afficher_salaires_totaux(employes)

    # Export vers JSO
    exporter_json(employes)
    print("\nLes données ont été exportées vers employes_salaire.json")

    # Exécution des calculs supplémentaires
    calculs_supplementaires(employes)


if __name__ == "__main__":
    main()