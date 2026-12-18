.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2010 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2010 demo
grafico:
	./bin/ara2010 grafico assets/grafico.svg
serve:
	./bin/ara2010 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2010 grafico /tmp/ara2010-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2010-grafico-check.svg
	./bin/ara2010 demo > /dev/null
	./bin/ara2010 simulate exemplo/cenario.json > /dev/null
clean:
	rm -rf target __pycache__ tools/__pycache__ bin/.ara2010-bin
