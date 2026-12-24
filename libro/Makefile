PDF = ../pdf/Metodos_de_Investigacion_en_Salud.pdf

.PHONY: all figuras clean

all:
	python3 autoevaluacion/preguntas.py
	xelatex -interaction=nonstopmode main.tex
	bibtex main
	xelatex -interaction=nonstopmode main.tex
	xelatex -interaction=nonstopmode main.tex
	cp main.pdf $(PDF)

figuras:
	cd ../codigo && for f in muestra medicion confusion descriptiva inferencia asociacion ejercicios practica3; do f=$$f.py; python3 $$f > $${f%.py}.txt; done

clean:
	rm -f main.aux main.log main.toc main.out main.bbl main.blg main.pdf
