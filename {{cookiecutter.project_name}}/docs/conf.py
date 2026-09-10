# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import sys
import time
from pathlib import Path

app_path = Path(__file__).absolute().parents[1]
print("APP_PATH:", app_path)
sys.path.insert(0, str(app_path))

project ={{cookiecutter.project_slug}}

author = "{{cookiecutter.author}}" 
copyright = time.strftime("%Y") + {{cookiecutter.author}}
version = "{{cookiecutter.project_version}}"
release = version
# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
]

templates_path = ["_templates"]
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "alabaster"
html_static_path = ["_static"]
