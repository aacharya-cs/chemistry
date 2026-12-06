BOOK = Chemistry.pdf

.PHONY: pdf fig release chapters clean

pdf:
	latexmk -pdf main.tex

# Every chapter on its own, in parallel (fills the figure cache quickly before `make pdf`)
chapters:
	@ls chapters/vol*/ch*.tex | sed 's#chapters/##; s#\.tex##' | xargs -P 6 -I{} sh -c 'tools/chapter.sh {} > /dev/null 2>&1 || echo "failed: {}"'

# Draw one native figure on its own at printed size: make fig F=halo_sn2_rates
# (finds figures/*/NAME.tex; writes figures/preview-NAME.pdf)
fig:
	@cd figures && P=$$(ls */$(F).tex 2>/dev/null | head -1) && [ -n "$$P" ] || { echo "no figures/*/$(F).tex"; exit 1; }; \
	pdflatex -interaction=nonstopmode -jobname=preview-$(F) "\\def\\figname{$${P%.tex}}\\input{preview}" >/dev/null && echo figures/preview-$(F).pdf

release: pdf
	python3 tools/compress_pdf.py main.pdf $(BOOK)

clean:
	latexmk -C main.tex
	rm -f $(BOOK)
	rm -rf figures-cache figures/preview-* build
