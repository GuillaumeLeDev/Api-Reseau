# === PUT et DELETE : modifier et supprimer une ressource ===
# On complète le cycle CRUD

import requests

# === PUT : modifier une ressource existante ===
# Cas métier : on change le statut d'une machine dans l'inventaire

url_put = "https://jsonplaceholder.typicode.com/users/1"

modifications = {
    "name": "PC-LYON-042",
    "email": "pc-lyon-042@bpce.fr",
    "phone": "STATUT: a_renouveler"      # on détourne le champ pour simuler
}

reponse_put = requests.put(url_put, json=modifications)
print("=== PUT (modifier) ===")
print(f"Code HTTP : {reponse_put.status_code}")
donnees = reponse_put.json()
print(f"Nom modifié : {donnees['name']}")
print(f"Nouveau statut : {donnees['phone']}")


# === DELETE : supprimer une ressource ===
# Cas métier : retirer une machine décommissionnée de l'inventaire

url_delete = "https://jsonplaceholder.typicode.com/users/1"

reponse_delete = requests.delete(url_delete)
print("\n=== DELETE (supprimer) ===")
print(f"Code HTTP : {reponse_delete.status_code}")

if reponse_delete.status_code == 200:
    print("✅ Ressource supprimée avec succès")