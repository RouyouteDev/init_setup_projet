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
    <header>
        <nav>
        </nav>
    </header>

    <main>
        <section>
        </section>
    </main>
    
    <footer>
    </footer>
    
    <script src="./assets/js/script.js"></script>
</body>
</html>"""

CSS_FICHIER = """@import url('https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap');

:root {
    --primary-color: #2F2FA2;
    --secondary-color: #242582;
    --tertiary-color: #553D67;
    --quaternary-color: #99738E;
    --accent-color: #F64C72;

    --font-tiny: 0.75rem;
    --font-small: 0.875rem;
    --font-regular: 1rem;
    --font-medium: 1.25rem;
    --font-big: 1.75rem;
    --font-huge: 2.5rem;
    --font-giant: 3.5rem;
    --font: "Inter";
}

* {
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