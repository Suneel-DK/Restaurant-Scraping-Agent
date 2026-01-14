"""
Configuration settings for the restaurant scraping agent
"""

# Browser settings
HEADLESS_MODE = True  # Set to False to see browser in action
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# Scraping settings
DELAY_BETWEEN_REQUESTS = 2  # seconds
SCROLL_PAUSE_TIME = 1.5  # seconds
MAX_RESULTS_PER_LOCATION = 100  # Maximum number of restaurants to scrape per location

# Output settings
OUTPUT_DIR = "output"
CSV_FILENAME = "restaurants.csv"
JSON_FILENAME = "restaurants.json"

# Timeout settings
PAGE_LOAD_TIMEOUT = 30  # seconds
ELEMENT_WAIT_TIMEOUT = 10  # seconds
