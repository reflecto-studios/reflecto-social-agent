"""Build trailer.html from trailer.src.html, injecting the brand mark. Usage: python build.py"""
from _find_mark import inject

html = open("trailer.src.html", encoding="utf-8").read()
open("trailer.html", "w", encoding="utf-8").write(inject(html))
print("wrote trailer.html")
