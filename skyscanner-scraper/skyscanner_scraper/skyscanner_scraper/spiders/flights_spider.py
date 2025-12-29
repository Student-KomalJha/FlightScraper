import scrapy 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

from datetime import datetime
import time 
from ..items import FlightItem

# Update spider code:
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


class SkyscannerSpider(scrapy.Spider):
    name = 'skyscanner_flights'
    allowed_domains = ['skyscanner.co.in']
    
    def __init__(self, origin='DEL', destination='BOM',
                 departure_date='202125', return_date='252125',
                 *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.origin = origin
        self.destination = destination
        self.departure_date = departure_date
        self.return_date = return_date
        
        
        # Build the search URL
        self.start_urls = [
            f'https://www.skyscanner.co.in/transport/flights/{origin}/{destination}/'
            f'{departure_date}/{return_date}/?adultsv2=1&cabinclass=economy&'
            f'childrenv2=&inboundaltsenabled=false&outboundaltsenabled=false&'
            f'preferdirects=false&ref=home&rtn=1'
        ]

        # Setup Selenium WebDriver
        self.setup_selenium()

    def setup_selenium(self):
        '''Configure Selenium WebDriver'''
        chrome_options = Options()
        chrome_options.add_argument('--headless')      # Run in background
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        # Use realistic headers
        chrome_options.add_argument('user-agent=Mozilla/5.0...')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')

        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 20)
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)                

    def parse(self, response):
        '''Main parsing method'''    
        self.logger.info(f'Scraping URL: {response.url}')

        try:
            # Load page with Selenium 
            self.driver.get(response.url)

            # wait for result to load
            self.logger.info('Waiting for flight results to load...')
            time.sleep(10)  # Initial wait for page load
            
            # try to close any popups
            self.close_popups()

            # wait for flight cards to appear
            try:
                self.wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, '[data-testid="flight-card"]')
                    )
                )
            except:
                self.logger.warning('Flight card not found with primary selector')    

            # Scroll to load more results
            self.scroll_page()

            # Extract Flight Data
            flights = self.extract_flights()

            for flight in flights:
                yield flight
                
        except Exception as e:
            self.logger.error(f'Error parsing: {str(e)}')
                
        finally:
            self.driver.quit()   

    def close_popups(self):
        '''Close any popups or cookie banners'''  
        try:
            # Try common close button selectors
            close_buttons = [
                '[aria-label="Close"]',
                '.BpkButtonBase_bpk-button__close',
                'button[title="Close"]'
            ]     
            for selector in close_buttons:
                try:
                    button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    button.click()
                    time.sleep(1)
                except:
                    pass
        except:
            pass   

    def scroll_page(self):
        '''Scroll page to load more results'''               
        last_height = self.driver.execute_script(
            "return document.body.scrollHeight"
        )  

        for _ in range(3):      # scroll 3 times
            self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight)"
            )
            time.sleep(3)

            new_height = self.driver.execute_script(
                "return document.body.scrollHeight"
            )
            if new_height == last_height:
                break
            last_height = new_height
                
    def extract_flights(self):
        '''Extract flight information from the page'''         
        flights = []

        try:
            # Find all flight cards
            flight_cards = self.driver.find_elements(
                By.CSS_SELECTOR, '[data-testid="flight-card"]'
            )
            self.logger.info(f'Found {len(flight_cards)} flight cards')

            for idx, card in enumerate(flight_cards[:20]):   # Limit to first 20
                try:
                    flight_item = FlightItem()

                    #  Extract airline    
                    try:
                        airline = card.find_element(
                            By.CSS_SELECTOR, '[data-testid="carrier-logo"]'
                        ).get_attribute('alt')
                        flight_item['airline'] = airline
                    except:
                        flight_item['airline'] = 'N/A'
                            
                    # Extract times
                    try:
                        times = card.find_elements(
                            By.CSS_SELECTOR, '[data-testid="time"]'
                        )        
                        if len(times) >= 2:
                            flight_item['departure_time'] = times[0].text
                            flight_item['arrival_time'] = times[1].text
                    except:
                        flight_item['departure_time'] = 'N/A'        
                        flight_item['arrival_time'] = 'N/A'               

                    # Extract Duration
                    try:
                        duration = card.find_element(
                            By.CSS_SELECTOR, '[data-testid="duration"]'
                        )   
                        flight_item['duration'] = duration.text
                    except:    
                        flight_item['duration'] = 'N/A'

                    # Extract stops
                    try:
                        stops = card.find_element(
                            By.CSS_SELECTOR, '[data-testid="stops"]'
                        )     
                        flight_item['stops'] = stops.text
                    except:    
                        flight_item['stops'] = 'N/A'

                    # Extract price
                    try:
                        price = card.find_element(
                            By.CSS_SELECTOR, '[data-testid="price"]'
                        )     
                        flight_item['price'] = price.text
                        flight_item['currency'] = 'INR'
                    except:
                        flight_item['price'] = 'N/A'    
                        flight_item['currency'] = 'INR'

                    # Add search parameters
                    flight_item['origin'] = self.origin
                    flight_item['destination'] = self.destination
                    flight_item['departure_date'] = self.departure_date
                    flight_item['return_date'] = self.return_date
                        
                    # Add metadata
                    flight_item['scraped_at'] = datetime.now().isoformat()    
                    flight_item['url'] = self.driver.current_url
                    flight_item['flight_number'] = f'{idx + 1}'

                    flights.append(flight_item)

                except Exception as e:
                    self.logger.error(
                        f'Error extracting flight {idx}: {str(e)}'
                    )
                    continue

        except Exception as e:
            self.logger.error(f'Error finding flight cards: {str(e)}')

        return flights
        


