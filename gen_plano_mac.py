# -*- coding: utf-8 -*-
"""Plano aproximado de la MAC tienda propia (Jockey Plaza) con medidas. Editable."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrow

# ---- MEDIDAS (editar acá cuando Christian corrija) ----
ANCHO = 4.5     # boca / ancho (m)
FONDO = 8.0     # profundidad (m)
DEP   = 0.40    # profundidad de los muebles de pared (m)

labios_len = 3.0   # derecha, adelante
rostro_len = 3.5   # izquierda, adelante
ojos_len   = 2.0   # izquierda, fondo (reducido: la caja ocupa parte del tramo)
stage_len  = 3.0   # derecha, fondo (servicio)
stage_dep  = 0.60

fig, ax = plt.subplots(figsize=(8.5, 9.5))
BBOX = dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#999", alpha=0.95)

# contorno tienda
ax.add_patch(Rectangle((0, 0), ANCHO, FONDO, fill=False, lw=2.5, edgecolor="#1F3864"))

VERDE = "#A9D08E"
def strip(x, y, w, h, color):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor="#333", lw=1.2, alpha=0.9))
def label(x, y, txt, ha, color="#1B5E20"):
    ax.text(x, y, txt, ha=ha, va="center", fontsize=10, weight="bold", color=color, bbox=BBOX)

# --- DERECHA del plano (mano derecha al entrar): ROSTRO + OJOS + CAJA ---
strip(0, 0.6, DEP, rostro_len, VERDE)
label(0.7, 2.0, "ROSTRO\n3.5 × 0.4 = 1.4 m²", "left")
strip(0, 0.6+rostro_len+0.5, DEP, ojos_len, VERDE)
label(0.7, 5.0, "OJOS\n2.0 × 0.4 = 0.8 m²", "left")
caja_y0 = 0.6+rostro_len+0.5+ojos_len+0.35
ax.add_patch(Rectangle((0, caja_y0), 0.75, 0.7, facecolor="#BDD7EE", edgecolor="#333", lw=1.2))
ax.text(0.375, caja_y0+0.35, "CAJA", ha="center", va="center", fontsize=8.5, weight="bold", color="#1F3864")

# --- IZQUIERDA del plano (mano izquierda al entrar): LABIOS + STAGE ---
strip(ANCHO-DEP, 0.6, DEP, labios_len, VERDE)
label(ANCHO-0.7, 2.9, "LABIOS\n3.0 × 0.4 = 1.2 m²", "right")
strip(ANCHO-stage_dep, FONDO-0.5-stage_len, stage_dep, stage_len, "#D9D9D9")
label(ANCHO-0.85, 6.9, "STAGE / Backstage\n(servicio)", "right", color="#555")

# Pared del fondo (texto AFUERA, arriba)
ax.add_patch(Rectangle((0, FONDO-0.18), ANCHO, 0.18, facecolor="#2E2E2E", edgecolor="none"))
ax.text(ANCHO/2, FONDO+0.35, 'PARED DEL FONDO\ncartel "ALL AGES, ALL RACES, ALL GENDERS" + pantalla Lipglass',
        ha="center", va="bottom", fontsize=9, color="#2E2E2E", weight="bold")

# Elemento decorativo (sin productos, no cuenta) — más adelante, sin chocar
ax.scatter([ANCHO/2], [1.4], s=220, facecolor="none", edgecolor="#B0712A", lw=1.8, linestyle="--")
ax.text(ANCHO/2, 0.85, "elemento decorativo\n(sin productos)", ha="center", va="top",
        fontsize=7.5, color="#B0712A", bbox=BBOX)

# Entrada
ax.add_patch(FancyArrow(ANCHO/2, -0.95, 0, 0.7, width=0.05, head_width=0.35, head_length=0.25,
                        color="#1F3864", length_includes_head=True))
ax.text(ANCHO/2, -1.2, f"ENTRADA (boca = {ANCHO} m) — pasillo del mall", ha="center", va="top",
        fontsize=10, weight="bold", color="#1F3864")

# Cotas
ax.annotate("", xy=(0, -0.4), xytext=(ANCHO, -0.4), arrowprops=dict(arrowstyle="<->", color="#888"))
ax.text(ANCHO/2, -0.55, f"{ANCHO} m", ha="center", va="top", fontsize=10, color="#555")
ax.annotate("", xy=(-0.4, 0), xytext=(-0.4, FONDO), arrowprops=dict(arrowstyle="<->", color="#888"))
ax.text(-0.6, FONDO/2, f"{FONDO:.0f} m", ha="right", va="center", fontsize=10, color="#555", rotation=90)

ax.set_xlim(-1.6, ANCHO+1.6); ax.set_ylim(-1.9, FONDO+1.4)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title(f"Plano aproximado — MAC tienda propia (Jockey Plaza)\nMedidas estimadas, a confirmar · sala de ventas = {ANCHO*FONDO:.0f} m²",
             fontsize=11, weight="bold", color="#1F3864", pad=12)
ax.grid(True, which="both", color="#EEE", lw=0.5)

out = "/mnt/c/Users/Usuario/Downloads/plano-mac-tienda-propia.png"
plt.savefig(out, dpi=140, bbox_inches="tight")
print("Guardado en:", out)
