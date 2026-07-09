# -*- coding: utf-8 -*-
"""Handoff para Janaly — parte de Interior de la tienda (MAC), trabajo de Trade."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL  = RGBColor(0x1F, 0x38, 0x64)
AZUL2 = RGBColor(0x2E, 0x5B, 0x9E)
GRIS  = RGBColor(0x59, 0x59, 0x59)
AMBAR = RGBColor(0x9C, 0x63, 0x00)
VERDE = RGBColor(0x2E, 0x6B, 0x2E)
NEGRO = RGBColor(0x22, 0x22, 0x22)

doc = Document()
n = doc.styles['Normal']; n.font.name = 'Calibri'; n.font.size = Pt(11); n.font.color.rgb = NEGRO
n.paragraph_format.space_after = Pt(5); n.paragraph_format.line_spacing = 1.12
for s in doc.sections:
    s.top_margin = Inches(0.85); s.bottom_margin = Inches(0.85)
    s.left_margin = Inches(0.9); s.right_margin = Inches(0.9)

def shade(p, c):
    pPr = p._p.get_or_add_pPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),c); pPr.append(shd)
def borde_caja(p, c):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement('w:pBdr')
    for lado in ('top','left','bottom','right'):
        e = OxmlElement('w:'+lado); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'6')
        e.set(qn('w:space'),'6'); e.set(qn('w:color'),c); b.append(e)
    pPr.append(b)
def borde_inf(p, c='1F3864', sz='12'):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement('w:pBdr'); bot = OxmlElement('w:bottom')
    bot.set(qn('w:val'),'single'); bot.set(qn('w:sz'),sz); bot.set(qn('w:space'),'4'); bot.set(qn('w:color'),c)
    b.append(bot); pPr.append(b)
def tit(t, size, color, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=12, sa=4, it=False):
    p = doc.add_paragraph(); p.alignment = align
    p.paragraph_format.space_before = Pt(sb); p.paragraph_format.space_after = Pt(sa)
    r = p.add_run(t); r.bold = bold; r.italic = it; r.font.size = Pt(size); r.font.color.rgb = color
    return p
def par(runs, justify=True, sa=5):
    p = doc.add_paragraph()
    if justify: p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(sa)
    if isinstance(runs, str): runs = [(runs, False, False)]
    for t, b, i in runs:
        r = p.add_run(t); r.bold = b; r.italic = i
    return p
def bullet(runs, nivel=0):
    p = doc.add_paragraph(style='List Bullet' if nivel==0 else 'List Bullet 2')
    p.paragraph_format.space_after = Pt(2)
    if isinstance(runs, str): runs = [(runs, False, False)]
    for t, b, i in runs:
        r = p.add_run(t); r.bold = b; r.italic = i
    return p
def propuesta(txt):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(3); p.paragraph_format.space_before = Pt(2)
    r = p.add_run("💡 PROPUESTA: "); r.bold = True; r.font.color.rgb = VERDE
    r2 = p.add_run(txt)
    shade(p, 'ECF5EC'); borde_caja(p, 'BBD9BB')

# ===== PORTADA =====
tit("Insumo para la parte de INTERIOR de la tienda", 19, AZUL, align=WD_ALIGN_PARAGRAPH.CENTER, sb=2, sa=2)
tit("Análisis del punto de venta físico — MAC Cosmetics", 13, AZUL2, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=2)
p = tit("Material para Janaly · Trabajo de Trade Marketing y Merchandising", 10, GRIS, bold=False, it=True,
        align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=4); borde_inf(p)

c = par([("Cómo usar esto: ", True, False),
    ("son las observaciones de las visitas a tienda, ya ordenadas y mapeadas a lo que el profe pide en el "
     "interior. Las viñetas marcan ", False, False),
    ("[obs]", False, True), (" lo que se ve en foto y ", False, False), ("[inf]", False, True),
    (" lo que se infiere. Cada frente cierra con una ", False, False),
    ("propuesta", True, False), (" — recuerda que el profe evalúa por propuestas, no por describir.", False, False)],
    sa=5)
shade(c, 'FDF3E0'); borde_caja(c, 'E8C77E')

# ===== NOTA FORMATOS =====
tit("Dato clave: visitamos DOS formatos de MAC", 12.5, AMBAR, sb=10, sa=3)
bullet([("Formato 1 — MAC counter dentro de Ripley: ", True, False),
        ("corner de marca en una tienda por departamento. Espacio acotado, foco en categorías (labios, gloss) "
         "y zona de asesoría.", False, False)])
bullet([("Formato 2 — MAC tienda propia en Jockey Plaza: ", True, False),
        ("boutique standalone, formato completo con fachada, recorrido, New + Now, Backstage y Charm Bar.", False, False)])
par([("Esto da un eje de comparación potente: ", True, False),
     ("misma marca, dos formatos, distinta ejecución de interior. Sirve para mostrar cómo el merchandising se "
      "adapta al tipo de punto de venta.", False, False)])

# ===== RECORRIDO AUDITADO (5 frentes) =====
b = tit("A. Recorrido auditado del interior (5 frentes) — MAC tienda propia, Jockey Plaza", 14, AZUL, sb=16, sa=3)
borde_inf(b)

tit("1. Acceso y ubicación / primera impresión", 12, AZUL2, sb=8, sa=2)
bullet([("[obs] Fachada de bloque negro de alto contraste, logo MAC iluminado en blanco y pantallas digitales "
         "visibles desde el pasillo del mall.", False, False)])
bullet([("[obs] Rodeada de operadores de moda/belleza (Aruma, Oysho, Steve Madden, Stradivarius). Pantalla "
         "vertical exterior y corner promocional con campaña Lipglass.", False, False)])
bullet([("[inf] Primera impresión: maquillaje profesional, urbano, alto impacto visual — más \"backstage\" que "
         "boutique de lujo clásica. Capta tráfico no intencional del mall.", False, False)])
propuesta("Señal visual exterior que conecte el corner Lipglass con la entrada (\"pruébalo aquí / descubre más "
          "tonos dentro\") para convertir tráfico de pasillo en ingreso a tienda.")

tit("2. Layout y flujo (diseño funcional / circulación)", 12, AZUL2, sb=8, sa=2)
bullet([("[obs] Entrada abierta: se ve producto, pantallas y actividad desde el pasillo. Zonas diferenciadas: "
         "labios, rostro/base, ojos, glow/gloss, New + Now y MAC Backstage.", False, False)])
bullet([("[obs] El recorrido combina paredes lineales laterales, muebles verticales, mostrador central/frontal "
         "y estaciones de maquillaje con espejos.", False, False)])
bullet([("[inf] Zonas calientes: entrada, pantallas Lipglass, mostrador New + Now, lineales frontales, corner "
         "externo. Zonas frías: laterales internos y zonas profundas de servicio.", False, False)])
bullet([("[inf] Recorrido del shopper: estímulo visual → categoría específica → prueba/asesoría en Backstage.", False, False)])
propuesta("Ruta visual simple dentro de la tienda — \"1. Encuentra tu zona / 2. Prueba tu tono / 3. Completa tu "
          "look\" — para que el shopper principiante no se pierda entre tantas categorías.")

tit("3. Exhibición y mobiliario (gestión del lineal)", 12, AZUL2, sb=8, sa=2)
bullet([("[obs] Producto agrupado por zonas del rostro: labios, rostro/base, ojos, glow/gloss y prep/fijación. "
         "Lineales densos con muchos tonos y formatos.", False, False)])
bullet([("[obs] Pared de labios organizada por acabados/beneficios (Satin, Matte, Locked Kiss, Lipglass). "
         "Testers visibles en lineales y estaciones.", False, False)])
bullet([("[obs] Mobiliario: negro brillante, espejos, iluminación blanca, pantallas y superficies cromadas — "
         "estética \"fashion/backstage\", no lujo clásico.", False, False)])
bullet([("[obs] Color como código de categoría: rosado/rojo domina en labios; negro y tonos fríos en ojos.", False, False)])
bullet([("[inf] El lineal vertical de campaña funciona como \"vendedor silencioso\": agrupa por BENEFICIO de uso "
         "(\"gloss cero pegajoso\", \"glow de la vida real\", \"2 en 1 balm + blush\") y explica por qué comprar.", False, False)])
bullet([("[inf] Riesgo: la alta densidad de producto puede saturar al shopper principiante.", False, False)])
propuesta("Guías por nivel de experiencia (principiante / intermedio / pro) en rostro y labios, para convertir "
          "la alta variedad en una elección más fácil.")

tit("4. Fuerza de ventas y servicio", 12, AZUL2, sb=8, sa=2)
bullet([("[obs] Zona MAC Backstage: sillas de maquillaje, espejos grandes iluminados, aros de luz y mesas de "
         "aplicación. Permite servicio individualizado y armado de looks.", False, False)])
bullet([("[inf] El personal actúa como makeup artist (orienta tono, acabado, aplicación, combinaciones), no "
         "solo como vendedor. Asesoría clave en rostro/base (tono, cobertura, acabado).", False, False)])
propuesta("Mini protocolo de abordaje por zona — labios: \"¿buscas brillo, duración o volumen?\"; rostro: "
          "\"¿tono exacto, cobertura o acabado?\"; ojos: \"¿diario, noche o impacto?\" — para reducir fricción.")

tit("5. Publicidad y campaña visible (material POP)", 12, AZUL2, sb=8, sa=2)
bullet([("[obs] Campaña más visible: MAC Lipglass (claims \"se siente como en el aire\", \"cero pegajoso\"). "
         "Pantallas verticales, superiores e interiores con modelos, producto y claims.", False, False)])
bullet([("[obs] Zona New + Now con gift set \"Mamá solo usa MAC\" (S/319). MAC Charm Bar de personalización. "
         "Manifiesto \"All Ages. All Races. All Genders.\" en fachada/interior.", False, False)])
bullet([("[inf] Lipglass = campaña táctica de conversión; el manifiesto = branding permanente. El mostrador "
         "frontal integra branding y venta.", False, False)])
propuesta("Junto al POP de Lipglass, una mecánica de prueba tipo \"Prueba 3 acabados en 2 minutos\" para "
          "convertir la atención de pantalla en interacción con el producto.")

# ===== B. ANALISIS POR ZONAS =====
b = tit("B. Análisis de zonas destacadas (para profundizar el interior)", 14, AZUL, sb=16, sa=3)
borde_inf(b)
bullet([("Zona New + Now: ", True, False), ("exhibición secundaria de alto impacto. Comunica novedad y urgencia "
        "(\"esto es nuevo, míralo ahora\"). Activa compra por impulso. → merchandising de seducción + gestión.", False, False)])
bullet([("Mostrador frontal / ocasión de compra: ", True, False), ("gift sets con precio visible (S/319) en fechas "
        "comerciales (Día de la Madre). MAC no solo vende producto, vende regalo. → seducción + cross selling empaquetado.", False, False)])
bullet([("MAC Charm Bar: ", True, False), ("personalización (agregar algo propio al producto). Convierte la compra "
        "en experiencia. → merchandising de relación + cross selling + permanencia en tienda.", False, False)])
bullet([("Zona Labios (counter Ripley): ", True, False), ("color como código de categoría, testers para comparar "
        "tonos, sublíneas destacadas. Permite cross selling (labial + delineador + gloss + kit). → presentación + seducción.", False, False)])
bullet([("Lineal vertical \"vendedor silencioso\": ", True, False), ("agrupa por beneficio de uso, con pantalla "
        "ancla arriba. Secuencia: pantalla atrae → mueble explica → producto se prueba → asesora recomienda → compra.", False, False)])

# ===== C. TIPOS DE MERCHANDISING =====
b = tit("C. Tipos de merchandising evidenciados (mapeo a la teoría de clase)", 14, AZUL, sb=16, sa=3)
borde_inf(b)
for k, v in [
    ("Surtido", "amplio y profesional; muchos tonos y formatos visibles por categoría."),
    ("Presentación", "producto agrupado por categoría/beneficio y ordenado para comparar tonos."),
    ("Seducción", "New + Now, claims sensoriales (brillo, volumen, glow), campaña visual, gift sets."),
    ("Gestión", "uso vertical del espacio y lineales por rotación; el mueble rentabiliza la superficie."),
    ("Relación", "Charm Bar, personalización, regalo, asesoría de beauty advisors."),
]:
    bullet([(k + ": ", True, False), (v, False, False)])

# ===== D. COMPARACION MAC vs DIOR =====
b = tit("D. Comparación MAC vs Dior (para el store check competitivo)", 14, AZUL, sb=16, sa=3)
borde_inf(b)
tabla = doc.add_table(rows=1, cols=3); tabla.style = 'Light Grid Accent 1'
hdr = tabla.rows[0].cells
for i, t in enumerate(['Variable', 'MAC', 'Dior']):
    hdr[i].text = ''; r = hdr[i].paragraphs[0].add_run(t); r.bold = True
filas = [
    ("Espacios destacados", "Activar producto, campaña y personalización", "Elevar lujo y valor simbólico"),
    ("Materiales / estética", "Brillo metálico, negro, pantallas (energía, técnica, actualidad)", "Blanco, dorado, espacios vacíos (ritual, aspiración)"),
    ("Personalización", "Charm Bar / experiencia visible", "Menos visible"),
    ("Precio", "Más visible en campañas", "Menos protagonista"),
    ("Objetivo", "Activar conversión", "Elevar deseo"),
]
for f in filas:
    cells = tabla.add_row().cells
    for i, t in enumerate(f):
        cells[i].text = t
par([("Frase para el informe: ", True, False),
     ("\"MAC compite desde expertise, variedad y prueba; Dior compite desde lujo, aspiracionalidad y control de "
      "la experiencia.\"", False, True)], sa=4)

# ===== E. FRASES LISTAS =====
b = tit("E. Frases listas para pegar en el informe", 14, AZUL, sb=16, sa=3)
borde_inf(b)
for f in [
    "El análisis del punto de venta físico permite observar cómo la marca traduce su posicionamiento en decisiones de espacio, mobiliario y circulación.",
    "MAC usa el mostrador frontal como punto caliente artificial para destacar lanzamientos y campañas de ocasión.",
    "El lineal vertical de MAC funciona como un vendedor silencioso: combina producto, pantalla y claims de beneficio para reducir la fricción de decisión.",
    "La tienda MAC articula identidad de marca, lineales técnicos y activaciones comerciales en un mismo recorrido.",
]:
    bullet([(f, False, True)])

# pie
pie = doc.add_paragraph(); pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
pie.paragraph_format.space_before = Pt(14)
r = pie.add_run("Insumo de trabajo · Compilado el 17-jun-2026 a partir de las visitas a MAC (Ripley y Jockey Plaza)")
r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GRIS

out = "/mnt/c/Users/Usuario/Downloads/Insumo-Interior-Tienda-MAC-Janaly.docx"
doc.save(out)
print("Guardado en:", out)
