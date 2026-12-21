import os
from tkinter import filedialog

HTML = "<p>test</p>"
CSS = "* { margin: 0; }"
JS = "console.log('ok')"

dossier = filedialog.askdirectory()
os.mkdir(dossier + "/assets")
os.mkdir(dossier + "/assets/img")
os.mkdir(dossier + "/assets/css")
os.mkdir(dossier + "/assets/js")

f = open(dossier + "/index.html", "w")
f.write(HTML)
f.close()
f = open(dossier + "/assets/css/style.css", "w")
f.write(CSS)
f.close()
f = open(dossier + "/assets/js/script.js", "w")
f.write(JS)
f.close()