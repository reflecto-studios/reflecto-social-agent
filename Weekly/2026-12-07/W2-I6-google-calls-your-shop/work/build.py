"""Build trailer.html from trailer.src.html: brand mark + scene timing (timing.json). Usage: python build.py"""
import json
from _find_mark import inject

html = open("trailer.src.html", encoding="utf-8").read()
html = html.replace("/*TIMING*/", "const T = " + json.dumps(json.load(open("timing.json"))) + ";")
open("trailer.html", "w", encoding="utf-8").write(inject(html))
print("wrote trailer.html")
