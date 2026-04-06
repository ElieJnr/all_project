import urllib.request
import json
import os
import subprocess

# --- CONFIGURATION ---
GIT_DOMAIN = "https://learn.zone01dakar.sn/git"
TOKEN = "b1cfd24068f64dfe15e7aa0f7cd24bab60bee93f" # <-- Ton token entre les guillemets

print("🔍 Récupération de TOUS tes projets (avec pagination)...")

all_repos = []
page = 1

# 1. On boucle sur toutes les pages de l'API jusqu'à ce qu'il n'y ait plus rien
while True:
    api_url = f"{GIT_DOMAIN}/api/v1/user/repos?limit=50&page={page}"
    
    req = urllib.request.Request(api_url)
    req.add_header("Authorization", f"token {TOKEN}")
    req.add_header("Accept", "application/json")
    
    try:
        with urllib.request.urlopen(req) as response:
            repos = json.loads(response.read().decode('utf-8'))
            
            if len(repos) == 0:
                break # Plus aucun projet sur cette page, on arrête de chercher
                
            all_repos.extend(repos)
            print(f"📄 Page {page} récupérée ({len(repos)} dépôts trouvés...)")
            page += 1
            
    except Exception as e:
        print(f"⚠️ Erreur lors de la récupération : {e}")
        break

print(f"\n✅ {len(all_repos)} dépôts trouvés au TOTAL ! Début du téléchargement...\n")

# 2. On télécharge tout
for repo in all_repos:
    # On utilise 'full_name' (ex: "moustapha/ascii-art") et on remplace le '/' par '_'
    # Ca donne "moustapha_ascii-art", pour éviter que les projets collab ne s'écrasent
    folder_name = repo['full_name'].replace("/", "_")
    
    https_url = repo['clone_url']
    clone_url = https_url.replace("https://", f"https://oauth2:{TOKEN}@")
    
    if os.path.exists(folder_name):
        print(f"⏭️  Le dossier '{folder_name}' existe déjà, on le passe.")
        continue
        
    print(f"📥 Clonage de {folder_name}...")
    
    # On exécute la commande en précisant le nom du dossier cible
    result = subprocess.run(["git", "clone", clone_url, folder_name], capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"❌ Erreur sur {folder_name} : {result.stderr.strip()}")
    else:
        print(f"✅ {folder_name} cloné avec succès !")

print("\n🎉 TERMINÉ ! Tous tes projets personnels et collaboratifs sont sauvegardés.")