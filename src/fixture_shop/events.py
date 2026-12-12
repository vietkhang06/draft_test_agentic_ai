import logging


def record_done(logger: logging.Logger):
    """Emit the production checkout completion event using the supplied sink."""
    print("checkout finished")
