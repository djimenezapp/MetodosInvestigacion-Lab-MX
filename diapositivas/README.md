# Diapositivas por capítulo

Una presentación de PowerPoint por capítulo, en estilo infografía, con el diálogo del profesor en las notas del orador.

| Archivo | Capítulo | Tema del programa |
|---|---|---|
| `Cap01_Metodos_de_la_ciencia.pptx` | 1. La metodología de la investigación científica | 1.1 |
| `Cap02_Etapas_del_proceso.pptx` | 2. Etapas del proceso de investigación | 1.2 |
| `Cap03_Etica_y_normatividad.pptx` | 3. Ética y normatividad | 1.2.1 |
| `Cap04_Tipos_de_investigacion.pptx` | 4. Tipos y formas de investigación | 1.3 |
| `Cap05_Planteamiento_del_problema.pptx` | 5. Planeación y planteamiento del problema | 1.4 |

Para volver a generarlas: `node build.js` (todas) o `node build.js 3` (una). El contenido está en `contenido/`.
Requiere `pptxgenjs`, `react`, `react-dom`, `react-icons` y `sharp`.
