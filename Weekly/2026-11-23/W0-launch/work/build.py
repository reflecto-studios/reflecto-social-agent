svg = open("mark.svg", encoding="utf-8").read()
html = open("trailer.src.html", encoding="utf-8").read()
html = html.replace("<!--MARK_BIG-->", svg.replace("<svg ", '<svg style="width:100%;height:auto;overflow:visible" ', 1))
open("trailer.html", "w", encoding="utf-8").write(html)
