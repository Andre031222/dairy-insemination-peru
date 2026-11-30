"""Figura del visor de Google Earth Engine (dos paneles, 174 mm).

Lee: results/figures/visor_captura_inicio.png (src/capturar_visor.mjs ... sin-scroll) y
     results/figures/visor_captura_detalle.png (panel desplazado hasta Puno seleccionado).
Escribe: results/figures/fig_visor.{pdf,eps,png,tiff}.

(a) Vista completa al abrir: encabezado con los autores, filtros, resumen, leyenda y mapa.
(b) Ficha del territorio seleccionado (Puno): indicadores con su margen y serie
    2021-2025 con IC 95 %.
"""
import matplotlib.pyplot as plt
from PIL import Image

import comun as C

a = Image.open(C.FIGURAS / "visor_captura_inicio.png").convert("RGB")   # vista completa al abrir
det = Image.open(C.FIGURAS / "visor_captura_detalle.png").convert("RGB")
s = det.size[0] / 1400               # capturas a 1600 px CSS, escaladas a 4000 px
b = det.crop((0, int(370 * s), int(315 * s), int(790 * s)))   # ficha de Puno y su serie

ra = a.size[0] / a.size[1]
rb = b.size[0] / b.size[1]
GAP, TOP = 3.0, 5.0                          # mm entre paneles y para las letras
alto_img = (174 - GAP) / (ra + rb)           # alto común de las dos imágenes (mm)
fig = plt.figure(figsize=(C.ANCHO, (alto_img + TOP) * C.MM))
hf = alto_img / (alto_img + TOP)
wa = ra * alto_img / 174
axa = fig.add_axes([0.0, 0.0, wa, hf])
axa.imshow(a, interpolation="lanczos"); axa.axis("off")
axb = fig.add_axes([wa + GAP / 174, 0.0, 1 - wa - GAP / 174, hf])
axb.imshow(b, interpolation="lanczos"); axb.axis("off")
anchoa = wa + GAP / 174
C.etiqueta(fig, axa, "a", x=0.0, y=hf + 0.01)
C.etiqueta(fig, axb, "b", x=anchoa, y=hf + 0.01)

if __name__ == "__main__":
    C.guardar(fig, "fig_visor")
