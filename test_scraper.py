"""
Quick test script for the restaurant scraper
"""

from restaurant_scraper import RestaurantScraper
import config
import pandas as pd
import os

def test_scraper():
    """Test the scraper with a single location"""
    print("="*60)
    print("🧪 TESTING RESTAURANT SCRAPER")
    print("="*60)
    
    test_location = "Erode"
    print(f"\n📍 Testing with location: {test_location}")
    print(f"⚙️  Max results: {config.MAX_RESULTS_PER_LOCATION}")
    print(f"⚙️  Headless mode: {config.HEADLESS_MODE}\n")
    
    scraper = RestaurantScraper()
    
    try:
        restaurants = scraper.search_restaurants(test_location)
        
        print("\n" + "="*60)
        print("📊 TEST RESULTS")
        print("="*60)
        print(f"\nTotal restaurants found: {len(restaurants)}")
        
        if restaurants:
            print("\n📋 Sample Data (first 3 restaurants):\n")
            for i, restaurant in enumerate(restaurants[:3], 1):
                print(f"{i}. {restaurant['name']}")
                print(f"   ⭐ Rating: {restaurant['rating']} ({restaurant['reviews']} reviews)")
                print(f"   📞 Phone: {restaurant['phone']}")
                print(f"   📍 Address: {restaurant['address'][:50]}...")
                print(f"   🔗 Link: {restaurant['maps_link'][:60]}...")
                print()
            
            # Save test results
            if not os.path.exists(config.OUTPUT_DIR):
                os.makedirs(config.OUTPUT_DIR)
            
            df = pd.DataFrame(restaurants)
            test_csv = os.path.join(config.OUTPUT_DIR, "test_results.csv")
            df.to_csv(test_csv, index=False, encoding='utf-8-sig')
            print(f"💾 Test results saved to: {test_csv}")
            
            # Statistics
            with_phone = sum(1 for r in restaurants if r['phone'] != 'N/A')
            print(f"\n📊 Statistics:")
            print(f"   • Restaurants with phone numbers: {with_phone}/{len(restaurants)}")
            print(f"   • Success rate: {(with_phone/len(restaurants)*100):.1f}%")
            
            print("\n✅ Test completed successfully!")
        else:
            print("\n⚠️ No restaurants found. This might indicate an issue.")
    
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        scraper.close()
        print("\n" + "="*60)

if __name__ == "__main__":
    test_scraper()
