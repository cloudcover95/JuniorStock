# path: Makefile
.PHONY: install test lint clean build phase-check

install:
	pip install --upgrade pip
	pip install -e .[dev]

lint:
	ruff check src/ tests/
	ruff format --check src/ tests/

test:
	pytest tests/ -v --tb=short

# Insert src first so the root juniorstock/ shim does not shadow the package.
phase-check:
	python -c "import sys; sys.path.insert(0, 'src'); from juniorstock.checks.phase_check import main; raise SystemExit(main())"

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +

build: clean
	pip install build
	python3 -m build
