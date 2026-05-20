import logging
import time
from functools import wraps

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

class ElementNotFoundException(Exception): pass
class TimeoutException(Exception): pass
class InvalidCredentialsException(Exception): pass

def retry_on_failure(retries=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except (ElementNotFoundException, TimeoutException, FileNotFoundError) as e:
                    logging.warning(f"Attempt {attempt + 1} failed: {str(e)}. Retrying...")
                    time.sleep(delay)
            logging.error(f"Function {func.__name__} failed after {retries} attempts.")
            logging.info("[SCREENSHOT CAPTURE] Taking failure snapshot saved to outputs/error.png")
            raise Exception("Framework execution stopped: Retries exhausted.")
        return wrapper
    return decorator
