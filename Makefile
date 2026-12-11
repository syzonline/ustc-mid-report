.PHONY: all blank example long-example fetch-fonts fetch-open-fonts test clean

LATEXMK := latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/work
USER_FONT_DIR := $(HOME)/.local/share/fonts/ustc-midreport

all: build/main.pdf

build/main.pdf: main.tex report.tex midreport.sty $(wildcard chapters/*.tex) $(wildcard refs.bib)
	@mkdir -p build/work
	$(LATEXMK) main.tex
	cp build/work/main.pdf $@

blank: build/blank.pdf

build/blank.pdf: main.tex report.tex midreport.sty
	@mkdir -p build/work
	$(LATEXMK) -jobname=blank -usepretex='\PassOptionsToPackage{strict}{midreport}' main.tex
	cp build/work/blank.pdf $@

example: build/example.pdf

build/example.pdf: main.tex report.tex examples/fields.tex midreport.sty
	@mkdir -p build/work
	$(LATEXMK) -jobname=example -usepretex='\PassOptionsToPackage{strict}{midreport}\AddToHook{begindocument/before}{\input{examples/fields}}' main.tex
	cp build/work/example.pdf $@

long-example: build/long-example.pdf

build/long-example.pdf: main.tex report.tex $(wildcard examples/long_demo/*.tex) refs.bib midreport.sty
	@mkdir -p build/work
	$(LATEXMK) -jobname=long-example -usepretex='\AddToHook{begindocument/before}{\input{examples/long_demo/meta}}' main.tex
	cp build/work/long-example.pdf $@

# 参考 ustctug/modern-ustc-proposal 方案拉取全部 7 款原件字库（含华文行楷、华文楷体、宋体、黑体、楷体_GB2312、等线常规/粗体与 Times New Roman）
fetch-fonts:
	@mkdir -p "$(USER_FONT_DIR)"
	curl -fsSL "https://raw.githubusercontent.com/chengda/popular-fonts/master/%E5%8D%8E%E6%96%87%E8%A1%8C%E6%A5%B7.ttf" -o "$(USER_FONT_DIR)/STXINGKA.ttf"
	curl -fsSL "https://raw.githubusercontent.com/chengda/popular-fonts/master/%E5%8D%8E%E6%96%87%E6%A5%B7%E4%BD%93.ttf" -o "$(USER_FONT_DIR)/STKAITI.ttf"
	curl -fsSL "https://raw.githubusercontent.com/StellarCN/scp_zh/master/fonts/SimSun.ttf" -o "$(USER_FONT_DIR)/SimSun.ttf"
	curl -fsSL "https://raw.githubusercontent.com/StellarCN/scp_zh/master/fonts/SimHei.ttf" -o "$(USER_FONT_DIR)/SimHei.ttf"
	curl -fsSL "https://raw.githubusercontent.com/StellarCN/scp_zh/master/fonts/SimKai.ttf" -o "$(USER_FONT_DIR)/SimKai.ttf"
	curl -fsSL "https://huggingface.co/lithiumice/ttf_fonts/resolve/main/Deng.ttf" -o "$(USER_FONT_DIR)/Deng.ttf"
	curl -fsSL "https://huggingface.co/lithiumice/ttf_fonts/resolve/main/Dengb.ttf" -o "$(USER_FONT_DIR)/Dengb.ttf"
	@for f in times.ttf timesbd.ttf timesi.ttf timesbi.ttf; do \
	  curl -fsSL "https://raw.githubusercontent.com/siaimes/pytorch/master/fonts/$$f" -o "$(USER_FONT_DIR)/$$f"; \
	done
	fc-cache -f "$(HOME)/.local/share/fonts"

# 可选：为 enhanced 纯开源模式拉取 SIL OFL 开源行楷与霞鹜文楷
fetch-open-fonts:
	@mkdir -p "$(USER_FONT_DIR)"
	curl -fsSL "https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf" -o "$(USER_FONT_DIR)/MaShanZheng-Regular.ttf"
	curl -fsSL "https://api.github.com/repos/lxgw/LxgwWenKai/releases/latest" | grep -oE 'https://github\.com/lxgw/LxgwWenKai/releases/download/[^"]+LXGWWenKai-(Regular|Medium)\.ttf' | sort -u | while read url; do curl -fsSL "$$url" -o "$(USER_FONT_DIR)/$$(basename "$$url")"; done
	fc-cache -f "$(HOME)/.local/share/fonts"

test:
	python3 tests/check.py

clean:
	rm -rf build/work
