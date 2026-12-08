# GA-EXP-02 — Coevaluación de exposiciones (GA-SUM-02, EXP-1)

**Estudiante:** Herrera Moran Gilmar Javier
**Asignatura:** Ingeniería de Requerimientos (ISR-401) · 4.º nivel, paralelo A · UTEQ
**Docente:** Gleiston Cicerón Guerrero Ulloa, PhD
**Equipo evaluador:** H · **Fecha de las exposiciones:** 1 de diciembre de 2026

Informes de coevaluación de las exposiciones de otros equipos, elaborados con la rúbrica de seis dimensiones de la actividad. Cada equipo evaluado tiene su propia carpeta con su informe en LaTeX y en PDF.

## Contenido de la carpeta `GA/EXP-02/`

| Carpeta | Equipo evaluado | Tema expuesto | Nota |
|---|---|---|---|
| [AALM/](https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar/tree/main/GA/EXP-02/AALM) | AALM | TraceCloud: gestión y trazabilidad de requisitos de software | 8,63 / 10 |
| [BCCH/](https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar/tree/main/GA/EXP-02/BCCH) | BCCH | IA generativa como apoyo a la elicitación de requisitos | 4,88 / 10 |
| [FNR/](https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar/tree/main/GA/EXP-02/FNR) | FNR | Técnicas de elicitación y herramientas automatizadas: StrictDoc en Pauly Creative's Craft | 8,25 / 10 |

Dentro de cada carpeta:

| Archivo | Descripción |
|---|---|
| `main.tex` | **Archivo principal.** Datos generales, observaciones por dimensión, cálculo de la nota y comentario de cierre |
| `main.pdf` | PDF compilado del informe |
| `Readme.md` | Descripción de la carpeta |

## Rúbrica y cálculo de la nota

Cada dimensión se valora con un nivel y se pondera así:

| Dimensión | Peso |
|---|---:|
| Cumplimiento de la guía / cobertura de la actividad | 10 % |
| Fundamentación conceptual | 20 % |
| Desarrollo técnico / aplicación técnica | 15 % |
| Análisis y recomendación | 20 % |
| Comunicación oral y visual | 25 % |
| Fuentes y créditos | 10 % |

Nota sobre 10:

```
N = Σ (peso × nivel) / 40
```

Ejemplo (BCCH): `(10·3 + 20·3 + 15·1 + 20·2 + 25·2 + 10·0) / 40 = 195 / 40 = 4,88`.

## Compilador

- **pdfLaTeX**, TeX Live 2022 o superior, MiKTeX u Overleaf.
- Codificación UTF-8.
- La bibliografía no aplica: los informes no usan BibTeX ni Biber.

## Dependencias (paquetes LaTeX)

`babel` (`spanish`), `inputenc`, `fontenc`, `geometry`, `xcolor` (opción `table`), `array`, `tabularx`, `booktabs`, `longtable`, `enumitem`, `fancyhdr`, `titlesec`, `microtype`, `amsmath`.

## Orden de compilación

Desde la carpeta de cada equipo (por ejemplo `GA/EXP-02/BCCH/`):

```bash
pdflatex main.tex
pdflatex main.tex
```

Se compila dos veces para que la cabecera y las referencias internas queden correctas.

## En Overleaf

Subir la carpeta del equipo, elegir `main.tex` como documento principal, compilador **pdfLaTeX** y pulsar *Recompile*.

## Alcance

Las valoraciones se basan en lo observado durante cada exposición. No se contó con los archivos originales de las diapositivas.

## Datos personales

No se publican datos personales de terceros en este repositorio.
