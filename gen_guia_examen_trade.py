# -*- coding: utf-8 -*-
"""Guía de estudio para el examen de Trade Marketing — cálculos + teoría."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL  = RGBColor(0x1F, 0x38, 0x64)
AZUL2 = RGBColor(0x2E, 0x5B, 0x9E)
GRIS  = RGBColor(0x59, 0x59, 0x59)
AMBAR = RGBColor(0x9C, 0x63, 0x00)
ROJO  = RGBColor(0xB0, 0x2A, 0x2A)
VERDE = RGBColor(0x2E, 0x6B, 0x2E)
NEGRO = RGBColor(0x22, 0x22, 0x22)

doc = Document()
n = doc.styles['Normal']; n.font.name = 'Calibri'; n.font.size = Pt(11); n.font.color.rgb = NEGRO
n.paragraph_format.space_after = Pt(6); n.paragraph_format.line_spacing = 1.12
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
def par(runs, justify=True, sa=6):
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
def formula(label, texto):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2)
    r = p.add_run(label + "  "); r.bold = True; r.font.color.rgb = AZUL2
    r2 = p.add_run(texto); r2.font.name = 'Consolas'; r2.font.size = Pt(10.5)
    shade(p, 'F2F5FA'); borde_caja(p, 'D5DEEC'); return p
def calc(num, nombre, definicion, formula_txt, ejemplo_runs):
    tit(f"{num}. {nombre}", 12.5, AZUL2, sb=10, sa=2)
    par(definicion)
    formula("Fórmula:", formula_txt)
    par(ejemplo_runs, sa=4)

# ===== PORTADA =====
tit("Guía de Estudio — Examen de Trade Marketing", 21, AZUL, align=WD_ALIGN_PARAGRAPH.CENTER, sb=2, sa=2)
tit("Cálculos del lineal + teoría «NO FLORO»", 13, AZUL2, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=2)
p = tit("Basado en el ejercicio GAP (prof. Crousillat) y el examen real Caso Wong-Piura · Prof. Salazar",
        10, GRIS, bold=False, it=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=4); borde_inf(p)

intro = par([("Cómo estudiar esto: ", True, False),
    ("el examen tiene dos patas — cálculos (la mayor parte del puntaje) y teoría conceptual donde el profe "
     "pide ser concreto y «no florear». Domina primero los cálculos resolviendo a mano; la teoría se memoriza "
     "con ejemplos.", False, False)], sa=6)
shade(intro, 'FDF3E0'); borde_caja(intro, 'E8C77E')

# ===== BLOQUE A: CÁLCULOS =====
b = tit("BLOQUE A — CÁLCULOS", 15, AZUL, sb=14, sa=2); borde_inf(b)

calc("1", "Área neta de la tienda",
     [("El área útil de venta = área bruta menos los frentes peatonales o accesos que NO son parte de la tienda.", False, False)],
     "Área neta = (largo × ancho) − Σ frentes que no son parte",
     [("Ejemplo (Wong): ", True, False),
      ("50×35 = 1 500 ; menos 35×10 = 350 ; menos 10×5 = 50  →  ", False, False),
      ("1 100 m²", True, False)])

calc("2", "COS — Coeficiente de Ocupación del Suelo",
     [("Qué % del piso de la tienda está ocupado por mobiliario de exhibición. ", False, False),
      ("Ojo: solo cuenta el mobiliario destinado a exhibir productos", True, False),
      (", no las cajas ni servicios.", False, False)],
     "COS = área del mobiliario de exhibición ÷ área (neta) de la tienda",
     [("Ejemplo (Wong): góndolas 44×6×1 = 264 ; exhibidores 7×10×1 = 70 ; total 334 m². "
       "COS = 334 ÷ 1 100 = ", False, False), ("30,4 %", True, False),
      ("  → COS bajo = hay espacio para exhibir más. (GAP daba 90÷200 = 45 %.)", False, False)])

calc("3", "Lineal a ras del suelo",
     [("El largo del mueble a la vista del comprador, medido en el piso. ", False, False),
      ("No importan los niveles.", True, False)],
     "Lineal ras del suelo = Σ (N° muebles × largo)",
     [("Ejemplo (GAP): 18 exhibidores × 5 m = ", False, False), ("90 m", True, False)])

calc("4", "Lineal total (desarrollado)",
     [("Suma del frente de ", False, False), ("todos los niveles", True, False),
      (" de todos los muebles. Aquí sí entran los niveles.", False, False)],
     "Lineal total = Σ (N° muebles × largo × N° niveles)",
     [("Ejemplo (GAP): (12×5×3) + (6×5×5) = 180 + 150 = ", False, False), ("330 m", True, False)])

calc("5", "Capacidad del frente / del lineal",
     [("Cuántas unidades de un producto caben en el espacio asignado. Se piensa en 3 dimensiones: "
       "frente (ancho), alto y profundidad.", False, False)],
     "Unidades = (ancho ÷ ancho_u) × (alto ÷ alto_u) × (profundidad ÷ prof_u)",
     [("Ejemplo (Wong, Sapolio en 1 nivel): frente 80 cm ÷ 10 cm = 8 ; profundidad 100 cm ÷ 6,5 cm = 15 . "
       "8 × 15 = ", False, False), ("120 unidades por nivel", True, False),
      (".  (GAP, sudaderas: 1 × 5 × 2 = 10.)", False, False)])

calc("6", "Rentabilidad del lineal  ★ (la que más falla)",
     [("Cuánta utilidad genera cada metro lineal al mes. ", False, False),
      ("El error típico es dividir mal al final.", True, False)],
     "Rentabilidad = Utilidad total mensual ÷ metros lineales asignados\n"
     "  Utilidad unitaria = precio − costo   |   Metros lineales = N° frentes × ancho_frente (m)",
     [("Ejemplo (Wong, Sapolio): util. unit. = 9,50 − 6,65 = 2,85 ; × 365 und = 1 040,25/mes. "
       "Metros lineales = 8 frentes × 0,10 m = 0,80 m. Rentabilidad = 1 040,25 ÷ 0,80 = ", False, False),
      ("≈ S/ 1 300 / metro lineal·mes", True, False),
      (".  (GAP, sudaderas: 15 000 ÷ 3 m = S/ 5 000/m.)", False, False)])

calc("7", "Lineal según ventas (índice lv)",
     [("¿El lineal asignado a un producto corresponde a lo que vende? Se compara su % de ventas con el "
       "lineal que le tocaría.", False, False)],
     "Lineal justo = (% participación en ventas) × lineal total  → comparar con lo asignado",
     [("Ejemplo (GAP, pantalones hombre): 13 000 ÷ 100 000 = 13 % ; 13 % × 330 m = 42,9 m. "
       "Tiene 25 m  →  ", False, False), ("sub-asignado (debería subir a ~43 m)", True, False)])

calc("8", "Ventas por participación de mercado",
     [("Cuánto vende cada marca dentro de una categoría, a partir de su share.", False, False)],
     "Ventas marca = total de la categoría × % de la marca\n"
     "  Total categoría = ventas de la tienda × % de la categoría",
     [("Ejemplo (Wong): categoría gaseosas = 4 000 000 × 1,7 % = 68 000. "
       "Coca-Cola = 68 000 × 25,40 % = ", False, False), ("S/ 17 272", True, False)])

calc("9", "Cadena de márgenes — Mark Up y Mark Down",
     [("El precio sube en cada eslabón (productor → mayorista → distribuidor → detallista) aplicando un "
       "Mark Up; al final un Mark Down promocional y redondeo psicológico (.99 / .59). ", False, False),
      ("Clave: definir si el margen es sobre costo o sobre precio.", True, False)],
     "Precio eslabón = precio anterior × (1 + Mark Up)   →   Promo = precio × (1 − Mark Down)  →  redondeo .99",
     [("Ejemplo (Wong, Sedal): ex fábrica 11,20 → +12,3 % = 12,58 → +17,5 % = 14,78 → … → precio promo "
       "redondeado a terminación psicológica. ", False, False),
      ("Repasa tu nota atómica «Mark up, Mark down y margen sobre precio» para no confundir la base.", False, True)])

# ===== BLOQUE B: TEORÍA =====
b = tit("BLOQUE B — TEORÍA «NO FLORO»  (responder concreto, sin floro)", 15, AZUL, sb=16, sa=2); borde_inf(b)

tit("Misión del trade marketing y visual merchandising", 12.5, AZUL2, sb=10, sa=2)
bullet([("Trade marketing: ", True, False), ("alianza estratégica entre los canales comerciales para un "
        "beneficio mutuo y rentable para ambos (negocio y cliente).", False, False)])
bullet([("Visual merchandising: ", True, False), ("la actividad que se realiza dentro del punto de venta "
        "para incentivar la compra del consumidor.", False, False)])

tit("Los 5 tipos de merchandising", 12.5, AZUL2, sb=10, sa=2)
for k, v in [("Surtido", "la variedad de productos dentro de la tienda."),
             ("Presentación", "cómo se exhibe el producto dentro del local."),
             ("Seducción / animación", "activaciones y degustaciones en el punto de venta."),
             ("De gestión", "cómo se trata al cliente dentro de la tienda (atención al cliente)."),
             ("De relación", "la fidelización de la tienda con el cliente a largo plazo.")]:
    bullet([(k + ": ", True, False), (v, False, False)])

tit("Cross selling vs Up selling  (el profe lo pregunta con trampa)", 12.5, AZUL2, sb=10, sa=2)
bullet([("Cross selling: ", True, False), ("vender productos complementarios juntos (ej. canasta navideña "
        "de varias marcas unidas para la compra).", False, False)])
bullet([("Up selling: ", True, False), ("vender una versión superior o más cara del producto. ", False, False),
        ("OJO: dar cuotas sin intereses NO es up selling — eso es facilidad de pago.", False, True)])

tit("Puntos calientes y fríos", 12.5, AZUL2, sb=10, sa=2)
bullet([("Punto caliente natural: ", True, False), ("zona de alta frecuencia por sí sola (ej. pasillo de "
        "abarrotes en un súper).", False, False)])
bullet([("Punto caliente artificial: ", True, False), ("se crea con un estímulo (ej. degustación de hot dogs "
        "que atrae al consumidor a esa zona).", False, False)])
bullet([("Punto frío: ", True, False), ("zona de baja frecuencia; productos no cotidianos (ej. pasillo de "
        "licores: el cliente va solo cuando lo necesita).", False, False)])

tit("Formas de recorrido del cliente", 12.5, AZUL2, sb=10, sa=2)
bullet([("Destino: ", True, False), ("el consumidor sabe qué viene a comprar y no recorre de más.", False, False)])
bullet([("Impulso: ", True, False), ("se deja llevar por los estímulos del punto de venta y así se genera la compra.", False, False)])

tit("Técnicas al interior del PDV — 3 rubros", 12.5, AZUL2, sb=10, sa=2)
par([("Condiciones ambientales · Diseño funcional (circulación de clientes) · Diseño estético.", False, False)])

# ===== BLOQUE C: TRAMPAS =====
b = tit("BLOQUE C — Trampas detectadas en el examen real (no las memorices mal)", 14, ROJO, sb=16, sa=2)
borde_inf(b, c='B02A2A', sz='8')
for t in [
    [("Up selling ≠ cuotas sin interés. ", True, False), ("Cuotas/financiamiento es facilidad de pago, no up selling.", False, False)],
    [("Rentabilidad del lineal: ", True, False), ("dividir la utilidad mensual entre los METROS lineales (ej. 0,80 m), "
     "no entre el número de unidades. Sapolio da ≈ S/ 1 300/m, no S/ 104.", False, False)],
    [("Rutas sin carreteras: ", True, False), ("cada tramo debe ser una vía distinta y coherente (aéreo / fluvial / "
     "marítimo), no repetir el mismo origen-destino.", False, False)],
]:
    p = bullet(t);

# ===== BLOQUE D: PRÁCTICA =====
b = tit("BLOQUE D — Ejercicios de práctica (resuélvelos antes de ver la respuesta)", 15, AZUL, sb=16, sa=2)
borde_inf(b)

def ejercicio(num, enunciado, respuesta_lineas):
    tit(f"Práctica {num}", 12, AMBAR, sb=10, sa=2)
    par([(enunciado, False, False)])
    p = doc.add_paragraph(); r = p.add_run("Respuesta:"); r.bold = True; r.font.color.rgb = VERDE
    p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2)
    for linea in respuesta_lineas:
        bullet([(linea, False, False)])

ejercicio(1,
    "Una tienda mide 30 m × 20 m. Tiene dos accesos peatonales que no son parte: 20 m × 4 m y 5 m × 3 m. "
    "El mobiliario de exhibición son 30 góndolas de 4 m × 1 m (4 niveles) y 5 exhibidores de 8 m × 1 m (1 nivel). "
    "Calcula: área neta, COS, lineal a ras del suelo y lineal total.",
    ["Área neta = 30×20=600 − (20×4=80) − (5×3=15) = 505 m².",
     "Área mobiliario = (30×4×1) + (5×8×1) = 120 + 40 = 160 m². COS = 160 ÷ 505 = 31,7 %.",
     "Lineal a ras del suelo = (30×4) + (5×8) = 120 + 40 = 160 m.",
     "Lineal total = (30×4×4) + (5×8×1) = 480 + 40 = 520 m."])

ejercicio(2,
    "El producto X se vende a S/ 12 con un margen de 25 %. Cada unidad mide 8 cm de largo (cara al pasillo). "
    "Tiene un lineal asignado de 64 cm y vende 500 unidades al mes. ¿Cuál es la rentabilidad por metro lineal?",
    ["Utilidad unitaria = 12 × 25 % = S/ 3.  Utilidad total = 3 × 500 = S/ 1 500/mes.",
     "N° frentes = 64 ÷ 8 = 8.  Metros lineales = 64 cm = 0,64 m.",
     "Rentabilidad = 1 500 ÷ 0,64 = S/ 2 343,75 por metro lineal·mes."])

ejercicio(3,
    "La tienda vende S/ 200 000 al mes. La categoría snacks vende S/ 24 000 al mes y tiene 30 m de lineal asignado. "
    "El lineal total de la tienda es 400 m. ¿Está bien asignado el lineal de snacks?",
    ["Participación en ventas = 24 000 ÷ 200 000 = 12 %.",
     "Lineal justo = 12 % × 400 m = 48 m.",
     "Tiene 30 m → está sub-asignado; debería subir a ~48 m para acompañar sus ventas."])

# pie
pie = doc.add_paragraph(); pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
pie.paragraph_format.space_before = Pt(14)
r = pie.add_run("Material de estudio · Generado el 13-jun-2026 a partir del ejercicio GAP y el examen real Caso Wong")
r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GRIS

out = "/mnt/c/Users/Usuario/Downloads/Guia-Estudio-Examen-Trade.docx"
doc.save(out)
print("Guardado en:", out)
