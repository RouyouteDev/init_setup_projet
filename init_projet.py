import os
from tkinter import filedialog

HTML = "<p>test</p>"

dossier = filedialog.askdirectory()
os.mkdir(dossier + "/assets")

f = open(dossier + "/index.html", "w")
f.write(HTML)
f.close()