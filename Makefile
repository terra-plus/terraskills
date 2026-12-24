.PHONY: help check evals-triggers evals evals-git

RUNS ?= 3
JOBS ?= 4
MODEL ?= sonnet
EVAL = claude plugin eval . --scaffold --no-publish --runs $(RUNS) -j $(JOBS) --model $(MODEL)

help:            ## show the commands
	@grep -hE '^[a-z-]+: .*##' $(MAKEFILE_LIST) | sed 's/:.*##/\t/'

check:           ## what CI runs; no model calls
	python3 scripts/check.py

evals-triggers:  ## does the right skill start? calls a model on your account
	python3 scripts/build-trigger-cases.py
	cd plugins/terraskills && $(EVAL) --eval-dir build/triggers --ablation none

evals:           ## results with and without the plugin; calls a model on your account
	cd plugins/terraskills && $(EVAL) --judge-model sonnet --ablation with-without --allow-tools Bash Write Edit

evals-git:       ## the same, for the cases that need git; calls a model on your account
	python3 scripts/run-git-evals.py --runs $(RUNS) --jobs $(JOBS) --model $(MODEL)
