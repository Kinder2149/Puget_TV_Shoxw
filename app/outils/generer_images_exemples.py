"""Génère les images SVG de l'émission d'exemple dans assets/exemples/ (placeholders libres de droits)."""
import os

SORTIE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "exemples")
os.makedirs(SORTIE, exist_ok=True)


def svg(corps, fond="#cfe8ff"):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">'
            '<rect width="1600" height="900" fill="%s"/>%s</svg>' % (fond, corps))


def ecrire(nom, contenu):
    with open(os.path.join(SORTIE, nom), "w", encoding="utf-8") as f:
        f.write(contenu)


# chargee-1 : 5 ballons, chapeau rouge, un renard derrière l'arbre
c = '<rect y="700" width="1600" height="200" fill="#7bc67b"/>'
c += '<rect x="1150" y="360" width="60" height="400" fill="#7a4b21"/><circle cx="1180" cy="330" r="190" fill="#2e8b3e"/>'
c += '<polygon points="1230,740 1330,560 1400,740" fill="#e87722"/><circle cx="1335" cy="560" r="40" fill="#e87722"/>'
c += '<polygon points="1320,530 1335,490 1352,530" fill="#e87722"/><circle cx="1350" cy="555" r="8" fill="#222"/>'
for i, col in enumerate(["#d92e42", "#f5b82e", "#23b8b0", "#9b59b6", "#ff7aa8"]):
    x = 200 + i * 170
    c += '<line x1="%d" y1="330" x2="%d" y2="700" stroke="#555" stroke-width="3"/><ellipse cx="%d" cy="260" rx="70" ry="90" fill="%s"/>' % (x, x, x, col)
c += '<circle cx="520" cy="620" r="70" fill="#f1c27d"/><polygon points="440,590 600,590 520,480" fill="#d92e42"/>'
c += '<rect x="440" y="585" width="160" height="14" fill="#8e1a28"/>'
ecrire("chargee-1.svg", svg(c))

# chargee-2 : 4 cadeaux, lune en croissant, maison bleue
c = '<rect y="720" width="1600" height="180" fill="#f4f0e7"/>'
c += '<circle cx="1350" cy="150" r="90" fill="#f5e6a8"/><circle cx="1395" cy="130" r="80" fill="#10305c"/>'
c += '<rect x="900" y="400" width="440" height="330" fill="#2d6fd6"/><polygon points="870,400 1120,230 1370,400" fill="#8e3b2e"/>'
c += '<rect x="1080" y="540" width="80" height="190" fill="#f4f0e7"/>'
for i, col in enumerate(["#d92e42", "#23b8b0", "#f5b82e", "#9b59b6"]):
    x = 120 + i * 180
    c += '<rect x="%d" y="610" width="140" height="130" fill="%s"/><rect x="%d" y="610" width="22" height="130" fill="#fff"/><rect x="%d" y="660" width="140" height="22" fill="#fff"/>' % (x, col, x + 59, x)
ecrire("chargee-2.svg", svg(c, "#10305c"))

# reference-1 : plombier à casquette rouge (placeholder)
c = '<circle cx="800" cy="460" r="260" fill="#f1c27d"/><path d="M540 380 Q800 130 1060 380 Z" fill="#d92e42"/>'
c += '<circle cx="800" cy="300" r="55" fill="#fff"/><text x="800" y="325" font-size="80" text-anchor="middle" font-family="Arial" font-weight="bold" fill="#d92e42">M</text>'
c += '<circle cx="710" cy="440" r="26" fill="#222"/><circle cx="890" cy="440" r="26" fill="#222"/>'
c += '<path d="M650 560 Q800 500 950 560 Q800 620 650 560 Z" fill="#4a2c0f"/>'
ecrire("reference-1.svg", svg(c, "#9ed2ff"))

# reference-2 : petits personnages bleus à bonnet blanc (placeholder)
c = '<rect y="720" width="1600" height="180" fill="#6fbf6f"/>'
for x in (400, 800, 1200):
    c += '<ellipse cx="%d" cy="600" rx="90" ry="130" fill="#3c8dde"/><circle cx="%d" cy="440" r="80" fill="#3c8dde"/>' % (x, x)
    c += '<path d="M%d 410 Q%d 290 %d 410 Z" fill="#fff"/><circle cx="%d" cy="445" r="9" fill="#222"/><circle cx="%d" cy="445" r="9" fill="#222"/>' % (x - 75, x, x + 75, x - 28, x + 28)
ecrire("reference-2.svg", svg(c, "#d9f0ff"))
print("Images d'exemple écrites dans", SORTIE)
