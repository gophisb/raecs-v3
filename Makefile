# RAECS developer commands — thin wrappers over the governance gates.
.PHONY: help test gate lint scan evidence status export init

help:
	@echo "RAECS commands:"
	@echo "  make test      run the full gate test suite"
	@echo "  make gate      run the 18-step release gate"
	@echo "  make lint      bash -n, shellcheck, bandit, semgrep"
	@echo "  make scan      repository security scan"
	@echo "  make evidence  record and verify the evidence chain"
	@echo "  make status    operational status report"
	@echo "  make export    build a hashed evidence bundle"
	@echo "  make init TARGET=/path/to/repo [PROJECT=name]"

test:
	python3 -m unittest discover -s scripts/tests -p 'test_*.py'

gate:
	bash scripts/release-gate.sh

lint:
	bash scripts/static-analysis.sh

scan:
	bash scripts/security-scan.sh

evidence:
	bash scripts/evidence-chain.sh record
	bash scripts/evidence-chain.sh verify

status:
	bash scripts/status-report.sh

export:
	bash scripts/evidence-export.sh

init:
	@test -n "$(TARGET)" || { echo "Usage: make init TARGET=/path/to/repo [PROJECT=name]"; exit 2; }
	bash scripts/init.sh $(if $(PROJECT),--project "$(PROJECT)") $(TARGET)
