PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := submerged-ridge-two-cutoff-scales.pdf

.PHONY: all check c99 figures pdf lean sums verify-sums clean

all: check c99 figures pdf

check: results/check_ridge.txt

results/check_ridge.txt: code/check_ridge.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

c99: results/c99_cert.txt

results/c99_cert.txt: code/ridge_cert.c code/verify_c99.sh
	@mkdir -p results
	bash code/verify_c99.sh

figures:
	$(PYTHON) -B code/make_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker SubmergedRidge.Basic

sums:
	find README.md paper.md $(PAPER_PDF) intro code figures lean/SubmergedRidge lean/SubmergedRidge.lean lean/AxiomsCheck.lean lean/Challenge.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json results -maxdepth 3 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
