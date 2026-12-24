"""Banco de autoevaluación. Genera capXX.tex y el apéndice del solucionario.
Cada pregunta: (enunciado, [correcta, distractor, distractor, distractor], justificación). El orden se baraja con semilla fija."""
import os, random
T = {1:"La investigación científica en salud",2:"Del suceso al planteamiento del problema",3:"Búsqueda de información y marco teórico",
4:"Justificación, objetivos e hipótesis",5:"Variables y su operacionalización",6:"Tipos de estudio",7:"Población, muestra y muestreo",
8:"Instrumentos y recolección de datos",9:"Sesgos, confusión y causalidad",10:"Ética y normatividad",11:"Estadística descriptiva",
12:"Inferencia",13:"Medidas de frecuencia, asociación e impacto",14:"El protocolo de investigación",15:"Comunicar los resultados"}
Q = {
1:[(r"Entrevistar a embarazadas para entender por qué dejan el hierro corresponde al enfoque\ldots",["cualitativo","cuantitativo","experimental","ecológico"],"Busca significados y razones, no cantidades."),
(r"El diseño metodológico depende\ldots",["de la pregunta de investigación","del programa estadístico","del presupuesto únicamente","de la preferencia del asesor"],"Primero la pregunta; después, el diseño que pueda responderla."),
(r"¿Qué distingue al conocimiento científico de la experiencia personal?",["Otros pueden verificarlo","Nunca se equivoca","No necesita comparación","Lo producen solo los médicos"],"La ciencia reconoce su error y permite repetir el procedimiento."),
(r"Olvidar registrar el tabaquismo en un estudio de EPOC es un error de\ldots",["planeación","redacción","citación","azar"],"Lo que no se midió no se puede recuperar en el análisis."),
(r"``¿Qué porcentaje de mis pacientes con diabetes está en control?'' es una pregunta\ldots",["cuantitativa descriptiva","cualitativa","experimental","mixta"],"Pide una frecuencia y no compara grupos."),
(r"Un paciente mejora de un catarro tras tomar un jarabe. Para saber si fue el jarabe hace falta\ldots",["un grupo de comparación","otro médico que opine igual","una dosis mayor","preguntarle al paciente"],"Sin comparación no se sabe si habría mejorado solo.")],
2:[(r"``Veo muchos niños con sobrepeso en la consulta'' es\ldots",["una captación del suceso","un problema delimitado","una hipótesis nula","un objetivo general"],"Es una observación inicial, sin variables ni población definidas."),
(r"En FINER, la E significa\ldots",["ética","económica","estadística","experimental"],"Factible, interesante, novedosa, ética y relevante."),
(r"En la estructura PECO, la E es\ldots",["la exposición","la estadística","la edad","el efecto"],"PECO sustituye la intervención de PICO por la exposición."),
(r"¿Qué error tiene ``las familias no hacen caso''?",["Es un juicio de valor que no se puede medir","Le falta una referencia","Está en presente","Es muy específico"],"No hay definición de ``hacer caso'' y culpa sin evidencia."),
(r"¿Cuál pregunta está delimitada?",["¿Cuál es la prevalencia de anemia en embarazadas del centro de salud X en 2026?","¿Por qué hay anemia?","¿Es mala la anemia?","¿Qué hacer con las embarazadas?"],"Tiene población, variable, lugar y tiempo."),
(r"Si solo se mide una vez, conviene evitar la palabra\ldots",["incremento","asociación","prevalencia","frecuencia"],"Un cambio requiere al menos dos mediciones.")],
3:[(r"Para reunir sinónimos en una búsqueda se usa\ldots",["OR","AND","NOT","MeSH"],"OR amplía; AND cruza conceptos."),
(r"Los descriptores en español para ciencias de la salud son\ldots",["DeCS","PRISMA","CONSORT","DOI"],"DeCS es el vocabulario en español; MeSH, el de la Biblioteca Nacional de Medicina de EUA."),
(r"¿En qué sección de un artículo decides si le crees?",["Métodos","Agradecimientos","Título","Referencias"],"Los métodos muestran cómo se obtuvo el resultado."),
(r"En Vancouver, la cita en el texto es\ldots",["un número por orden de aparición","autor y año","el título completo","una nota al pie obligatoria"],"Autor y año es APA."),
(r"Una IA te da una referencia perfecta. Lo primero es\ldots",["comprobar que existe y leerla","citarla en Vancouver","pedirle otra","citar a la IA como autora"],"Los asistentes de IA pueden inventar referencias."),
(r"Cambiar tres sinónimos de un párrafo ajeno y poner la cita es\ldots",["plagio","parafrasear","una cita textual","una síntesis"],"La estructura y la idea redactada siguen siendo del autor original.")],
4:[(r"``¿A cuántos afecta?'' corresponde al criterio de\ldots",["magnitud","trascendencia","vulnerabilidad","factibilidad"],"La trascendencia se refiere a las consecuencias."),
(r"¿Cuál es un buen verbo para un objetivo?",["Estimar","Concientizar","Conocer","Comprender"],"Se puede comprobar si se cumplió."),
(r"``Aplicar 100 encuestas'' no es un objetivo porque es\ldots",["una actividad","una hipótesis","un sesgo","un resultado"],"Es un medio, no lo que se quiere saber."),
(r"La hipótesis que se somete a la prueba estadística es\ldots",["la nula","la de trabajo","la general","la descriptiva"],"Es la única que dice con exactitud qué se espera: ninguna diferencia."),
(r"¿Qué estudio puede no llevar hipótesis?",["El que estima una prevalencia","Un ensayo clínico","Una cohorte que compara riesgos","Uno de casos y controles"],"Los puramente descriptivos no comparan."),
(r"El objetivo general es\ldots",["la pregunta de investigación convertida en acción","la lista de actividades","el beneficio esperado","el resumen del marco teórico"],"Verbo + variables + población + lugar + tiempo.")],
5:[(r"El estadio de un cáncer (I, II, III, IV) es una variable\ldots",["cualitativa ordinal","cualitativa nominal","cuantitativa discreta","cuantitativa continua"],"Son categorías con orden, sin distancia definida."),
(r"El número de partos es una variable\ldots",["cuantitativa discreta","cuantitativa continua","ordinal","nominal"],"Se cuenta en enteros."),
(r"La temperatura en °C está en escala\ldots",["de intervalo","de razón","ordinal","nominal"],"Su cero es arbitrario."),
(r"Más controles llevan a recibir hierro y eso reduce la anemia. Recibir hierro es una variable\ldots",["mediadora","confusora","dependiente","constante"],"Está en el camino entre la exposición y el desenlace."),
(r"¿Cuál es una definición operacional?",["Hemoglobina menor de 11.0 g/dL en la biometría del tercer trimestre","Falta de sangre","Sentirse débil","Disminución de la hemoglobina normal"],"Dice con exactitud cómo se mide y con qué corte."),
(r"Es mejor registrar la edad\ldots",["en años cumplidos","en grupos de diez años","como joven o adulto","solo si es mayor de 18"],"De continua se puede pasar a categorías, pero no al revés.")],
6:[(r"Un estudio que parte de enfermos y sanos y busca exposiciones pasadas es\ldots",["de casos y controles","una cohorte","un ensayo clínico","ecológico"],"Parte del desenlace."),
(r"Lo que define a un ensayo clínico aleatorizado es que\ldots",["la intervención se asigna al azar","los participantes se eligen al azar","dura más de un año","se hace en un hospital"],"Asignación al azar no es lo mismo que muestreo al azar."),
(r"La mayor debilidad del transversal analítico es\ldots",["no saber qué ocurrió primero","su costo","que no usa estadística","que dura mucho"],"Mide exposición y desenlace a la vez."),
(r"Correlacionar el consumo de sal y los infartos de 30 países es un estudio\ldots",["ecológico","de cohorte","experimental","de caso"],"La unidad de análisis es el país."),
(r"Para una enfermedad rara conviene\ldots",["casos y controles","un transversal","una cohorte pequeña","un reporte de caso"],"Se reúnen los casos sin esperar a que aparezcan."),
(r"¿Por qué no se asigna al azar a fumar o no fumar?",["Porque no es ético","Porque no hay fórmulas","Porque es ecológico","Porque no se puede medir"],"Se sabe que daña.")],
7:[(r"Aumentar el tamaño de una muestra por conveniencia\ldots",["no elimina el sesgo","la vuelve probabilística","elimina el sesgo","reduce la prevalencia"],"Solo hace más precisa una estimación equivocada."),
(r"Sortear escuelas y estudiar a todos sus alumnos es muestreo\ldots",["por conglomerados","estratificado","sistemático","por cuotas"],"Se sortean grupos completos."),
(r"Si $p$ es desconocida, para el tamaño de muestra se usa\ldots",["0.50","0.05","0.95","0.10"],"Da el valor máximo de p(1-p) y, por tanto, la muestra más grande."),
(r"Con precisión de 5 puntos se requieren 323 personas. Con 3 puntos se necesitan\ldots",["más","menos","las mismas","la mitad"],"La precisión está al cuadrado en el denominador."),
(r"Un participante retira su consentimiento a mitad del estudio. Es un criterio de\ldots",["eliminación","exclusión","inclusión","estratificación"],"Ocurre cuando ya había entrado."),
(r"La potencia es la probabilidad de\ldots",["detectar una diferencia que existe","rechazar una hipótesis nula cierta","equivocarse","que la hipótesis nula sea cierta"],"Es 1 menos el error tipo II.")],
8:[(r"Una báscula que siempre marca dos kilos de más es\ldots",["confiable, pero no válida","válida, pero no confiable","válida y confiable","ni válida ni confiable"],"Repite el resultado, pero no es el verdadero."),
(r"Para medir el acuerdo entre dos radiólogos sobre ``neumonía sí/no'' se usa\ldots",["kappa","alfa de Cronbach","la t de Student","el NNT"],"Kappa descuenta el acuerdo por azar."),
(r"``De los que salieron positivos, ¿cuántos están enfermos?'' es\ldots",["el valor predictivo positivo","la sensibilidad","la especificidad","la prevalencia"],"La sensibilidad parte de los enfermos."),
(r"Si baja la prevalencia, el valor predictivo positivo\ldots",["baja","sube","no cambia","se vuelve igual a la sensibilidad"],"Hay más falsos positivos por cada verdadero positivo."),
(r"``¿Come frutas y verduras?'' es una pregunta\ldots",["doble","inductora","abierta","filtro"],"Pregunta dos cosas y admite una sola respuesta."),
(r"En la base de datos, un dato faltante se registra\ldots",["vacío","como 0","con el promedio","como ``aprox.''"],"El cero es un valor; no significa ausencia de dato.")],
9:[(r"El error que no disminuye al aumentar la muestra es\ldots",["el sesgo","el error aleatorio","el error estándar","el error tipo II"],"El sesgo es sistemático."),
(r"Una madre de un niño enfermo recuerda mejor los medicamentos que tomó. Es un sesgo de\ldots",["memoria","selección","publicación","Berkson"],"Es un sesgo de información frecuente en casos y controles."),
(r"El RR crudo es 2.9 y en cada estrato vale 1.0. Esto indica\ldots",["confusión","causalidad","un error tipo II","falta de potencia"],"La asociación desaparece al separar por la confusora."),
(r"¿Qué estrategia controla también las confusoras desconocidas?",["La asignación al azar","La estratificación","La regresión","El pareamiento"],"Las otras solo controlan lo que se conoce y se mide."),
(r"El único aspecto indispensable de Bradford Hill es\ldots",["la temporalidad","la especificidad","la analogía","la fuerza"],"La causa debe ocurrir antes que el efecto."),
(r"Estudiar solo a pacientes que siguen vivos produce un sesgo de\ldots",["supervivencia","memoria","deseabilidad social","entrevistador"],"Los casos más graves ya no están.")],
10:[(r"Revisar expedientes de años anteriores se clasifica, en general, como investigación\ldots",["sin riesgo","con riesgo mínimo","con riesgo mayor que el mínimo","exenta de comité"],"Es documental retrospectiva; aun así, pasa por el comité."),
(r"La revisión de 2024 de Helsinki cambió ``sujetos'' por\ldots",["participantes","pacientes","casos","voluntarios sanos"],"Reconoce a las personas como parte activa."),
(r"Aceptación de una niña de 10 años para participar:",["asentimiento","consentimiento","autorización","dictamen"],"Se suma al consentimiento de quien ejerce la patria potestad."),
(r"Completar uno mismo los cuestionarios que faltaron es\ldots",["fabricar datos","falsificar","plagiar","imputar"],"Son datos que nadie proporcionó."),
(r"¿Quién decide si un proyecto está exento de revisión?",["El comité de ética","El investigador","El profesor","El estadístico"],"No puede ser juez de su propio proyecto."),
(r"Elegir a una población solo porque es fácil de convencer viola el principio de\ldots",["justicia","beneficencia","confidencialidad","veracidad"],"Las cargas se deben repartir de forma equitativa.")],
11:[(r"Para los días de hospitalización, muy asimétricos, conviene informar\ldots",["mediana y rango intercuartil","media y DE","solo la moda","media y rango"],"La mediana resiste los valores extremos."),
(r"La media de 18, 20, 22, 22 y 25 es\ldots",["21.4","22","21","20.5"],"107 entre 5."),
(r"En una distribución normal, entre la media y dos desviaciones a cada lado está alrededor del\ldots",[r"95\,\%",r"68\,\%",r"99.7\,\%",r"50\,\%"],"Con una desviación es 68\\,\\% y con tres, 99.7\\,\\%."),
(r"Dos clínicas tienen la misma media y distinta DE. Difieren en\ldots",["su dispersión","su promedio","su número de pacientes","su mediana, siempre"],"La DE mide qué tan separados están los datos."),
(r"Para comparar el IMC de tres grupos, la mejor gráfica es\ldots",["cajas lado a lado","pastel","líneas","dispersión"],"Muestra centro, dispersión y extremos de cada grupo."),
(r"Un valor con $z=-1.33$ está\ldots",["1.33 desviaciones debajo de la media",r"1.33\,\% debajo de la media","1.33 unidades arriba de la media","fuera de la distribución"],"La puntuación z cuenta desviaciones estándar.")],
12:[(r"El valor p es la probabilidad de\ldots",["un resultado tan extremo como el observado, o más, si $H_0$ fuera cierta","que $H_0$ sea cierta","que $H_1$ sea falsa","repetir el resultado"],"Se calcula suponiendo que la hipótesis nula es verdadera."),
(r"Un IC95\,\% de una diferencia de medias va de $-2$ a 5. Entonces\ldots",[r"no es significativa al 5\,\%",r"es significativa al 5\,\%","la diferencia es 0","hubo un error tipo I"],"El intervalo incluye el 0."),
(r"En una tabla de $2\times2$ con esperados menores de 5 se usa\ldots",["la prueba exacta de Fisher","la t pareada","ANOVA","la correlación de Pearson"],"La ji cuadrada deja de ser buena aproximación."),
(r"Decir que un tratamiento funciona cuando no funciona es un error\ldots",["tipo I","tipo II","estándar","de muestreo"],"Es una falsa alarma."),
(r"Glucosa antes y después en los mismos pacientes:",["t pareada","t para grupos independientes","ji cuadrada","regresión logística"],"Las dos mediciones son de la misma persona."),
(r"Con 5000 pacientes por grupo, una diferencia de 1 mmHg con $p<0.001$ es\ldots",["significativa, pero poco relevante","muy importante","un error tipo II","clínicamente decisiva"],"La p pequeña se debe al tamaño de la muestra.")],
13:[(r"En un estudio de casos y controles se calcula\ldots",["la razón de momios","la incidencia","el riesgo relativo","el NNT"],"El investigador fija el número de enfermos; no hay riesgo que calcular."),
(r"$RR=0.70$ significa que el riesgo es\ldots",[r"30\,\% menor",r"70\,\% menor",r"70\,\% mayor",r"30\,\% mayor"],"1 menos 0.70 es 0.30."),
(r"El riesgo baja de 12\,\% a 8\,\%. El NNT es\ldots",["25","4","33","12"],"1 entre 0.04."),
(r"La RM se parece al RR cuando\ldots",["la enfermedad es rara","la muestra es pequeña","la enfermedad es muy común","hay confusión"],"Con eventos frecuentes, la RM exagera."),
(r"Un tratamiento que alarga la vida sin curar hace que la prevalencia\ldots",["aumente","disminuya","sea cero","iguale a la incidencia"],"Los casos permanecen más tiempo."),
(r"RM de 1.8 con IC95\,\% de 0.9 a 3.6:",[r"no es significativa al 5\,\%","demuestra que no hay riesgo","es significativa","está mal calculada"],"Incluye el 1, pero tampoco descarta un riesgo importante.")],
14:[(r"El protocolo se redacta en\ldots",["futuro","pasado","imperativo","condicional"],"Describe lo que se hará."),
(r"``Se usará SPSS'' como plan de análisis es insuficiente porque\ldots",["no dice qué prueba responde a cada objetivo","SPSS no es válido","debe usarse Python","falta el costo"],"El programa es la herramienta, no el análisis."),
(r"¿Cuándo se puede empezar a recolectar datos?",["Después del dictamen del comité de ética","Al terminar el marco teórico","Cuando lo diga el asesor","Al entregar el protocolo"],"Ni un dato antes del dictamen."),
(r"Un título que dice ``causas'' en un estudio transversal\ldots",["promete más de lo que el diseño permite","es correcto","necesita más palabras","debe ir en inglés"],"Un transversal muestra asociación."),
(r"La sección que explica por qué vale la pena el estudio es\ldots",["la justificación","el cronograma","la hipótesis","el anexo"],"Magnitud, trascendencia, vulnerabilidad y factibilidad."),
(r"La matriz de congruencia sirve para comprobar que\ldots",["objetivos, variables y análisis se corresponden","las referencias están completas","el presupuesto alcanza","no hay plagio"],"Se lee columna por columna.")],
15:[(r"``La media de edad fue de 24 años'' va en\ldots",["Resultados","Métodos","Discusión","Introducción"],"Es un dato sin interpretación."),
(r"La lista para informar un estudio observacional es\ldots",["STROBE","CONSORT","PRISMA","FINER"],"CONSORT es para ensayos y PRISMA para revisiones sistemáticas."),
(r"Una herramienta de IA puede aparecer como autora\ldots",["nunca, porque no responde por el trabajo","si escribió más de la mitad","si es de pago","si se le agradece"],"Su uso se declara, pero la autoría exige responsabilidad."),
(r"Las limitaciones se discuten en\ldots",["la Discusión","los Resultados","el Título","las Referencias"],"Se explican junto con el alcance de los hallazgos."),
(r"La duración máxima del video del curso es de\ldots",["5 minutos","10 minutos","3 minutos","15 minutos"],"Incluye portada y créditos."),
(r"Un resumen estructurado debe incluir\ldots",["los resultados con números","todas las referencias","la tabla 1","los agradecimientos"],"Es lo único que leerá la mayoría.")]}
L = "abcd"
def baraja(n):
    r = random.Random(2026 + n); pos = [0, 1, 2, 3, r.randrange(4), r.randrange(4)]; r.shuffle(pos); out = []
    for (q, o, j), p in zip(Q[n], pos):
        m = o[1:]; r.shuffle(m); m.insert(p, o[0]); out.append((q, m, p, j))
    return out
