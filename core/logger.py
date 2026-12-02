import logging


def get_logger(name: str) -> logging.Logger:
    # handlers are configured by pytest (see log_file settings in pytest.ini)
    return logging.getLogger(f"qa.{name}")
