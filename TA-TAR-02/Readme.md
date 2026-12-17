# TA-TAR-02 — Priorización de requisitos con MoSCoW, Kano y votación ponderada

**Solicitud al docente:**

Ingeniero Guerrero, buenas noches. No alcancé a completar la TA-TAR-02 antes del límite de commits. ¿Me puede revisar la actividad solo por esta ocasión, si no es mucha molestia? Quedo atento.

**Gilmar Herrera**

---

| **Campo**         | **Detalle**                                                        |
| ----------------- | ------------------------------------------------------------------ |
| Estudiante        | Herrera Morán Gilmar Javier                                        |
| Universidad       | Universidad Técnica Estatal de Quevedo (UTEQ)                      |
| Asignatura        | Ingeniería de Requerimientos (ISR-401), cuarto nivel, paralelo A   |
| Docente           | PhD. Gleiston Cicerón Guerrero Ulloa                               |
| Actividad         | TA-TAR-02 — SUM, trabajo individual                                |
| Dominio asignado  | N.º 2: Cooperativa de transporte interparroquial: boletos y turnos |
| Límite de commits | Miércoles 16 de diciembre de 2026, 23:59                           |

## 1. Propósito

Comprobar que la prioridad de un requisito es una decisión respaldada por las partes interesadas y no una opinión del analista, aplicando tres técnicas de priorización a un dominio asignado con datos de personas reales.

## 2. Alcance de la actividad

1. 20 requisitos según ISO/IEC/IEEE 29148: al menos 12 funcionales y 8 de calidad cuantificados.
2. Categoría MoSCoW con justificación de una línea; Must no supera el 60 % del esfuerzo estimado.
3. Cuestionario Kano sobre 8 características con al menos 5 personas del dominio.
4. Votación ponderada: al menos 3 personas reparten 100 puntos entre los 20 requisitos.
5. Comparación de los tres órdenes y correlación de Spearman entre MoSCoW y la votación.
6. Lista priorizada final para la primera versión y justificación de lo que queda fuera.

## 3. Estructura de la carpeta

| **Ruta**                               | **Contenido**                                  |
| -------------------------------------- | ---------------------------------------------- |
| `main.tex`                             | Archivo principal del informe                  |
| `main.pdf`                             | Informe compilado                              |
| `referencias.bib`                      | Referencias bibliográficas                     |
| `datos/requisitos.csv`                 | ID, tipo, categoría MoSCoW y esfuerzo          |
| `datos/kano.csv`                       | Respuestas funcionales y disfuncionales        |
| `datos/votos.csv`                      | Puntos asignados por cada participante         |
| `datos/calcular.py`                    | Script de cálculo                              |
| `tablas/`                              | Tablas LaTeX que genera el script              |
| `evidencias/MANIFIESTO.md`             | Registro de participantes sin datos personales |
| `evidencias/cuestionario_kano.md`      | Formato del cuestionario                       |
| `evidencias/respuestas_formulario.csv` | Respuestas originales del cuestionario Kano    |
| `evidencias/respuestas_votacion.csv`   | Respuestas originales de la votación           |
| `portada_TA-TAR-02.tex` y `.pdf`       | Portada de una página para el SGA              |

## 4. Compilación

### Archivo principal y compilador

- Archivo principal: `TA-TAR-02/main.tex`
- Compilador: `pdflatex` (TeX Live 2022 o superior, MiKTeX u Overleaf)
- Gestor de referencias: `bibtex`, estilo `ieeetr`
- Codificación: UTF-8

### Dependencias

- Paquetes LaTeX: `fontenc`, `inputenc`, `babel` (spanish), `lmodern`, `geometry`, `tabularx`, `longtable`, `array`, `hyperref`
- Archivo `referencias.bib`
- Python 3 (biblioteca estándar), solo para recalcular las tablas

### Orden de comandos

```bash
git clone https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar.git
cd ISR401-HerreraMoranGilmar/TA-TAR-02
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
