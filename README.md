# MetodosInvestigacion-Lab-MX

**Métodos de investigación en ciencias de la salud. Manual del alumno**
Dr. Daniel Jiménez Alcantar · Escuela Nacional de Medicina y Homeopatía, IPN

Manual de la unidad de aprendizaje *Métodos de Investigación*, construido a partir de las guías, prácticas, casos y actividades del curso.

📘 **Descarga el PDF:** [`pdf/Metodos_de_Investigacion_en_Salud.pdf`](pdf/Metodos_de_Investigacion_en_Salud.pdf)

📓 **Práctica 1 en Colab:** [abrir el cuaderno](https://colab.research.google.com/github/djimenezapp/MetodosInvestigacion-Lab-MX/blob/main/codigo/practica1_cancer_mama.ipynb)

## Contenido

| Unidad | Capítulos |
|---|---|
| I. Planeación de la investigación | 1. La investigación científica en salud · 2. Del suceso al planteamiento del problema · 3. Búsqueda de información y marco teórico · 4. Justificación, objetivos e hipótesis |
| II. Diseño del estudio | 5. Variables y su operacionalización · 6. Tipos de estudio · 7. Población, muestra y muestreo · 8. Instrumentos y recolección de datos · 9. Sesgos, confusión y causalidad · 10. Ética y normatividad |
| III. Estadística aplicada | 11. Estadística descriptiva · 12. Inferencia · 13. Medidas de frecuencia, asociación e impacto |
| IV. Integrar y comunicar | 14. El protocolo de investigación · 15. Comunicar los resultados |
| Prácticas y evaluación | 16. Prácticas del curso · 17. Actividad integradora: el video · 18. Guía de estudio y examen de práctica |
| Apéndices | A. Formatos para el protocolo · B. Glosario · C. Solucionario |

Cada capítulo incluye objetivos, ejemplos clínicos, una actividad de clase, ejercicios y seis preguntas de autoevaluación.

## Estructura

```
libro/      LaTeX: main.tex, estilo.sty, capitulos/, evaluacion/, autoevaluacion/, apendices/, figuras/, referencias.bib
codigo/     programas de Python que calculan los ejemplos y las figuras (la salida de cada uno está en el .txt)
pdf/        versión compilada
```

## Compilar

Requiere TeX Live con XeLaTeX, el paquete de español y la fuente Fira Sans.

```bash
pip install -r codigo/requirements.txt
cd libro
make figuras    # opcional: vuelve a calcular ejemplos y figuras
make
```

## Datos

Los tumores de mama son datos reales (*Breast Cancer Wisconsin Diagnostic*, scikit-learn). Los demás ejemplos numéricos son ficticios o simulados y están marcados como tales.

## Licencia

Texto y figuras: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).

Versión 0.1 (diciembre de 2026), en desarrollo.