def cap(P):
    s = [ r"\addcontentsline{toc}{section}{Autoevaluación}",
         r"Elige la respuesta correcta. Las respuestas están en el apéndice~\ref{ap:solucionario}.",
         r"\begin{multicols}{2}\small\raggedright", r"\begin{enumerate}[label=\textbf{\arabic*.},leftmargin=*,itemsep=6pt]"]
    for q, m, p, j in P:
        s += [r"\item \begin{minipage}[t]{\linewidth}" + q, r"\begin{enumerate}[label=\alph*),itemsep=0pt,topsep=2pt]"] + [r"\item " + x for x in m] + [r"\end{enumerate}\end{minipage}"]
    return "\n".join(s + [r"\end{enumerate}\end{multicols}"]) + "\n"
if __name__ == "__main__":
    h = os.path.dirname(os.path.abspath(__file__)); sol = [r"\section{Autoevaluaciones}"]
    for n in sorted(Q):
        assert len(Q[n]) == 6 and all(len(set(o)) == 4 for _, o, _ in Q[n]), n
        P = baraja(n); open(os.path.join(h, f"cap{n:02d}.tex"), "w").write(cap(P))
        sol += [r"\subsection*{Capítulo %d. %s}" % (n, T[n]), r"\begin{enumerate}[label=\textbf{\arabic*.},leftmargin=*,itemsep=1pt]"]
        sol += [r"\item \textbf{\textcolor{guinda}{%s)}} %s" % (L[p], j) for q, m, p, j in P] + [r"\end{enumerate}"]
    open(os.path.join(h, "soluciones.tex"), "w").write("\n".join(sol) + "\n"); print("ok")
