"""
SearchAgent Module - Market Data Collection

This module handles all data gathering for market analysis. It fetches competitive landscape
data from Google Places API and demographic data from the US Census API.

The SearchAgent is mode-aware:
- 'live' mode: Makes real API calls to Google Places and Census APIs
- 'mock' mode: Returns hardcoded sample data without any API calls
- 'dry-run' mode: Makes real API calls (same behavior as 'live')

This allows for fast testing and development without exhausting API quotas or incurring costs.
"""

import os
import json
import requests
from dotenv import load_dotenv
from mock_data.mock_search_data import MOCK_MARKET_DATA

# Load environment variables from .env file (contains API keys)
load_dotenv()

class SearchAgent:
    """
    Collects market intelligence data for a given business idea.
    
    Responsibilities:
    - Query Google Places API for competitor information (names and ratings)
    - Query US Census API for demographic data (population, median income)
    - Return combined market data dictionary
    - Handle API errors gracefully with fallback values
    
    The agent respects the execution mode and either makes real API calls or returns mocked data.
    """
    
    def __init__(self, mode="live", verbose=False):
        """
        Initialize the SearchAgent with API credentials from environment variables.
        
        Args:
            mode (str): Execution mode - 'live', 'mock', or 'dry-run'
                       Determines whether to make real API calls or return mocked data
            verbose (bool): Enable verbose logging output
        """
        self.name = "SearchAgent"
        self.mode = mode
        self.verbose = verbose
        # Load API keys from .env file
        # CENSUS_API_KEY: US Census Bureau API key for demographic data
        # GOOGLE_PLACES_API_KEY: Google Places API key for business/competitor data
        self.census_key = os.getenv("CENSUS_API_KEY")
        self.google_key = os.getenv("GOOGLE_PLACES_API_KEY")

    def get_market_data(self, industry, location, zip_code):
        """
        Main entry point for gathering market data.
        
        Args:
            industry (str): Type of business (e.g., "Pizza", "Coffee Shop")
            location (str): Human-readable location (e.g., "Zip Code 10001")
            zip_code (str): 5-digit zip code for API queries
            
        Returns:
            dict: Market data containing:
                  {
                    "businesses": [{"name": "...", "rating": 4.5}, ...],
                    "demographics": {"population": "...", "median_income": "$..."}
                  }
        
        Behavior depends on execution mode:
        - Mock: Returns hardcoded sample data immediately
        - Live/Dry-Run: Fetches real data from both Google Places and Census APIs
        """
        if self.verbose:
            print(f"[{self.name}]: Gathering intelligence for {industry} in {location}...")

        demographics = self._get_census_data(zip_code)
        
        if self.verbose:
            print(f"[{self.name}]: Fetching competitor data for '{industry}' in {location}...")
        businesses = self._get_google_places(industry, location)
        
        results = {
            "businesses": businesses,
            "demographics": demographics
        }

        if self.verbose:
            print(f"[{self.name}]: Retrieved {len(businesses)} competitors and demographic data")
            print(f"[{self.name}]: Full results data:\n{json.dumps(results, indent=2)}")

        return results
    
    def _get_google_places(self, industry, location):
        """
        Query Google Places for competitors and perform deep-data extraction
        for sentiment, pricing, and social proof analysis.
        """
        if self.mode == "mock":
            if self.verbose:
                print(f"[{self.name}]: Using mock competitor data")
            return MOCK_MARKET_DATA["businesses"]

        search_url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
        details_url = "https://maps.googleapis.com/maps/api/place/details/json"
        
        search_params = {
            "query": f"{industry} in {location}",
            "key": self.google_key
        }
        
        try:
            if self.verbose:
                print(f"[{self.name}]: Identifying top competitors...")
            
            search_response = requests.get(search_url, params=search_params)
            search_data = search_response.json()
            raw_results = search_data.get("results", [])[:10] # Limit to top 10 for latency/cost
            
            detailed_competitors = []
            
            for biz in raw_results:
                place_id = biz.get("place_id")
                
                # Step 2: Query Place Details for the "High-Signal" data
                detail_params = {
                    "place_id": place_id,
                    "fields": "name,rating,user_ratings_total,price_level,editorial_summary,types,reviews",
                    "key": self.google_key
                }
                
                detail_resp = requests.get(details_url, params=detail_params)
                b = detail_resp.json().get("result", {})
                
                # Extract a small snippet of the top 2 reviews for sentiment context
                review_snippets = [r.get("text", "")[:150] + "..." for r in b.get("reviews", [])[:2]]
                
                detailed_competitors.append({
                    "name": b.get("name"),
                    "rating": b.get("rating", "N/A"),
                    "review_count": b.get("user_ratings_total", 0),
                    "price_level": b.get("price_level", "N/A"), # 0-4 scale
                    "summary": b.get("editorial_summary", {}).get("overview", "No summary available"),
                    "categories": b.get("types", []),
                    "top_reviews_snippet": review_snippets
                })
                
                if self.verbose:
                    print(f"[{self.name}]: Fetched deep data for {b.get('name')}")

            return detailed_competitors
            
        except Exception as e:
            print(f"[{self.name}] Google API Error: {e}")
            return []

    def _get_census_data(self, zip_code):
        if self.mode == "mock":
            if self.verbose:
                print(f"[{self.name}]: Using mock census data")
            return MOCK_MARKET_DATA["demographics"]

        url = "https://api.census.gov/data/2022/acs/acs5"
        
        variables = {
            "population": "B01003_001E",
            "median_income": "B19013_001E",
            "median_age": "B01002_001E",
            "male_count": "B01001_002E",
            "female_count": "B01001_026E",
            "white_count": "B02001_002E",
            "black_count": "B02001_003E",
            "asian_count": "B02001_005E",
            "hispanic_count": "B03003_003E",
            "poverty_count": "B17001_002E",
            "avg_household_size": "B25010_001E",
            "homeowners": "B25003_002E"
        }
        
        get_vars = "NAME," + ",".join(variables.values())
        params = {"get": get_vars, "for": f"zip code tabulation area:{zip_code}", "key": self.census_key}
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            val = data[1]
            
            # Semantic processing for the Analyst
            pop = float(val[1]) if val[1] else 1
            gender_ratio = f"{(float(val[4])/pop)*100:.1f}% M / {(float(val[5])/pop)*100:.1f}% F"
            poverty_rate = f"{(float(val[10])/pop)*100:.1f}%"

            return {
                "population": val[1],
                "median_income": f"${val[2]}",
                "median_age": val[3],
                "gender_demographics": gender_ratio,
                "race_ethnicity_counts": {
                    "White": val[6], "Black": val[7], "Asian": val[8], "Hispanic": val[9]
                },
                "economic_indicators": {
                    "poverty_rate": poverty_rate,
                    "avg_household_size": val[11],
                    "homeowner_count": val[12]
                }
            }
        except Exception as e:
            print(f"[{self.name}] Census API Error: {e}")
            return {"population": "Unknown", "error": str(e)}