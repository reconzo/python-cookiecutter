#! /usr/bin/bash
hg init
pdm add python-json-logger pyyaml
pdm add --dev mypy pytest pytest-cov ruff python-lsp-server python-lsp-ruff
pdm install
