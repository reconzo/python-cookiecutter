import subprocess

# Running a bunch of bash commands through subprocess
# hg init
# pdm add python-json-logger pyyaml
# pdm add --dev zuban pytest pytest-cov ruff sphinx sphinx-autobuild
# pdm install
# direnv allow .

author = "{{cookiecutter.author}}"
project_name = "{{cookiecutter.project_name}}"
version = "{{cookiecutter.project_version}}"

subprocess.run(["hg", "init"])
subprocess.run(
    [
        "pdm",
        "add",
        "python-json-logger",
        "pyyaml",
    ]
)
subprocess.run(
    [
        "pdm",
        "add",
        "--dev",
        "zuban",
        "pytest",
        "pytest-cov",
        "ruff",
        "sphinx",
        "sphinx-autobuild",
    ]
)
subprocess.run(
    [
        "pdm",
        "install",
    ]
)

subprocess.run(
    [
        "direnv",
        "allow",
        ".",
    ]
)

subprocess.run(
    [
        "pdm",
        "run",
        "sphinx-quickstart",
        "docs",
        "--no-sep",
        "--makefile",
        "--no-batchfile",
        "-p",
        project_name,
        "-a",
        author,
        "-v",
        version,
        "-r",
        version,
        "-l",
        "en",
    ]
)
