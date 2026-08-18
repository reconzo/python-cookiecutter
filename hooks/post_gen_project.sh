#! /usr/bin/bash
hg init
pdm add python-json-logger pyyaml
pdm add --dev zuban pytest pytest-cov ruff
pdm install
