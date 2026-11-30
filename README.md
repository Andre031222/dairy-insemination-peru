# Years of artificial insemination use and milk yield on Peruvian dairy farms

Code, derived estimates and figures for the study **"Years of artificial insemination use and milk yield on Peruvian dairy farms"**
(manuscript submitted to *Tropical Animal Health and Production*).

**Authors**

| Author | Affiliation | ORCID |
|---|---|---|
| Richar Andre Vilca-Solorzano (corresponding) | Faculty of Statistical and Computer Engineering, Universidad Nacional del Altiplano de Puno, Peru | [0009-0003-2385-5263](https://orcid.org/0009-0003-2385-5263) |
| Fred Torres-Cruz | Doctoral Program in Sustainable Agriculture, Universidad Nacional Agraria La Molina, Peru; Department of Biosystems, KU Leuven, Belgium | [0000-0003-0834-6834](https://orcid.org/0000-0003-0834-6834) |
| Eduardo Leuman Fuentes-Navarro | Faculty of Animal Science, Universidad Nacional Agraria La Molina, Peru | [0000-0001-9351-9853](https://orcid.org/0000-0001-9351-9853) |

![Processing and modelling workflow](results/figures/fig_workflow.png)

## What the study does

Peru promotes artificial insemination on smallholder dairy farms, but national evidence on its association
with milk yield is scarce. Since 2022 the National Agricultural Survey (ENA) of the National
Institute of Statistics and Informatics (INEI) records how many years each farm has used each practice.
This repository:

1. **Harmonises eleven ENA rounds (2014–2025)**: changing file formats, identifiers, questionnaires
   and sampling designs (strata, primary sampling units and expansion factors of each round).
2. **Adds remote-sensing covariates** computed in Google Earth Engine: SRTM altitude, dry-season
   MODIS NDVI and ERA5-Land frost days.
3. **Estimates the milk-yield differential of insemination by years of use** with design-weighted
   fixed effects, augmented inverse-probability weighting, a generalised propensity score and
   causal forests (`grf`).
4. **Publishes a decision-support viewer** with 13 design-based dairy indicators by department and
   province: <https://black-display-445217-p3.projects.earthengine.app/view/leche-genetica-peru>.

**Main result.** In the survey data, farms using insemination produced about 20–30% more milk per cow
than comparable farms in the same district (fixed-effects regressions and doubly robust estimators).
Estimates that control only for department are larger (about 30–44%), which points to territorial
confounding. Explaining the within-district differential away would require an unmeasured confounder
with a risk-ratio association of at least 1.77 with both insemination and yield, and Oster's delta is
above one in all specifications. The estimates do not show a differential that grows with years of use,
and recalled years of use are heaped on multiples of five.

![Study area](results/figures/fig_mapa_peru.png)

## Figures of the article

| Figure | Content | Produced by |
|---|---|---|
| Fig. 1 | Study area: milk yield and insemination use by province | `R/20_mapa_peru.R` |
| Fig. 2 | Processing and modelling workflow | `R/21_diagrama_flujo.R` (TikZ in `src/tikz/`) |
| Fig. 3 | Milk yield and adoption by survey round | `src/figuras_py/fig_series.py` |
| Fig. 4 | Yield differential by years of insemination use | `src/figuras_py/fig_maduracion.py` |
| Fig. 5 | Differential by farm group (causal forest) | `src/figuras_py/fig_heterogeneidad.py` |
| Fig. 6 | Decision-support viewer in Google Earth Engine | `src/capturar_visor.mjs` and `src/figuras_py/fig_visor.py` |

All figures are written to `results/figures/` as vector PDF and EPS and as 600-dpi TIFF and PNG.

![Decision-support viewer](results/figures/fig_visor.png)

The variables, their definitions and the ENA questionnaire items they come from (chapters 100, 400A,
400B, 500AB, 700, 800 and 900) are listed in `docs/diccionario_variables.md`.

## Repository structure

```text
R/                 numbered R scripts, run in order by R/00_run_all.R
  01-06            milk-producer base, practices, descriptives, territorial indicators, viewer export
  07-08            remote-sensing covariates and analytic file
  09-14            differential, maturation, heterogeneity, decomposition, return, robustness
  15-24            figures and tables (R/estilo_figuras.R holds the common style)
  25-26            revision analyses: district fixed effects, heaping of years of use,
                   sensitivity to unobserved confounding (E-value, Oster's delta;
                   26b re-checks Oster's delta with robomit and is run separately)
src/gee/           Python scripts for Google Earth Engine (altitude, NDVI, frost)
src/figuras_py/    Python (matplotlib) scripts for Figures 3-6 and the supplementary figures
src/tikz/          TikZ source of the workflow diagram (Fig. 2)
gee/               Earth Engine viewer (app_visor.js) and field dictionary
webapp/            stand-alone Leaflet version of the viewer
data/              README and manifests; raw INEI files are not redistributed
results/tables/    every estimate as CSV
results/figures/   figures (PDF and PNG)
results/RESULTADOS.md   all key numbers with standard errors and software versions
docs/              variable dictionary
```

## Reproducing the results

1. **Microdata.** Download the ENA modules listed in `data/raw/MANIFEST.tsv` (chapters 100, 400A,
   400B, 500AB, 700, 800, 900 and the spatial base, rounds 2014–2019 and 2021–2025) from the INEI
   portal <https://proyectos.inei.gob.pe/microdatos/> into `data/raw/ENA/<year>/`. The manifest gives
   the expected file names and SHA-256 checksums.
2. **Software.** R 4.6 with `data.table`, `haven`, `survey`, `fixest`, `grf`, `nnet`, `sf`, `dplyr`,
   `ggplot2`, `patchwork`, `ggrepel`, `ggspatial`, `rnaturalearth`, `ragg` and `scales`
   (`RhpcBLASctl` is optional). Python 3 with `matplotlib`, `numpy`, `pandas` and `Pillow` for
   Figures 3-6 (`src/figuras_py/todo.py` and `fig_visor.py`), Node.js 22 and Google Chrome for the
   viewer screenshots (`src/capturar_visor.mjs`), and `earthengine-api` for the Earth Engine covariates (an Earth Engine project is
   needed; set `PYTHON_EE` to the Python interpreter that has it).
3. **Run** `Rscript R/00_run_all.R` from the repository root. Each script states in its header what
   it reads, what it writes and how long it takes. Seeds are fixed and `sessionInfo()` is saved.

The district-level climate covariates are included in `data/external/clima/`. Point-level altitude
at the survey sampling points is not published because it locates survey segments.

## Data source and citation

Microdata: Instituto Nacional de Estadística e Informática (INEI), *Encuesta Nacional Agropecuaria*,
rounds 2014–2019 and 2021–2025, <https://proyectos.inei.gob.pe/microdatos/>.

If you use this code, please cite the article once published; until then, cite this repository
(GitHub's **Cite this repository** button uses `CITATION.cff`).

## License

Code: MIT License (see `LICENSE`). Derived estimates and figures: CC BY 4.0.

---

**Resumen en español.** *Años de uso de la inseminación artificial y rendimiento lechero en fincas
del Perú.* Este repositorio contiene el código, las estimaciones y las figuras del estudio
sobre el diferencial de leche por vaca asociado a la inseminación artificial y a sus años de uso,
con microdatos de la Encuesta Nacional Agropecuaria (INEI, 2014–2025), covariables de teledetección
de Google Earth Engine y bosques causales. Los microdatos del INEI no se redistribuyen: se descargan
del portal oficial siguiendo `data/raw/MANIFEST.tsv`.
