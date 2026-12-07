import functools
from utilities.screenshot import take_screenshot
from utilities.logger import get_logger

logger = get_logger()

def step(description):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):

            logger.info(f"STEP: {description}")

            result = func(self, *args, **kwargs)

            # 📸 Capture screenshot after step
            take_screenshot(self.driver, description.replace(" ", "_"))

            return result

        return wrapper
    return decorator