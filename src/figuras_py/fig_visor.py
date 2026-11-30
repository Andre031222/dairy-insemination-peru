"""Figura del visor de Google Earth Engine (dos paneles, 174 mm).

Lee: results/figures/fig12_visor_top_raw.png (captura sin desplazar, src/capturar_visor.mjs
     ... sin-scroll) y results/figures/fig12_visor.png (captura con el panel desplazado
     hasta el territorio seleccionado, Puno).
Escribe: results/figures/fig_visor.{pdf,eps,png,tiff}.

(a) Filtros, leyenda y mapa por departamento; se recorta la franja superior de la app,
    que trae datos del curso (código de estudiante, docente y logo) ajenos al artículo.
(b) Ficha del territorio seleccionado (Puno): indicadores con su margen y serie
    2021-2025 con IC 95 %.
"""
import matplotlib.pyplot as plt
from PIL import Image

import comun as C

top = Image.open(C.FIGURAS / "fig12_visor_top_raw.png").convert("RGB")
W, H = top.size                      # 4000 x 2500 (escala 2,5)
y0 = int(H * 175 / 875)              # debajo del título de la app (filtros en adelante)
a = top.crop((0, y0, W, H))
det = Image.open(C.FIGURAS / "fig12_visor.png").convert("RGB")
w2, h2 = det.size                    # 4000 x 2140
s = w2 / 1400
b = det.crop((0, int(240 * s), int(315 * s), int(670 * s)))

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
