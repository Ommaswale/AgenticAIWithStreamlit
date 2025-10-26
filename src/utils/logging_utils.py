import functools
import logging

def trace(func):
    """
    Decorator to log entry and exit of functions.
    """
    logger = logging.getLogger(func.__module__)

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Entering %s", func.__qualname__)
        result = func(*args, **kwargs)
        logger.debug("Exiting %s", func.__qualname__)
        return result
    
    return wrapper