"""
Restaurant Scraper Module
Scrapes restaurant information from Google Maps
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import config


class RestaurantScraper:
    """Scraper class for extracting restaurant data from Google Maps"""
    
    def __init__(self):
        """Initialize the scraper with Chrome WebDriver"""
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Set up Chrome WebDriver with appropriate options"""
        chrome_options = Options()
        
        if config.HEADLESS_MODE:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument(f"user-agent={config.USER_AGENT}")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
    
    def search_restaurants(self, location):
        """
        Search for restaurants in a given location
        
        Args:
            location (str): Location to search for restaurants
            
        Returns:
            list: List of restaurant dictionaries
        """
        print(f"\n🔍 Searching for restaurants in {location}...")
        
        search_query = f"restaurants in {location}"
        search_url = f"https://www.google.com/maps/search/{search_query.replace(' ', '+')}"
        
        try:
            self.driver.get(search_url)
            time.sleep(config.DELAY_BETWEEN_REQUESTS)
            
            # Wait for results to load
            WebDriverWait(self.driver, config.ELEMENT_WAIT_TIMEOUT).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']"))
            )
            
            # Scroll to load more results
            self._scroll_results()
            
            # Extract restaurant data
            restaurants = self._extract_restaurant_data(location)
            
            print(f"✅ Found {len(restaurants)} restaurants in {location}")
            return restaurants
            
        except TimeoutException:
            print(f"⚠️ Timeout while loading results for {location}")
            return []
        except Exception as e:
            print(f"❌ Error searching for restaurants in {location}: {str(e)}")
            return []
    
    def _scroll_results(self):
        """Scroll through the results panel to load more restaurants"""
        try:
            # Find the scrollable results panel
            scrollable_div = self.driver.find_element(By.CSS_SELECTOR, "div[role='feed']")
            
            last_height = self.driver.execute_script("return arguments[0].scrollHeight", scrollable_div)
            scroll_attempts = 0
            max_scrolls = config.MAX_RESULTS_PER_LOCATION // 5  # Approximately 5 results per scroll
            
            while scroll_attempts < max_scrolls:
                # Scroll down
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scrollable_div)
                time.sleep(config.SCROLL_PAUSE_TIME)
                
                # Calculate new scroll height
                new_height = self.driver.execute_script("return arguments[0].scrollHeight", scrollable_div)
                
                if new_height == last_height:
                    break
                    
                last_height = new_height
                scroll_attempts += 1
                
        except Exception as e:
            print(f"⚠️ Error while scrolling: {str(e)}")
    
    def _extract_restaurant_data(self, location):
        """
        Extract restaurant information from the current page
        
        Args:
            location (str): Location being searched
            
        Returns:
            list: List of restaurant dictionaries
        """
        restaurants = []
        
        try:
            # Find all restaurant elements
            result_elements = self.driver.find_elements(By.CSS_SELECTOR, "div[role='feed'] > div > div[jsaction]")
            
            count = 0
            for element in result_elements:
                if count >= config.MAX_RESULTS_PER_LOCATION:
                    break
                
                try:
                    restaurant_data = self._extract_single_restaurant(element, location)
                    if restaurant_data:
                        restaurants.append(restaurant_data)
                        count += 1
                except Exception as e:
                    continue
            
        except Exception as e:
            print(f"⚠️ Error extracting restaurant data: {str(e)}")
        
        return restaurants
    
    def _extract_single_restaurant(self, element, location):
        """
        Extract data from a single restaurant element
        
        Args:
            element: Selenium WebElement
            location (str): Location being searched
            
        Returns:
            dict: Restaurant data or None
        """
        try:
            # Extract restaurant name
            name_element = element.find_element(By.CSS_SELECTOR, "div.fontHeadlineSmall")
            name = name_element.text.strip()
            
            if not name:
                return None
            
            # Click to get more details
            element.click()
            time.sleep(1)
            
            # Extract rating and reviews
            rating = "N/A"
            reviews = "0"
            try:
                rating_element = self.driver.find_element(By.CSS_SELECTOR, "div.fontDisplayLarge")
                rating = rating_element.text.strip()
                
                reviews_element = self.driver.find_element(By.CSS_SELECTOR, "div.fontBodyMedium > span > span > span")
                reviews_text = reviews_element.text.strip()
                # Extract number from text like "(1,234)"
                reviews_match = re.search(r'[\d,]+', reviews_text)
                if reviews_match:
                    reviews = reviews_match.group().replace(',', '')
            except NoSuchElementException:
                pass
            
            # Extract phone number
            phone = "N/A"
            try:
                phone_buttons = self.driver.find_elements(By.CSS_SELECTOR, "button[data-item-id^='phone']")
                if phone_buttons:
                    phone_text = phone_buttons[0].get_attribute("data-item-id")
                    if phone_text:
                        phone = phone_text.replace("phone:tel:", "")
                
                # Alternative method
                if phone == "N/A":
                    phone_elements = self.driver.find_elements(By.CSS_SELECTOR, "button[data-tooltip*='phone' i]")
                    for elem in phone_elements:
                        aria_label = elem.get_attribute("aria-label")
                        if aria_label and "phone" in aria_label.lower():
                            # Extract phone from aria-label
                            phone_match = re.search(r'[\d\s\-\+\(\)]+', aria_label)
                            if phone_match:
                                phone = phone_match.group().strip()
                                break
            except Exception:
                pass
            
            # Extract address
            address = "N/A"
            try:
                address_button = self.driver.find_element(By.CSS_SELECTOR, "button[data-item-id^='address']")
                address = address_button.get_attribute("aria-label").replace("Address: ", "")
            except NoSuchElementException:
                pass
            
            # Get Google Maps link
            maps_link = self.driver.current_url
            
            restaurant_info = {
                "location": location,
                "name": name,
                "rating": rating,
                "reviews": reviews,
                "phone": phone,
                "address": address,
                "maps_link": maps_link
            }
            
            print(f"  📍 {name} - ⭐ {rating} ({reviews} reviews)")
            
            return restaurant_info
            
        except Exception as e:
            return None
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            print("\n🔒 Browser closed")
