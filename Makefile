.PHONY: help install sync-check build lint watch bump-patch bump-minor bump-major clean

help:
	@echo "dialed-in targets:"
	@echo "  make install                 Install vault + commands + skill locally (idempotent)"
	@echo "  make sync-check              Diff working current.md vs live Desktop mirror (live.md)"
	@echo ""
	@echo "skill build targets:"
	@echo "  make build [SKILL=name]      Lint and zip skills into dist/"
	@echo "  make watch [SKILL=name]      Auto-rebuild on file save (stdlib polling)"
	@echo "  make lint [SKILL=name]       Lint frontmatter and VERSION only"
	@echo "  make bump-patch [SKILL=name] Bump VERSION patch (1.0.0 -> 1.0.1)"
	@echo "  make bump-minor [SKILL=name] Bump VERSION minor (1.0.0 -> 1.1.0)"
	@echo "  make bump-major [SKILL=name] Bump VERSION major (1.0.0 -> 2.0.0)"
	@echo "  make clean                   Remove dist/"
	@echo ""
	@echo "Drop dist/<skill>-latest.zip into Claude.ai for live iteration."

build:
	@python3 scripts/build-skill.py $(SKILL)

lint:
	@python3 scripts/build-skill.py --lint $(SKILL)

watch:
	@python3 -u scripts/watch.py $(SKILL)

bump-patch:
	@python3 scripts/bump-version.py $(SKILL) patch

bump-minor:
	@python3 scripts/bump-version.py $(SKILL) minor

bump-major:
	@python3 scripts/bump-version.py $(SKILL) major

install:
	@bash install.sh

sync-check:
	@bash scripts/sync-check.sh

clean:
	@rm -rf dist
	@echo "removed dist/"
