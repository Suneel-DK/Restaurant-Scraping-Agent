# Restaurant Scraping Agent 🍽️

A Python-based web scraping tool that extracts restaurant information from Google Maps for specified locations.

## Features

- 🔍 Search restaurants by location (city, area, etc.)
- 📊 Extract comprehensive restaurant data:
  - Restaurant name
  - Google Maps link
  - Number of reviews
  - Rating
  - Contact number
  - Address
- 💾 Export results to CSV and JSON formats
- 🚀 Automated browser interaction using Selenium
- ⚙️ Configurable settings (headless mode, max results, delays)

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Chrome Browser Required:**
   - Make sure Google Chrome is installed on your system
   - ChromeDriver will be automatically downloaded by webdriver-manager

## Usage

### Basic Usage

Run the main script:
```bash
python main.py
```

You'll be prompted to enter locations:
```
Enter locations: Erode, Coimbatore, Chennai
```

The scraper will:
1. Search for restaurants in each location
2. Extract restaurant details
3. Save results to `output/` directory

### Output Files

Results are saved with timestamps:
- `output/restaurants_YYYYMMDD_HHMMSS.csv` - CSV format
- `output/restaurants_YYYYMMDD_HHMMSS.json` - JSON format

### Sample Output

**CSV Format:**
```csv
location,name,rating,reviews,phone,address,maps_link
Erode,Hotel Sree Annapoorna,4.3,2456,+91-424-2234567,"123 Main Road, Erode",https://maps.google.com/...
Coimbatore,Hari Bhavanam,4.5,5678,+91-422-2345678,"456 Cross Cut Road, Coimbatore",https://maps.google.com/...
```

## Configuration

Edit `config.py` to customize settings:

```python
# Browser settings
HEADLESS_MODE = True  # Set to False to see browser in action

# Scraping settings
MAX_RESULTS_PER_LOCATION = 20  # Number of restaurants per location
DELAY_BETWEEN_REQUESTS = 2  # Delay in seconds

# Output settings
OUTPUT_DIR = "output"
```

## Configuration Options

| Setting | Default | Description |
|---------|---------|-------------|
| `HEADLESS_MODE` | `True` | Run browser in background (no GUI) |
| `MAX_RESULTS_PER_LOCATION` | `20` | Maximum restaurants to scrape per location |
| `DELAY_BETWEEN_REQUESTS` | `2` | Seconds to wait between requests |
| `SCROLL_PAUSE_TIME` | `1.5` | Seconds to wait while scrolling |
| `PAGE_LOAD_TIMEOUT` | `30` | Maximum seconds to wait for page load |

## Troubleshooting

### Chrome Driver Issues
- **Error:** "ChromeDriver not found"
- **Solution:** The script automatically downloads ChromeDriver. Ensure you have internet connection on first run.

### No Results Found
- **Issue:** Location returns 0 restaurants
- **Solutions:**
  - Check spelling of location name
  - Try more specific location (e.g., "Erode, Tamil Nadu" instead of just "Erode")
  - Increase `PAGE_LOAD_TIMEOUT` in config.py

### Timeout Errors
- **Issue:** Script times out while loading
- **Solutions:**
  - Increase timeout values in `config.py`
  - Check your internet connection
  - Disable headless mode to see what's happening: `HEADLESS_MODE = False`

### Missing Phone Numbers
- **Issue:** Many restaurants show "N/A" for phone
- **Explanation:** Not all Google Maps listings include phone numbers. This is normal.

### Rate Limiting
- **Issue:** Google blocks requests
- **Solutions:**
  - Increase `DELAY_BETWEEN_REQUESTS` in config.py
  - Reduce `MAX_RESULTS_PER_LOCATION`
  - Run scraping in smaller batches

## Best Practices

1. **Respect Rate Limits:** Don't scrape too aggressively
2. **Use Delays:** Keep reasonable delays between requests
3. **Small Batches:** Scrape a few locations at a time
4. **Verify Data:** Always verify critical data manually
5. **Legal Compliance:** Ensure your use complies with Google's Terms of Service

## Example Use Cases

### Single Location
```
Enter locations: Erode
```

### Multiple Locations
```
Enter locations: Erode, Coimbatore, Salem, Chennai
```

### Specific Areas
```
Enter locations: Gandhipuram Coimbatore, RS Puram Coimbatore
```

## Project Structure

```
BUSINESS SCRAPING/
├── main.py                 # Main application entry point
├── restaurant_scraper.py   # Core scraping logic
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── output/               # Generated output files (created automatically)
    ├── restaurants_*.csv
    └── restaurants_*.json
```

## Technical Details

- **Language:** Python 3.7+
- **Web Automation:** Selenium WebDriver
- **Browser:** Google Chrome (automated)
- **Data Processing:** Pandas
- **HTML Parsing:** BeautifulSoup4

## Limitations

- Requires active internet connection
- Dependent on Google Maps HTML structure (may break if Google updates their site)
- Phone numbers may not be available for all restaurants
- Subject to Google's rate limiting and anti-bot measures

## Future Enhancements

- [ ] Add support for other search engines (Yelp, TripAdvisor)
- [ ] Implement proxy rotation for large-scale scraping
- [ ] Add filtering options (rating, price range, cuisine type)
- [ ] Create GUI interface
- [ ] Add data validation and cleaning
- [ ] Implement caching to avoid re-scraping

## License

This project is for educational purposes. Please ensure your usage complies with Google's Terms of Service and applicable laws.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review configuration settings in `config.py`
3. Set `HEADLESS_MODE = False` to debug visually

---

**Happy Scraping! 🍽️**
