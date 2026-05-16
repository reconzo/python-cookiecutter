import {{cookiecutter.project_slug}}
import logging
import logging.config
import yaml

# Logging set up
with open("logging-config.yaml") as f:
    config = yaml.safe_load(f.read())
    logging.config.dictConfig(config)

logger = logging.getLogger(__name__)

logger.info("Hello from {{cookiecutter.project_name}}")

logger.info({{cookiecutter.project_slug}}.__version__)
