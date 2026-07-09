# -*- coding: utf-8 -*-
"""Documento de ayuda para Janaly — Técnicas al interior del PDV (MAC tienda propia)."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL=RGBColor(0x1F,0x38,0x64); AZUL2=RGBColor(0x2E,0x5B,0x9E); GRIS=RGBColor(0x59,0x59,0x59)
AMBAR=RGBColor(0x9C,0x63,0x00); VERDE=RGBColor(0x2E,0x6B,0x2E); ROJO=RGBColor(0xB0,0x2A,0x2A)
NEGRO=RGBColor(0x22,0x22,0x22)

doc=Document()
n=doc.styles['Normal']; n.font.name='Calibri'; n.font.size=Pt(11); n.font.color.rgb=NEGRO
n.paragraph_format.space_after=Pt(5); n.paragraph_format.line_spacing=1.12
for s in doc.sections:
    s.top_margin=Inches(0.8); s.bottom_margin=Inches(0.8); s.left_margin=Inches(0.9); s.right_margin=Inches(0.9)

def shade(p,c):
    pPr=p._p.get_or_add_pPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),c); pPr.append(sh)
def caja(p,c):
    pPr=p._p.get_or_add_pPr(); b=OxmlElement('w:pBdr')
    for l in ('top','left','bottom','right'):
        e=OxmlElement('w:'+l); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'6'); e.set(qn('w:space'),'6'); e.set(qn('w:color'),c); b.append(e)
    pPr.append(b)
def binf(p,c='1F3864',sz='12'):
    pPr=p._p.get_or_add_pPr(); b=OxmlElement('w:pBdr'); bo=OxmlElement('w:bottom')
    bo.set(qn('w:val'),'single'); bo.set(qn('w:sz'),sz); bo.set(qn('w:space'),'4'); bo.set(qn('w:color'),c); b.append(bo); pPr.append(b)
def tit(t,size,color,bold=True,align=WD_ALIGN_PARAGRAPH.LEFT,sb=12,sa=4,it=False):
    p=doc.add_paragraph(); p.alignment=align; p.paragraph_format.space_before=Pt(sb); p.paragraph_format.space_after=Pt(sa)
    r=p.add_run(t); r.bold=bold; r.italic=it; r.font.size=Pt(size); r.font.color.rgb=color; return p
def par(runs,justify=True,sa=5):
    p=doc.add_paragraph()
    if justify: p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after=Pt(sa)
    if isinstance(runs,str): runs=[(runs,False,False)]
    for t,b,i in runs:
        r=p.add_run(t); r.bold=b; r.italic=i
    return p
def bul(runs,nivel=0):
    p=doc.add_paragraph(style='List Bullet' if nivel==0 else 'List Bullet 2'); p.paragraph_format.space_after=Pt(2)
    if isinstance(runs,str): runs=[(runs,False,False)]
    for t,b,i in runs:
        r=p.add_run(t); r.bold=b; r.italic=i
    return p
def prop(txt):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); p.paragraph_format.space_before=Pt(2)
    r=p.add_run("PROPUESTA: "); r.bold=True; r.font.color.rgb=VERDE; p.add_run(txt); shade(p,'ECF5EC'); caja(p,'BBD9BB')
def formula(txt):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); p.paragraph_format.space_before=Pt(3)
    r=p.add_run(txt); r.font.name='Consolas'; r.font.size=Pt(10.5); shade(p,'F2F5FA'); caja(p,'D5DEEC')

# ===== PORTADA =====
tit("Técnicas al interior del punto de venta", 19, AZUL, align=WD_ALIGN_PARAGRAPH.CENTER, sb=2, sa=2)
tit("MAC Cosmetics — tienda propia, Jockey Plaza", 13, AZUL2, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=2)
p=tit("Documento de ayuda para Janaly · Parte 2 del trabajo de Trade Marketing", 10, GRIS, bold=False, it=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=4); binf(p)

# ===== 0 =====
tit("0. Cómo usar este documento", 13, AZUL, sb=10)
bul([("Es el insumo para construir SOLO la parte de ", False, False),("Técnicas al interior", True, False),(" — el espacio, su distribución, la rentabilidad y la circulación.", False, False)])
b=bul([("No repetir lo de la 1ra entrega: ", True, False),("ciclo comercial, cadena de valor, road to market, distribución y los 5 tipos de merchandising YA fueron. Acá NO se vuelven a explicar.", False, False)])
b.runs[1].font.color.rgb=ROJO
bul([("Cada dato va marcado: ", False, False),("[obs]", True, False),(" lo que se ve en foto/visita · ", False, False),("[inf]", True, False),(" inferencia razonada · ", False, False),("[sup]", True, False),(" dato supuesto (el profe los acepta para avanzar; se validan con Liz).", False, False)])
bul([("Las propuestas de mejora se agregan después", True, False),(" — esta versión es solo el levantamiento y los cálculos.", False, False)])

# ===== 1 =====
tit("1. Lo que pide el profe en «Técnicas al interior» (Semana 9)", 13, AZUL, sb=12);
par([("En una frase de tu guía: ", False, False),("«mi espacio, cómo está distribuido, la rentabilidad, cuánto vendo y cuánto no».", False, True)])
bul([("Diseño funcional — circulación del cliente: ", True, False),("puntos calientes (naturales / artificiales), puntos fríos, velocidad de circulación.", False, False)])
bul([("Gestión de la exhibición lineal: ", True, False),("frente y capacidad, lineal a ras / desarrollado, COS, rentabilidad del lineal e índice Iv.", False, False)])

# ===== 2 =====
tit("2. Ficha y plano de la tienda", 13, AZUL, sb=12)
bul([("Establecimiento: ", True, False),("MAC tienda propia (monomarca), 2.º piso, Jockey Plaza. [obs]", False, False)])
bul([("Dimensiones [sup/estimado]: ", True, False),("boca 4.5 m × fondo 8 m → sala de ventas ≈ 36 m².", False, False)])
bul([("Zonas: ", True, False),("a mano derecha rostro/base (frente) y ojos + caja (fondo); a mano izquierda labios (frente) y MAC Backstage (fondo); pared del fondo con el manifiesto «All Ages» + pantalla Lipglass.", False, False)])
try:
    doc.add_picture("/mnt/c/Users/Usuario/Downloads/plano-mac-tienda-propia.png", width=Inches(4.3))
    doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
except Exception as e:
    par("[plano: plano-mac-tienda-propia.png]")

# ===== 3 =====
tit("3. El espacio y su distribución — cálculo del COS", 13, AZUL, sb=12)
formula("COS = superficie de mobiliario de exhibición ÷ superficie de sala de ventas")
par([("Paso 1 — área de cada mueble de producto (largo × profundidad 0.4 m) [estimado]:", False, False)])
bul([("Rostro: 3.5 × 0.4 = 1.4 m²", False, False)])
bul([("Labios: 3.0 × 0.4 = 1.2 m²", False, False)])
bul([("Ojos: 2.0 × 0.4 = 0.8 m²", False, False)])
bul([("Mobiliario de exhibición = 1.4 + 1.2 + 0.8 = ", False, False),("3.4 m²", True, False)])
par([("Paso 2 — sala de ventas = 4.5 × 8 = ", False, False),("36 m².", True, False)])
formula("COS = 3.4 ÷ 36 = 0.094  →  9.4 %")
bul([("El Stage/Backstage es servicio y la caja no exhibe producto → ", False, False),("no entran", True, False),(" al COS de exhibición.", False, False)])
bul([("Lectura [inf]: ", True, False),("un COS bajo (9.4 %) indica que la tienda prioriza circulación amplia y experiencia por encima de saturar de producto — coherente con un formato monomarca premium.", False, False)])
bul([("Lineal a ras del suelo por zona [estimado]: ", True, False),("rostro 3.5 m · labios 3.0 m · ojos 2.0 m (total producto = 8.5 m). El lineal desarrollado = × N.º de niveles (≈4): p. ej. labios 3.0 × 4 = 12 m.", False, False)])

# ===== 4 RENTABILIDAD + LV =====
p=tit("4. Rentabilidad del lineal e índice lv  ★", 14, AMBAR, sb=14); binf(p,'9C6300','8')
par([("Responde «cuánto vendo y cuánto no». Fórmulas del profe (Semana 9):", False, False)])
formula("Margen Bruto    = Precio de venta − Precio de compra\nBeneficio Bruto = Margen Bruto × Cantidad vendida\nRentabilidad    = Beneficio Bruto ÷ Lineal del producto   (S/ por metro · mes)")

tit("4.1  Rentabilidad del lineal — ejemplo categoría labiales", 11.5, AZUL2, sb=8, sa=3)
bul([("[sup] Precio de venta del labial: S/ 108  ", False, False),("(real MAC Perú, vía Liz; mismo valor de mi Capítulo 10).", False, True)])
bul([("[sup] Margen bruto: 55 % → S/ 59.4 por labial.  ", False, False),("(margen a confirmar con Liz — dato más sensible.)", False, True)])
bul([("[sup] Unidades/mes: 900 (≈ 30 labiales/día, alineado con mi Capítulo 10).", False, False)])
bul([("Beneficio bruto = 59.4 × 900 = S/ 53 460 / mes.", False, False)])
bul([("Lineal de labios = 3.0 m → Rentabilidad = 53 460 ÷ 3.0 = ", False, False),("≈ S/ 17 820 por metro lineal · mes.", True, False)])

tit("4.2  Índice lv (lineal / ventas) — alineado con mi Capítulo 10", 11.5, AZUL2, sb=8, sa=3)
formula("lv = % participación en ventas ÷ % participación en lineal     (lv = 1 → equilibrio)")
bul([("[sup] Ventas de labios = 900 × 108 = S/ 97 200 / mes.", False, False)])
bul([("Ventas de la tienda = S/ 648 000 / mes  ", False, False),("(de mi Capítulo 10: 60 transacciones × S/ 360 × 30 días).", False, True)])
bul([("% participación de labios en ventas = 97 200 ÷ 648 000 = ", False, False),("15 %.", True, False)])
bul([("Lineal total de producto = 3.5 + 3.0 + 2.0 = 8.5 m → % lineal de labios = 3.0 ÷ 8.5 = ", False, False),("35.3 %.", True, False)])
bul([("lv = 15 % ÷ 35.3 % = ", False, False),("0.43.", True, False)])
bul([("Interpretación [sup]: ", True, False),("lv < 1 significa que, con estos supuestos, labios ocupa más lineal del que sus ventas justifican; lv > 1 sería lo inverso (merecería más espacio). El profe lo resume: «la función Ventas es elástica respecto al lineal». El resultado depende de validar las ventas por categoría con Liz.", False, False)])

# ===== 5 =====
tit("5. Circulación interior y diseño funcional", 13, AZUL, sb=12)
bul([("[obs] Entrada abierta al pasillo, sin puertas; pantallas y producto visibles desde fuera = primer gancho.", False, False)])
bul([("[inf] Recorrido: estímulo visual en la entrada → categoría (rostro a la derecha, labios a la izquierda) → fondo (ojos, caja) → prueba/asesoría en Backstage; la campaña Lipglass cierra el recorrido.", False, False)])
bul([("[inf] Puntos calientes naturales: la entrada y las paredes frontales (rostro, labios), de primer impacto.", False, False)])
bul([("[inf] Puntos calientes artificiales: pantalla Lipglass, mostrador New + Now y el Backstage (atraen con estímulo).", False, False)])
bul([("[inf] Puntos fríos: el fondo lateral interno y las zonas profundas sin asesoría que conduzca al shopper.", False, False)])

# ===== 6 =====
tit("6. Check físico — mobiliario y exhibición", 13, AZUL, sb=12)
bul([("[obs] Muebles de pared con ~4 niveles más base/cajón inferior. Material negro brillante, espejos, iluminación blanca, pantallas y superficies cromadas.", False, False)])
bul([("[obs] Testers visibles en lineales y estaciones de prueba.", False, False)])
bul([("[obs] El color funciona como código por categoría (rosado/rojo en labios; negros y tonos fríos en ojos).", False, False)])
bul([("[inf] El propio lineal opera como «vendedor silencioso»: agrupa por beneficio de uso y explica por qué comprar.", False, False)])
bul([("[inf] Riesgo: la alta densidad de producto puede sobrecargar al shopper poco experto.", False, False)])

# ===== 7 =====
tit("7. Condiciones ambientales y diseño estético", 13, AZUL, sb=12)
bul([("[obs] Iluminación blanca enfocada en producto/rostro; aros de luz en el Backstage; pantallas que dan movimiento.", False, False)])
bul([("[inf] Negro + cromados + pantallas = estética «makeup studio / backstage» profesional, más que boutique de lujo silenciosa.", False, False)])

# ===== 8 =====
tit("8. Fuerza de ventas y servicio (MAC Backstage)", 13, AZUL, sb=12)
bul([("[obs] 3 estaciones con sillas, espejos de aro de luz y mesas de aplicación.", False, False)])
bul([("[inf] El personal son makeup artists; la asesoría es clave en rostro/base, y la prueba en vivo abre venta cruzada (un labial arrastra al delineador; una base, a la prebase).", False, False)])

# ===== 9 =====
tit("9. Publicidad y material POP en el interior", 13, AZUL, sb=12)
bul([("[obs] Campaña Lipglass (claims «cero pegajoso», «brilla como el cristal»), pantallas verticales y superiores, manifiesto «All Ages. All Races. All Genders.» en la pared del fondo, zona New + Now y MAC Charm Bar.", False, False)])
bul([("[inf] La campaña Lipglass funciona como táctica de conversión; el manifiesto, como branding permanente.", False, False)])

# ===== 10 =====
p=tit("10. Qué falta levantar", 13, AZUL, sb=14); binf(p)
par([("Huecos a cerrar antes de dar por cerrada esta parte:", False, False)])
for t in [
    "Validar con Liz los datos supuestos: precio, margen y unidades por categoría (clave para la rentabilidad y el Iv).",
    "Confirmar las medidas reales de la tienda y de cada mueble (hoy son estimadas).",
    "Confirmar el N.º de niveles de cada lineal (para el lineal desarrollado).",
    "Competencia (Dior / Chanel): falta el mismo recorrido interior para comparar — requiere visita o fotos.",
]:
    bul([(t, False, False)])

pie=doc.add_paragraph(); pie.alignment=WD_ALIGN_PARAGRAPH.CENTER; pie.paragraph_format.space_before=Pt(14)
r=pie.add_run("Insumo de trabajo · 17-jun-2026 · Solo Parte 2 (Técnicas al interior). No incluye contenido de la 1ra entrega.")
r.italic=True; r.font.size=Pt(8.5); r.font.color.rgb=GRIS

out="/mnt/c/Users/Usuario/Downloads/Ayuda-Tecnicas-Interior-MAC-Janaly.docx"
doc.save(out); print("Guardado en:", out)
