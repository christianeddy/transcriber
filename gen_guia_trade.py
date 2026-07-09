# -*- coding: utf-8 -*-
"""Genera el Word de la Guía del Trabajo de Trade — 2da parte, con estilos cuidados."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL   = RGBColor(0x1F, 0x38, 0x64)   # azul oscuro títulos
AZUL2  = RGBColor(0x2E, 0x5B, 0x9E)   # azul medio
GRIS   = RGBColor(0x59, 0x59, 0x59)
AMBAR  = RGBColor(0x9C, 0x63, 0x00)
NEGRO  = RGBColor(0x22, 0x22, 0x22)

doc = Document()

# ---- estilo base ----
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(11)
normal.font.color.rgb = NEGRO
pf = normal.paragraph_format
pf.space_after = Pt(6)
pf.line_spacing = 1.15

# márgenes
for s in doc.sections:
    s.top_margin = Inches(0.9); s.bottom_margin = Inches(0.9)
    s.left_margin = Inches(1.0); s.right_margin = Inches(1.0)

def shade(p, color_hex):
    """Sombra de fondo a un párrafo."""
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    pPr.append(shd)

def borde_inferior(p, color_hex='1F3864', size='12'):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), size)
    bottom.set(qn('w:space'), '4'); bottom.set(qn('w:color'), color_hex)
    pbdr.append(bottom); pPr.append(pbdr)

def borde_caja(p, color_hex):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    for lado in ('top', 'left', 'bottom', 'right'):
        el = OxmlElement('w:' + lado)
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '6')
        el.set(qn('w:space'), '6'); el.set(qn('w:color'), color_hex)
        pbdr.append(el)
    pPr.append(pbdr)

def titulo(texto, size, color, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
           space_before=12, space_after=6, italic=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(texto)
    r.bold = bold; r.italic = italic
    r.font.size = Pt(size); r.font.color.rgb = color
    return p

def parrafo(runs, justify=True, space_after=6, estilo=None):
    """runs: lista de (texto, bold, italic) o string simple."""
    p = doc.add_paragraph(style=estilo)
    if justify and estilo is None:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    if isinstance(runs, str):
        runs = [(runs, False, False)]
    for t, b, i in runs:
        r = p.add_run(t); r.bold = b; r.italic = i
    return p

def bullet(runs, nivel=0):
    p = doc.add_paragraph(style='List Bullet' if nivel == 0 else 'List Bullet 2')
    p.paragraph_format.space_after = Pt(3)
    if isinstance(runs, str):
        runs = [(runs, False, False)]
    for t, b, i in runs:
        r = p.add_run(t); r.bold = b; r.italic = i
    return p

def seccion(num, nombre, descripcion_runs):
    """Subsección numerada dentro de un entregable."""
    p = titulo(f"{num}. {nombre}", 13, AZUL2, bold=True, space_before=10, space_after=3)
    parrafo(descripcion_runs)

# ====================== PORTADA / ENCABEZADO ======================
titulo("Guía del Trabajo de Trade Marketing", 22, AZUL,
       align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
titulo("Segunda parte — qué busca el profesor", 15, AZUL2,
       align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
sub = titulo("Destilado de la clase del 27 de mayo de 2026 · Prof. Salazar",
             10.5, GRIS, bold=False, italic=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4)
borde_inferior(sub)

# ====================== FILOSOFÍA (caja) ======================
titulo("Cómo se evalúa este trabajo (léelo antes de empezar)", 12, AMBAR,
       space_before=10, space_after=4)

cajas = [
    [("El trabajo se trata de PROPUESTAS. ", True, False),
     ("No es describir: es proponer mejoras y oportunidades. Textual del profe: ", False, False),
     ("«mientras más propuestas hagan, más entren al mercado y más imágenes tengan, van a encontrar un montón de oportunidades».", False, True)],
    [("No florear. ", True, False),
     ("El profe ya conoce las empresas. Hay que ser objetivos, concretos y específicos, con los highlights correctos.", False, False)],
    [("El concepto clave del curso es el merchandising ", True, False),
     ("y cómo aterriza sobre los canales: e-commerce, tradicional y moderno.", False, False)],
]
for c in cajas:
    p = parrafo(c, space_after=4)
    shade(p, 'FDF3E0')
    borde_caja(p, 'E8C77E')

# ====================== ENTREGABLE 1 ======================
e1 = titulo("PRIMER ENTREGABLE", 15, AZUL, space_before=16, space_after=2)
borde_inferior(e1)
parrafo([("Marco general de la empresa y su estrategia de canales. Estas secciones describen y proponen "
          "antes de bajar a la tienda concreta.", False, True)], space_after=8)

seccion(1, "Ciclo comercial",
    [("Las áreas de la empresa que se correlacionan y trabajan entre ellas todos los días para llevar el "
      "producto al consumidor final. ", False, False),
     ("Dibujarlo", True, False),
     (" (esquema) y describirlo en el escrito.", False, False)])

seccion(2, "Cadena de valor (primera)",
    [("Adaptada a la ", False, False),
     ("cadena de valor de Perú", True, False),
     (", no a la transnacional (aunque la empresa lo sea). Mostrar cuál es la cadena. Sin floro.", False, False)])

seccion(3, "Road to market",
    [("Abrirlo, dibujarlo y exponerlo. Si hay un canal donde la marca no está presente, ", False, False),
     ("proponerlo.", True, False)])

seccion(4, "Estrategia de distribución de la tienda",
    [("No la repite en clase, pero la da por sentada. Recordarla e incluirla.", False, False)])

seccion(5, "Merchandising aterrizado en canales",
    [("Cómo aterriza el surtido en el canal web, el tradicional y el moderno. Definir qué se va a ", False, False),
     ("animar", True, False), (", qué se va a ", False, False), ("gestionar", True, False),
     (" y cómo se va a ", False, False), ("relacionar", True, False), (".", False, False)])

# ====================== ENTREGABLE 2 ======================
e2 = titulo("SEGUNDO ENTREGABLE — La auditoría en adelante", 15, AZUL,
            space_before=18, space_after=2)
borde_inferior(e2)
nota2 = parrafo([("Importante: ", True, False),
     ("desde la auditoría de tienda en adelante, todo esto corresponde al ", False, False),
     ("segundo entregable", True, False),
     (". Aquí se baja a una tienda concreta y se proponen acciones con números.", False, False)],
     space_after=8)
shade(nota2, 'EAF1FB')
borde_caja(nota2, 'B7CDEC')

seccion(1, "Auditoría de tienda (es un muestreo, no un cálculo exhaustivo)",
    [("Tomar UNA tienda de ejemplo (p. ej. Plaza del Jockey) e ", False, False),
     ("«imaginar que estás dentro»", False, True),
     (" haciendo el check-in / check-out / checklist. Los cálculos son ejemplos demostrativos:", False, False)])
bullet([("Ticket promedio: ", True, False),
        ("ejemplo en un periodo — venta promedio, ticket promedio y qué proponer para mejorarlo. "
         "Con precios y costos reales si se tienen.", False, False)], nivel=1)
bullet([("Drop size / selling: ", True, False),
        ("el promedio de venta (selling) que se le haría a esa tienda.", False, False)], nivel=1)
bullet([("Same store sales: ", True, False),
        ("comparar periodos (p. ej. 2024 vs 2025, 2025 vs 2026), ver la variación, ¿creció o no?, "
         "¿qué haríamos?", False, False)], nivel=1)

# Competencia — callout destacado
p = titulo("2. Competencia  (clave — el profe dijo que faltó en varios grupos)", 13, AMBAR,
           space_before=10, space_after=3)
caja_comp = [
    [("¿Qué está haciendo la competencia? ¿Góndolas, islas, moderno, tradicional? ¿Cómo lo presenta?", False, False)],
    [("Si no hay competidor directo: ", True, False),
     ("analizar los sustitutos directos y la propia marca a la que se le va a quitar mercado.", False, False)],
    [("Mirar qué hace la competencia ", False, False), ("antes", False, True),
     (" de intentar asimilarlo.", False, False)],
    [("Mentalidad «¿qué pasa si…?» (testing): ", True, False),
     ("¿y si lo pruebo en otro canal o ubicación? (cruces de avenidas clave, bodegas, tradicional). "
      "Probar hipótesis, no asumir.", False, False)],
]
for c in caja_comp:
    bullet(c)

seccion(3, "Check físico de la tienda",
    [("Dónde está y cómo están los muebles, el producto, el interior, cómo está exhibido y la fuerza de "
      "ventas. Incluir ", False, False),
     ("publicidad", True, False),
     (": qué se está colocando y si se está manejando bien o no.", False, False)])

seccion(4, "Técnicas hacia el interior",
    [("La parte más de cálculo: mi espacio, cómo está distribuido, la rentabilidad, cuánto vendo y cuánto no.", False, False)])

seccion(5, "Técnicas hacia el exterior",
    [("Fachadas (tradicional y mercado). En el moderno/retail es difícil modificar fachadas, ", False, False),
     ("salvo campañas especiales", True, False),
     (". El retail sí se interesa en marcas ", False, False),
     ("aspiracionales", True, False),
     (" (p. ej. Falabella/Ripley con Dior o Dolce & Gabbana — en la práctica, perfumes). "
      "Proponer vitrinas y escaparates en campañas (Jockey, San Isidro, Salaverry).", False, False)])

seccion(6, "Categorías",
    [("Entrar al detalle de cada categoría: qué tipo de categoría es y cómo se gestiona.", False, False)])

seccion(7, "Tecnologías",
    [("Qué tecnologías aplica la empresa y cómo impactan en el trade.", False, False)])

seccion(8, "Cadena de valor (segunda)",
    [("Cómo el ", False, False), ("área comercial impacta en el resto de áreas", True, False),
     (" de la compañía a partir de la propuesta (producto modificado, venta, importación, compra, etc.). "
      "La primera cadena muestra ", False, False),
     ("cuál es", False, True), ("; la segunda muestra ", False, False),
     ("de qué manera impactamos", False, True), (" en las demás áreas.", False, False)])

# ====================== CIERRE ======================
cierre = titulo("La vara del profe", 13, AZUL, space_before=16, space_after=3)
borde_inferior(cierre, color_hex='2E5B9E', size='8')
pc = parrafo([("Son propuestas. Cuantas más propuestas plantees, más entres al mercado y más imágenes "
               "tengas, más oportunidades de mejora vas a encontrar. Ese es el corazón del trabajo.", False, True)])
shade(pc, 'EAF1FB')
borde_caja(pc, 'B7CDEC')

# pie
pie = doc.add_paragraph()
pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
pie.paragraph_format.space_before = Pt(14)
r = pie.add_run("Documento de trabajo para el grupo · Generado el 13-jun-2026 a partir de la clase del 27-may")
r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GRIS

out = "/mnt/c/Users/Usuario/Downloads/Guia-Trabajo-Trade-2da-parte.docx"
doc.save(out)
print("Guardado en:", out)