# import time
# import random
# from datetime import datetime

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from webdriver_manager.chrome import ChromeDriverManager


# class SkyscannerBot:

#     def __init__(self, origin, destination, depart, ret):
#         self.url = (
#             f"https://www.skyscanner.co.in/transport/flights/"
#             f"{origin}/{destination}/{depart}/{ret}/"
#         )

#         chrome_options = Options()
#         chrome_options.add_argument("--disable-blink-features=AutomationControlled")
#         chrome_options.add_argument(
#             "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
#         )

#         service = Service(ChromeDriverManager().install())
#         self.driver = webdriver.Chrome(service=service, options=chrome_options)
#         self.wait = WebDriverWait(self.driver, 25)

#     # 👤 human like delay
#     def human_sleep(self, a=1.5, b=3.5):
#         time.sleep(random.uniform(a, b))

#     def open_site(self):
#         self.driver.get(self.url)
#         self.human_sleep(6, 9)

#     def scroll_like_human(self):
#         for _ in range(4):
#             self.driver.execute_script(
#                 "window.scrollBy(0, document.body.scrollHeight/3);"
#             )
#             self.human_sleep()

#     def close_popups(self):
#         try:
#             self.driver.find_element(By.CSS_SELECTOR, '[aria-label="Close"]').click()
#             self.human_sleep()
#         except:
#             pass

#     def extract_flights(self):
#         flights = []

#         cards = self.wait.until(
#             EC.presence_of_all_elements_located(
#                 (By.CSS_SELECTOR, '[data-testid="flight-card"]')
#             )
#         )

#         print(f"✅ Found {len(cards)} flights")

#         for card in cards[:15]:
#             data = {}

#             try:
#                 data["airline"] = card.find_element(
#                     By.CSS_SELECTOR, '[data-testid="carrier-logo"]'
#                 ).get_attribute("alt")
#             except:
#                 data["airline"] = "N/A"

#             try:
#                 times = card.find_elements(By.CSS_SELECTOR, '[data-testid="time"]')
#                 data["departure"] = times[0].text
#                 data["arrival"] = times[1].text
#             except:
#                 data["departure"] = data["arrival"] = "N/A"

#             try:
#                 data["price"] = card.find_element(
#                     By.CSS_SELECTOR, '[data-testid="price"]'
#                 ).text
#             except:
#                 data["price"] = "N/A"

#             data["scraped_at"] = datetime.now().isoformat()
#             flights.append(data)

#         return flights

#     def run(self):
#         self.open_site()
#         self.close_popups()
#         self.scroll_like_human()

#         flights = self.extract_flights()

#         for f in flights:
#             print(f)

#         self.driver.quit()


# if __name__ == "__main__":
#     bot = SkyscannerBot(
#         origin="DEL",
#         destination="BOM",
#         depart="2025-02-10",
#         ret="2025-02-15"
#     )
#     bot.run()


