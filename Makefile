# path: Makefile
.PHONY: install test lint clean build phase-check self-check check

install:
	pip install --upgrade pip
	pip install -e .[dev]

lint:
	ruff check src/ tests/
	ruff format --check src/ tests/

test:
	pytest tests/ -v --tb=short

phase-check:
	python -c "import sys; sys.path.insert(0, 'src'); from juniorstock.checks.phase_check import main; raise SystemExit(main())"

self-check:
	python -c "import sys; sys.path.insert(0, 'src'); from juniorstock.checks.self_check import main; raise SystemExit(main())"

check: phase-check self-check

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +

build: clean
	pip install build
	python3 -m build
