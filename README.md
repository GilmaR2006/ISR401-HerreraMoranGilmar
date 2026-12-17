
# ISR-401 — Ingeniería de Requerimientos

**Estudiante:** Herrera Moran Gilmar Javier  
**Universidad:** Universidad Técnica Estatal de Quevedo (UTEQ)  
**Carrera:** Ingeniería en Software  
**Nivel:** Cuarto nivel · Paralelo A  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Docente:** Gleiston Cicerón Guerrero Ulloa, PhD.

---

## Descripción del repositorio

Este repositorio contiene el desarrollo de las actividades académicas correspondientes a la asignatura de **Ingeniería de Requerimientos (ISR-401)**, cursada en la carrera de Ingeniería en Software de la Universidad Técnica Estatal de Quevedo.

Su propósito es organizar, documentar y mantener un registro de los trabajos realizados durante el período académico. Se incluyen talleres, trabajos individuales, evaluaciones prácticas y actividades de aprendizaje experimental.

Cada actividad cuenta con su propia carpeta, donde se almacenan los documentos fuente, archivos PDF, referencias bibliográficas, imágenes, evidencias y recursos complementarios, según los requerimientos de cada trabajo.

## Actividades académicas

| Carpeta | Actividad | Tipo |
|---|---|---|
| [FORM-TL-01](FORM-TL-01/) | Taller de identificación y clasificación de tipos de requisitos. | Formativa |
| [TA-IND-01](TA-IND-01/) | Trabajo individual sobre la norma IEEE 29148 y los tipos de requisitos de un sistema conocido. | Sumativa |
| [EV-PRAC-01](EV-PRAC-01/) | Evaluación práctica de la Unidad I, caso FRÍOVAC: transcripción y documentación de la prueba escrita. | Sumativa |
| [EV-PRAC-02](EV-PRAC-02/) | Segunda evaluación práctica de la asignatura. | Evaluativa |
| [GA/EXP-02](GA/EXP-02/) | Actividad de aprendizaje y experiencia experimental. | Práctica |
| [TA-TAR-02](TA-TAR-02/) | Priorización de requisitos mediante los métodos MoSCoW, Kano y votación ponderada, aplicada a un sistema de transporte interparroquial. | Sumativa |

## Estructura del repositorio

```text
ISR401-HerreraMoranGilmar/
│
├── EV-PRAC-01/
│   └── Evaluación práctica de la Unidad I
│
├── EV-PRAC-02/
│   └── Segunda evaluación práctica
│
├── FORM-TL-01/
│   └── Taller de identificación y clasificación
│
├── GA/
│   └── EXP-02/
│       └── Actividad de aprendizaje experimental
│
├── TA-IND-01/
│   └── Trabajo individual IEEE 29148
│
├── TA-TAR-02/
│   └── Priorización de requisitos
│
└── README.md
```

*Nota: Cada directorio contiene los archivos correspondientes a su actividad académica. La organización puede ampliarse conforme se incorporen nuevos trabajos.*

## Herramientas y tecnologías utilizadas

Para el desarrollo de las actividades se utilizan diferentes herramientas tecnológicas:

- **LaTeX:** elaboración y estructuración de documentos académicos.
- **pdfLaTeX:** compilación de documentos fuente en formato PDF.
- **BibTeX:** gestión de referencias bibliográficas.
- **Git:** control de versiones y seguimiento de modificaciones.
- **GitHub:** almacenamiento y publicación de los trabajos académicos.
- **Overleaf:** edición y compilación de documentos LaTeX en línea.
- **Python:** apoyo en cálculos y procesamiento de información cuando la actividad lo requiere.

## Compilación de documentos

Los documentos elaborados en LaTeX pueden compilarse mediante TeX Live, MiKTeX u Overleaf, utilizando pdfLaTeX y codificación UTF-8.

### Requisitos generales

- Tener instalado un entorno de distribución LaTeX.
- Disponer del compilador pdfLaTeX.
- Contar con BibTeX cuando existan referencias bibliográficas.
- Mantener los archivos complementarios en sus respectivas carpetas.

### Descargar el repositorio

Para obtener una copia local del proyecto, ejecutar:

```bash
git clone https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar.git
```

Ingresar al directorio principal:

```bash
cd ISR401-HerreraMoranGilmar
```

### Ejemplo de compilación: FORM-TL-01

```bash
cd FORM-TL-01
pdflatex main.tex
pdflatex main.tex
```

Para generar la portada:

```bash
pdflatex portada_sga.tex
```

### Ejemplo de compilación: TA-IND-01

```bash
cd TA-IND-01
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

### Ejemplo de compilación: EV-PRAC-01

```bash
cd EV-PRAC-01
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

**Importante:** Los procedimientos de compilación pueden variar según la estructura y las dependencias de cada actividad. Se recomienda consultar el README individual de cada carpeta cuando esté disponible.

## Control de versiones

El repositorio utiliza Git y GitHub para registrar las modificaciones realizadas, incorporar nuevas actividades y conservar un historial de los trabajos desarrollados.

**Repositorio oficial:**

https://github.com/GilmaR2006/ISR401-HerreraMoranGilmar

## Consideraciones finales

Este repositorio constituye un espacio de organización y seguimiento del aprendizaje adquirido en la asignatura de Ingeniería de Requerimientos. Mediante las diferentes actividades se desarrollan conocimientos relacionados con la identificación, clasificación, especificación, análisis y priorización de requisitos, aplicando técnicas, metodologías y normas utilizadas en la ingeniería de software.

Los documentos se mantienen organizados para facilitar su consulta, revisión y evaluación académica.

## Datos personales y privacidad

No se publican datos personales de terceros ni información privada que no sea necesaria para la presentación de las actividades académicas.

---

**Autor:** Herrera Moran Gilmar Javier  
**Universidad Técnica Estatal de Quevedo (UTEQ)**  
**Carrera:** Ingeniería en Software  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)
