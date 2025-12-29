import time
import random
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager


# ---------------- HUMAN BEHAVIOR ----------------
class HumanBehavior:
    def __init__(self, driver):
        self.driver = driver
        self.actions = ActionChains(driver)

    def random_delay(self, a=1.5, b=4.0):
        time.sleep(random.uniform(a, b))

    def move_mouse_randomly(self):
        for _ in range(random.randint(2, 5)):
            x = random.randint(50, 300)
            y = random.randint(50, 300)
            self.actions.move_by_offset(x, y).perform()
            self.random_delay(0.3, 0.8)

    def behave_like_human(self):
        self.move_mouse_randomly()
        self.random_delay(2, 4)


# ---------------- MAIN SCRIPT ----------------
def main():
    options = Options()

    # ❌ headless mat use karo (captcha aata hai)
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")

    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
    )

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 30)

    human = HumanBehavior(driver)

    url = (
        "https://www.skyscanner.co.in/transport/flights/"
        "DEL/BOM/2025-01-25/2025-02-25/?adultsv2=1&cabinclass=economy"
    )

    print("Opening Skyscanner...")
    driver.get(url)

    human.behave_like_human()

    # CAPTCHA detect
    if "captcha" in driver.current_url.lower():
        print("❌ CAPTCHA detected — solve manually in browser")
        input("CAPTCHA solve karne ke baad ENTER dabao...")

    print("Waiting for flights...")
    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[data-testid="flight-card"]')
        )
    )

    human.behave_like_human()

    cards = driver.find_elements(By.CSS_SELECTOR, '[data-testid="flight-card"]')
    print(f"✅ Flights found: {len(cards)}\n")

    for i, card in enumerate(cards[:10], start=1):
        try:
            price = card.find_element(By.CSS_SELECTOR, '[data-testid="price"]').text
            times = card.find_elements(By.CSS_SELECTOR, '[data-testid="time"]')
            print(
                f"{i}. {times[0].text} → {times[1].text} | Price: {price}"
            )
        except:
            continue

    print("\nScraping done at:", datetime.now())
    input("\nBrowser band karne ke liye ENTER dabao...")
    driver.quit()


if __name__ == "__main__":
    main()
