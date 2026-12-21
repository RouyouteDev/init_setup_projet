import os
import tkinter as tk
from tkinter import filedialog

HTML_FICHIER = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Projet</title>
    <link rel="stylesheet" href="./assets/css/style.css">
</head>
<body>
    <h1>Bonjour</h1>
    <script src="./assets/js/script.js"></script>
</body>
</html>"""

CSS_FICHIER = "* { margin: 0; padding: 0; }"
JS_FICHIER = 'console.log("script charge")'

root = tk.Tk()
chemin = filedialog.askdirectory(title="Choisir un dossier")

if chemin == "":
    print("Annulé")
else:
    for nom in ["img", "css", "js"]:
        os.makedirs(os.path.join(chemin, "assets", nom), exist_ok=True)

    with open(os.path.join(chemin, "index.html"), "w", encoding="utf-8") as f:
        f.write(HTML_FICHIER)
    with open(os.path.join(chemin, "assets", "css", "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS_FICHIER)
    with open(os.path.join(chemin, "assets", "js", "script.js"), "w", encoding="utf-8") as f:
        f.write(JS_FICHIER)

    print("Projet créé dans", chemin)