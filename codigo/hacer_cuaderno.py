"""Genera el cuaderno de la práctica 1 para Google Colab."""
import json, os
M, C = "markdown", "code"
celdas = [
(M, "# Práctica 1. Análisis metodológico de los tumores de mama\n**Métodos de investigación en ciencias de la salud** · Dr. Daniel Jiménez Alcantar · ENMH-IPN\n\nDatos: *Breast Cancer Wisconsin (Diagnostic)*, incluido en scikit-learn. Ejecuta cada celda con Shift + Enter."),
(M, "## Parte I. Análisis metodológico\nContesta aquí (doble clic para editar):\n1. Tipo de estudio y justificación:\n2. Unidad de análisis, población y muestra:\n3. Clasificación de las variables:\n4. Problema, objetivo general y dos específicos:\n5. Hipótesis nula y alternativa:"),
(M, "## Parte II. Exploración de datos\n### 1. Cargar los datos"),
(C, "import matplotlib.pyplot as plt\nfrom sklearn.datasets import load_breast_cancer\n\ndatos = load_breast_cancer(as_frame=True)\ndf = datos.frame\n# Atención al código: 0 = maligno, 1 = benigno\ndf['diagnostico'] = df['target'].map({0: 'maligno', 1: 'benigno'})\nprint('Observaciones:', df.shape[0])\nprint('Características medidas:', len(datos.feature_names))"),
(M, "### 2. Tabla de frecuencias"),
(C, "tabla = df['diagnostico'].value_counts().to_frame('n')\ntabla['%'] = (100 * tabla['n'] / tabla['n'].sum()).round(1)\nprint(tabla)"),
(M, "### 3. Medidas descriptivas por grupo"),
(C, "variables = ['mean radius', 'mean texture', 'mean area']\nprint(df.groupby('diagnostico')[variables].agg(['mean', 'median', 'std']).round(2).T)"),
(M, "### 4. Gráfica comparativa"),
(C, "grupos = [df.loc[df.diagnostico == g, 'mean radius'] for g in ('benigno', 'maligno')]\nfig, ax = plt.subplots(figsize=(6, 4))\nax.boxplot(grupos)\nax.set_xticks([1, 2], ['Benigno', 'Maligno'])\nax.set_ylabel('Radio medio del núcleo')\nplt.show()"),
(M, "### 5. Comparación de medias (t de Welch)"),
(C, "from scipy import stats\nr = stats.ttest_ind(grupos[1], grupos[0], equal_var=False)\nic = r.confidence_interval()\nprint(f'Diferencia: {grupos[1].mean() - grupos[0].mean():.2f} (IC95%: {ic.low:.2f} a {ic.high:.2f}), t = {r.statistic:.1f}')\nprint('p < 0.001' if r.pvalue < 0.001 else f'p = {r.pvalue:.3f}')"),
(M, "## Parte III. Interpretación\n1. ¿Hay diferencias entre los grupos?\n2. ¿Se puede afirmar causalidad? ¿Por qué?\n3. Tres sesgos o limitaciones:\n4. Tres mejoras para un protocolo:")]
nb = {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}},
 "cells": [dict(id=f"c{i}", cell_type=t, metadata={}, source=s.splitlines(True), **({"outputs": [], "execution_count": None} if t == C else {})) for i, (t, s) in enumerate(celdas)]}
json.dump(nb, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "practica1_cancer_mama.ipynb"), "w"), ensure_ascii=False, indent=1)
