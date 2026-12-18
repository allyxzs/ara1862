.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1862 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1862 demo
grafico:
	./bin/ara1862 grafico assets/grafico.svg
serve:
	./bin/ara1862 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1862 grafico /tmp/ara1862-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1862-grafico-check.svg
	./bin/ara1862 demo > /dev/null
	./bin/ara1862 atlas exemplo/routes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
