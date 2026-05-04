import os
import requests
from dotenv import load_dotenv

# 1. Load the key from your .env file
load_dotenv()
GOOGLE_KEY = os.getenv("GOOGLE_PLACES_API_KEY")

def test_google_places():
    if not GOOGLE_KEY:
        print("❌ ERROR: No GOOGLE_PLACES_API_KEY found in your .env file.")
        return

    # We'll use a simple 'Text Search' for coffee shops in Ballard
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {
        "query": "Coffee Shops in Ballard, Seattle",
        "key": GOOGLE_KEY
    }

    print(f"Connecting to Google Places API...")
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        status = data.get("status")
        
        if status == "OK":
            print("✅ SUCCESS! Your API key is working perfectly.")
            # Print the first result to verify data quality
            first_biz = data["results"][0]
            print(f"Found: {first_biz['name']} | Rating: {first_biz.get('rating')}")
        else:
            print(f"❌ API ERROR: {status}")
            print(f"Message: {data.get('error_message', 'No message provided.')}")
            
            if status == "REQUEST_DENIED":
                print("\nTip: Make sure 'Places API' is ENABLED in your Google Cloud Library.")
            elif status == "OVER_QUERY_LIMIT":
                print("\nTip: This usually means billing isn't linked to the project yet.")

    except Exception as e:
        print(f"❌ CONNECTION ERROR: {e}")

if __name__ == "__main__":
    test_google_places()