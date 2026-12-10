Policy brief, Team_TTA, EconProdigy 8.0 Round 1.
main.tex         the brief (full text).        refs.tex   the reference list data (title, outlet, date, link) in the deck's format.
count_words.py   word counter (Summary to References).
Compile: latexmk -xelatex main.tex   (or ./build.sh; Overleaf: Menu > Compiler > XeLaTeX). No biber needed.
Times New Roman: install it, or copy times.ttf, timesbd.ttf, timesi.ttf, timesbi.ttf into fonts/.
Without it the build uses TeX Gyre Termes or Liberation Serif (same metrics). Check: pdffonts main.pdf
Word count: python3 count_words.py main.pdf --sections   (limit 1,200; counts figure text too).
Cite in main.tex with \pc{key} = (Author, Year), \tc{key} = Author (Year); add a source by adding one \refdata line in refs.tex and one \refline{key} in the References section.
