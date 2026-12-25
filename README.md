# MetodosInvestigacion-Lab-MX

**Metodología de la investigación y estadística I. Manual del alumno**
Dr. Daniel Jiménez Alcantar · Escuela Nacional de Medicina y Homeopatía, IPN

Manual para la unidad de aprendizaje *Metodología de la Investigación y Estadística I* (Médico Cirujano y Homeópata, tercer semestre). Sigue el [programa oficial](https://www.enmh.ipn.mx/assets/files/enmh/docs/Oferta_Educativa/mcyh/s3/metodologia-de-investigacion-y-estadistica-i.pdf) vigente desde agosto de 2024.

📘 **Descarga el PDF:** [`pdf/Metodos_de_Investigacion_en_Salud.pdf`](pdf/Metodos_de_Investigacion_en_Salud.pdf)

📓 **Cuaderno de la práctica 3 en Colab:** [abrir](https://colab.research.google.com/github/djimenezapp/MetodosInvestigacion-Lab-MX/blob/main/codigo/practica_cancer_mama.ipynb)

## Contenido

| Unidad | Capítulos |
|---|---|
| I. Metodología de la investigación científica | 1. La metodología de la investigación científica (1.1) · 2. Etapas del proceso (1.2) · 3. Ética y normatividad (1.2.1) · 4. Tipos y formas de investigación (1.3) · 5. Planeación y planteamiento del problema (1.4) |
| II. Estructura del protocolo de investigación | 6. Objetivos, hipótesis, justificación y trascendencia (2.1) · 7. Variables (2.1.4, 2.2.1) · 8. Muestra (2.2.2) · 9. Sesgos y confusión (2.2) · 10. Investigación documental y marco teórico (2.3) · 11. El protocolo (2.1, 2.2.3) |
| III. Interpretación de los resultados | 12. Instrumentos y encuesta (3.1) · 13. Recopilar, procesar y organizar datos (3.2) · 14. Estadística descriptiva (3.3) · 15. Informe final (3.1, 3.4) |
| Para profundizar | 16. Inferencia · 17. Medidas de asociación |
| Prácticas y evaluación | 18. Prácticas 1, 2 y 3 · 19. Evidencias y evaluación por unidad · 20. Video de investigación · 21. Guía de estudio y examen de práctica |
| Apéndices | A. Formatos · B. Glosario · C. Solucionario · D. Bibliografía oficial |

## Estructura

```
libro/      LaTeX: main.tex, estilo.sty, capitulos/, evaluacion/, autoevaluacion/, apendices/, figuras/, referencias.bib
codigo/     programas de Python que calculan los ejemplos y las figuras (la salida de cada uno está en el .txt)
codigo/datos/   base simulada de la práctica 3 (sucia y limpia)
pdf/        versión compilada
diapositivas/   un PowerPoint por capítulo (capítulos 1 a 15, programa completo), con notas del profesor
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

Versión 0.2 (diciembre de 2026), en desarrollo.
