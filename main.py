"""
Main application for restaurant scraping agent
"""

import os
import sys
import pandas as pd
import json
from datetime import datetime
from restaurant_scraper import RestaurantScraper
import config


def create_output_directory():
    """Create output directory if it doesn't exist"""
    if not os.path.exists(config.OUTPUT_DIR):
        os.makedirs(config.OUTPUT_DIR)
        print(f"📁 Created output directory: {config.OUTPUT_DIR}")


def save_to_csv(restaurants, filename):
    """
    Save restaurant data to CSV file
    
    Args:
        restaurants (list): List of restaurant dictionaries
        filename (str): Output filename
    """
    if not restaurants:
        print("⚠️ No data to save")
        return
    
    df = pd.DataFrame(restaurants)
    filepath = os.path.join(config.OUTPUT_DIR, filename)
    df.to_csv(filepath, index=False, encoding='utf-8-sig')
    print(f"💾 Saved {len(restaurants)} restaurants to {filepath}")


def save_to_json(restaurants, filename):
    """
    Save restaurant data to JSON file
    
    Args:
        restaurants (list): List of restaurant dictionaries
        filename (str): Output filename
    """
    if not restaurants:
        print("⚠️ No data to save")
        return
    
    filepath = os.path.join(config.OUTPUT_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(restaurants, f, indent=2, ensure_ascii=False)
    print(f"💾 Saved {len(restaurants)} restaurants to {filepath}")


def print_summary(restaurants):
    """
    Print summary of scraped data
    
    Args:
        restaurants (list): List of restaurant dictionaries
    """
    print("\n" + "="*60)
    print("📊 SCRAPING SUMMARY")
    print("="*60)
    
    if not restaurants:
        print("No restaurants found")
        return
    
    # Group by location
    locations = {}
    for restaurant in restaurants:
        loc = restaurant['location']
        if loc not in locations:
            locations[loc] = []
        locations[loc].append(restaurant)
    
    print(f"\nTotal Restaurants: {len(restaurants)}")
    print(f"Locations Searched: {len(locations)}")
    print("\nBreakdown by Location:")
    for loc, rests in locations.items():
        print(f"  • {loc}: {len(rests)} restaurants")
    
    # Count restaurants with phone numbers
    with_phone = sum(1 for r in restaurants if r['phone'] != 'N/A')
    print(f"\nRestaurants with Phone Numbers: {with_phone}/{len(restaurants)}")
    
    print("="*60 + "\n")


def main():
    """Main function to run the restaurant scraping agent"""
    print("="*60)
    print("🍽️  RESTAURANT SCRAPING AGENT")
    print("="*60)
    
    # Get locations from user
    print("\nEnter locations to search for restaurants.")
    print("You can enter multiple locations separated by commas.")
    print("Example: Erode, Coimbatore, Chennai\n")
    
    locations_input = input("Enter locations: ").strip()
    
    if not locations_input:
        print("❌ No locations provided. Exiting...")
        return
    
    # Parse locations
    locations = [loc.strip() for loc in locations_input.split(',') if loc.strip()]
    
    if not locations:
        print("❌ No valid locations provided. Exiting...")
        return
    
    print(f"\n📍 Will search for restaurants in: {', '.join(locations)}")
    print(f"⚙️  Max results per location: {config.MAX_RESULTS_PER_LOCATION}")
    print(f"⚙️  Headless mode: {config.HEADLESS_MODE}\n")
    
    # Create output directory
    create_output_directory()
    
    # Initialize scraper
    scraper = RestaurantScraper()
    all_restaurants = []
    
    try:
        # Scrape each location
        for location in locations:
            restaurants = scraper.search_restaurants(location)
            all_restaurants.extend(restaurants)
        
        # Print summary
        print_summary(all_restaurants)
        
        # Save results
        if all_restaurants:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_filename = f"restaurants_{timestamp}.csv"
            json_filename = f"restaurants_{timestamp}.json"
            
            save_to_csv(all_restaurants, csv_filename)
            save_to_json(all_restaurants, json_filename)
            
            print("✅ Scraping completed successfully!")
        else:
            print("⚠️ No restaurants found in any location")
    
    except KeyboardInterrupt:
        print("\n\n⚠️ Scraping interrupted by user")
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
    finally:
        # Close the browser
        scraper.close()


if __name__ == "__main__":
    main()
