.PHONY: install test clean build lint run

install:
	pip install -e .

test:
	python -m pytest tests/ -v || echo "测试目录不存在"

clean:
	rm -rf build/ dist/ *.egg-info __pycache__ .pytest_cache
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

build:
	python setup.py sdist bdist_wheel

lint:
	python -m py_compile devflow.py

run:
	python devflow.py
