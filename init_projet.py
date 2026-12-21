import os
import tkinter as tk
from tkinter import filedialog

HTML_FICHIER = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Projet</title>
    <link rel="stylesheet" href="./assets/css/style.css">
</head>
<body>
    <main>
        <h1>Bonjour</h1>
    </main>
    <script src="./assets/js/script.js"></script>
</body>
</html>"""

CSS_FICHIER = """* {
    box-sizing: border-box;
    padding: 0;
    margin: 0;
}"""

JS_FICHIER = """console.log("script charge")"""

chemin = filedialog.askdirectory(title="Choisir le dossier du projet")
if not chemin:
    print("Aucun dossier sélectionné.")
else:
    dossier_cible = chemin 
    dossiers = [os.path.join(dossier_cible, "assets", "img"), os.path.join(dossier_cible, "assets", "css"), os.path.join(dossier_cible, "assets", "js")]
    
    for dossier in dossiers:
        os.makedirs(dossier, exist_ok=True) 
    
    fichiers = {os.path.join(dossier_cible, "index.html"): HTML_FICHIER, os.path.join(dossier_cible, "assets", "css", "style.css"): CSS_FICHIER, os.path.join(dossier_cible, "assets", "js", "script.js"): JS_FICHIER} 
    for fichier, contenu in fichiers.items():
        with open(fichier, "w", encoding="utf-8") as f:
            f.write(contenu)  
        print(f"{fichier} créé")

    print(f"\nStructure prête dans : {dossier_cible}")