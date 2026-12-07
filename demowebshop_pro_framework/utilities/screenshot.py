import os
from datetime import datetime

def take_screenshot(driver, step_name):
    folder = "reports/screenshots"
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    file_name = f"{step_name}_{timestamp}.png".replace(" ", "_")
    driver.save_screenshot(f"{folder}/{file_name}")