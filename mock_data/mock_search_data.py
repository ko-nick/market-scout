"""
Mock Data for SearchAgent

Contains hardcoded sample data used in mock mode to simulate market research
without making actual API calls to Google Places or Census APIs.
"""

# Mock market data returned by SearchAgent in mock mode
MOCK_MARKET_DATA = {
  "businesses": [
    {
      "name": "Honey Latte Cafe",
      "rating": 4.4,
      "review_count": 374,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "restaurant",
        "store"
      ],
      "top_reviews_snippet": [
        "The lattes were perfectly textured, flavorful, espresso forward, and just subtly sweet. I loved the Cinnamon Toast Crunch  latte.\n\nThe barista had tast...",
        "Coughing up my hidden gem. We are OHSU students, picky with our study spots. Honey is a 10/10! Inside is super spacious, big desks, ample charging. Op..."
      ]
    },
    {
      "name": "Wild Rose Coffee",
      "rating": 4.7,
      "review_count": 193,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "This is my new favorite coffee shop. Friendly staff, lots of comfy chairs - and even a rack of second hand jackets, tshirts, sweaters and pants to bro...",
        "Let me share why Wild Rose Coffee leads the pack in runnings for greatest Cafe in Portland.\n\nFirst, the digs. This shop hasall the charming personali..."
      ]
    },
    {
      "name": "Roseline Coffee Cafe & Roastery",
      "rating": 4.8,
      "review_count": 170,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "The espresso is excellent without being overpowering or bitter. I chose my drink \u201cfor here\u201d to enjoy the cozy environment. This spot is tucked away on...",
        "Whenever I come to Portland I always make it a priority to stop be Roseline. Their drinks and the ambiance is top tier. I love getting my drinks in ho..."
      ]
    },
    {
      "name": "Less and more coffee",
      "rating": 4.8,
      "review_count": 439,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "This was the best coffee I\u2019ve ever had in my life. I came to Oregon in August and have not been able to stop thinking about the tiramisu latte ever si...",
        "Fun coffee spot right on the bricks!  Tiny, glass-walled converted transit shelter featuring retro transit infographics. The MAX trains will bustle by..."
      ]
    },
    {
      "name": "Cornell Farm Cafe",
      "rating": 4.3,
      "review_count": 1047,
      "price_level": 2,
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "meal_takeaway",
        "point_of_interest",
        "restaurant",
        "store"
      ],
      "top_reviews_snippet": [
        "Went on a Thursday at 11am. Waited over an hour to be seated. Went with a group of 7. The young man taking our orders was nice enough but wasn't the b...",
        "Ok place to enjoy some brunch if you are willing to wait in line. Although during our visit - we lucked out and got seated within 5 minutes. Food was ..."
      ]
    },
    {
      "name": "Portland Lux Coffee",
      "rating": 4.7,
      "review_count": 310,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "We had dinner and desserts here with my sisters and mom today, and it was such a beautiful experience. The atmosphere was warm and inviting, the food ...",
        "Wow just wow. Good atmosphere with a little dark. But really really yummy on both of the food and the desserts. Will be back to try more!..."
      ]
    },
    {
      "name": "Mudd Works Cafe",
      "rating": 4.9,
      "review_count": 37,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "A Perfectly \"Portland\" Coffee Break!\n\u200bOn our way to Beaverton, we stopped into Mudd Works for a quick cup and fell inlove with the vibe. It is incred...",
        "I was in the area and this spot popped up with great reviews, so I decided to stop by and I\u2019m so glad I did! The staff was super friendly and welcomin..."
      ]
    },
    {
      "name": "Coava Coffee Roasters",
      "rating": 4.6,
      "review_count": 1657,
      "price_level": 1,
      "summary": "A variety of quality coffee beverages & light bites are served at this industrial-chic space.",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "I spent the better part of a Saturday afternoon in a work call here. No one bothered me and I had good connectivity. The WiFiwas free and tables were...",
        "The milk foam was incredibly fine and silky, really good.\nThe shop has a spacious interior, and they carry a wide variety ofbagged coffee beans.\nThis..."
      ]
    },
    {
      "name": "Case Study Coffee Roasters",
      "rating": 4.4,
      "review_count": 1420,
      "price_level": 2,
      "summary": "Relaxed coffee shop for house-roasted, seasonal coffee blends made with varied brewing methods.",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "The coffee shop is big inside with some counter seats and tables by the window and wall. I feel they didn't put enough seats in the shop for large gro...",
        "I've wanted to visit this coffee shop for a long time and I finally made it happen yesterday. The atmosphere was good. There were a lot of outlets and..."
      ]
    },
    {
      "name": "Abba Coffee Roasters",
      "rating": 4.7,
      "review_count": 244,
      "price_level": "N/A",
      "summary": "No summary available",
      "categories": [
        "cafe",
        "establishment",
        "food",
        "point_of_interest",
        "store"
      ],
      "top_reviews_snippet": [
        "I ordered an iced pistachio latte with whole milk, it was lightly sweet and delicious with great pistachio flavor. The espresso has a wonderful smooth...",
        "Their black sesame latte has kept me coming back for years. Hot or iced, always a good choice. Friendly service, inviting space. Definitely a favorite..."
      ]
    }
  ],
  "demographics": {
    "population": "17508",
    "median_income": "$64385",
    "median_age": "32.3",
    "gender_demographics": "50.1% M / 49.9% F",
    "race_ethnicity_counts": {
      "White": "12688",
      "Black": "544",
      "Asian": "2148",
      "Hispanic": "1397"
    },
    "economic_indicators": {
      "poverty_rate": "20.7%",
      "avg_household_size": "1.65",
      "homeowner_count": "2732"
    }
  }
}