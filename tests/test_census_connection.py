import os
import requests
from dotenv import load_dotenv

# 1. Load the key from your .env file
load_dotenv()
CENSUS_KEY = os.getenv("CENSUS_API_KEY")

def test_census_api():
    if not CENSUS_KEY:
        print("❌ ERROR: No CENSUS_API_KEY found in your .env file.")
        return

    # We'll test with the classic 90210
    zip_code = "90210"
    url = "https://api.census.gov/data/2022/acs/acs5"
    params = {
        "get": "NAME,B01003_001E,B19013_001E",
        "for": f"zip code tabulation area:{zip_code}",
        "key": CENSUS_KEY
    }

    print(f"Connecting to US Census API for zip code {zip_code}...")

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        # Census API returns data as array of arrays
        # First row is headers, second row is data
        if len(data) >= 2:
            headers = data[0]
            values = data[1]

            print("✅ SUCCESS! Your Census API key is working perfectly.")
            print(f"Location: {values[0]}")
            print(f"Population: {values[1]}")
            print(f"Median Income: {values[2]}")
        else:
            print("❌ API ERROR: Unexpected response format")
            print(f"Response: {data}")

    except requests.exceptions.HTTPError as e:
        if response.status_code == 400:
            print("❌ API ERROR: Bad request - check your API key or parameters")
        elif response.status_code == 401:
            print("❌ API ERROR: Unauthorized - invalid API key")
        elif response.status_code == 403:
            print("❌ API ERROR: Forbidden - API key may not have proper permissions")
        else:
            print(f"❌ HTTP ERROR: {response.status_code}")
        print(f"Message: {response.text}")

    except Exception as e:
        print(f"❌ CONNECTION ERROR: {e}")

if __name__ == "__main__":
    test_census_api()