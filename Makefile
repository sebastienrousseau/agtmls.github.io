# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build serve theme-sync clean help

all: build

help:
	@echo "make build  - build the site into public/ and run every check"
	@echo "make serve  - build, then serve public/ on http://127.0.0.1:8000"
	@echo "make theme-sync THEME_DIR=<ssg-themes>/themes/opensource - copy _layouts/ from the theme"
	@echo "make clean  - remove build output"

build:
	bash scripts/build.sh
	ssg audit -o public -f ssg.toml --skip-network
	python3 scripts/check-seo.py public https://agtmls.com
	python3 scripts/wcag-static-audit.py
	python3 scripts/check-perf-budget.py

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	rm -rf public _serve
