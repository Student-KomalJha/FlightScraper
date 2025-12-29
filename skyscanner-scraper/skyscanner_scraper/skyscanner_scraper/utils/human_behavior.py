import random
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By


class HumanBehavior:
    def __init__(self, driver):
        self.driver = driver

    def behave_like_human(self):
        """
        Random human-like behavior to reduce bot detection
        """
        actions = ActionChains(self.driver)

        # Random mouse movement
        x_offset = random.randint(50, 300)
        y_offset = random.randint(50, 300)
        actions.move_by_offset(x_offset, y_offset).perform()

        # Random scroll
        scroll_height = random.randint(200, 800)
        self.driver.execute_script(
            f"window.scrollBy(0, {scroll_height});"
        )

        # Random delay
        time.sleep(random.uniform(2, 5))

    def random_sleep(self, a=2, b=5):
        time.sleep(random.uniform(a, b))
