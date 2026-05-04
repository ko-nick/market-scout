"""
Mock Data for AnalystAgent

Contains hardcoded sample responses used in mock/dry-run modes to simulate
market analysis without making actual LLM API calls to OpenRouter.
"""

# Mock analysis response for initial analysis (no feedback)
MOCK_ANALYSIS_RESPONSE = """
```markdown
# MOCK DATA

# MarketScout Report for Organic coffee shop

**Location**: Zip Code 97201

**Pricing Tier**: standard

**Business Description**: Organic coffee shop offering sustainably sourced, organic coffee and tea, in an intimate, cozy environment. Also offers locally baked goods for sale, and a small reading library for customers to share books and puzzles. Offers a large patio area that is heated and covered with a lush garden to be enjoyed even in rainy days.

## Final Market Report


# Venture Evaluation: Organic Coffee Shop (Zip Code 97201)

---

## 1. Pre-Flight Sanity Check

**Concept Assessment:**  
The business model is **logically sound** and **ethically aligned**. There are no fantasy elements or logical inconsistencies. The proposal for an organic coffee shop with a cozy environment, local goods, and community amenities (library, puzzles, heated patio) is grounded in reality.  

**Target Demographic Alignment:**  
The median age of 32.3 and the urban, educated population of Zip Code 97201 align well with typical coffee shop patron demographics. The median household income ($64,385) supports discretionary spending on premium coffee, though the 20.7% poverty rate suggests a need for value-conscious pricing.  

**Conclusion:**  
No fundamental flaws detected. The concept is viable and realistic.

---

## 2. Market Appetite & Opportunity

**Population & Demographics:**  
- **Population Size:** 17,508 (moderate-sized urban area with sufficient foot traffic potential).  
- **Median Age:** 32.3 (younger, tech-savvy demographic that values organic products and cafes as workspaces).  
- **Income Level:** $64,385 (adequate for standard coffee pricing, though the high poverty rate may limit the addressable market).  

**Disposable Income Ratio:**  
Assuming a standard coffee price of $4.50–$6.00, the median income supports this pricing tier. However, the 20.7% poverty rate (above the national average) suggests some customers may be price-sensitive, requiring a balance between organic premiums and affordability.  

**Key Insights:**  
- Strong demand from younger demographics for organic, ethically sourced products.  
- Mixed affordability: The median income supports the concept, but a significant portion of the population may require value-focused offerings (e.g., smaller sizes, loyalty discounts).  

---

## 3. Competitive 'Moat' Analysis

**Market Saturation:**  
The competitive landscape is **highly saturated** with established players:  
- **Top Competitors:** Coava Coffee Roasters (4.6⭐, 1,657 reviews), Case Study Coffee (4.4⭐, 1,420 reviews), and Less and More Coffee (4.8⭐, 439 reviews) dominate with strong reputations.  
- **Ratings:** All competitors have ratings ≥4.3, indicating high customer satisfaction.  
- **Differentiation Gaps:**  
  - **Organic/Sustainability Focus:** Only **Abba Coffee** explicitly highlights organic options, leaving room for differentiation.  
  - **Community Amenities:** Few competitors offer a "reading library" or puzzles, which could attract niche audiences (e.g., students, remote workers).  
  - **Patio/Garden Space:** While some competitors have outdoor seating, the heated, covered garden may be unique.  

**Moat Assessment:**  
The founder’s "magic sauce" (organic focus + community amenities) **lacks a strong moat** unless execution is exceptional. The market is a **Red Ocean** with entrenched competitors, but niche differentiation is possible.  

---

## 4. Historical Precedent & Risk Factors

**Success Case:**  
Winners in this niche typically combine **strong branding**, **consistent quality**, and **community engagement** (e.g., Coava Coffee’s focus on artisanal roasting and local partnerships).  

**Common Failure Modes:**  
- **High Competition:** 80% of coffee shops fail within 5 years due to oversaturation.  
- **Thin Margins:** Organic sourcing and local goods increase costs, compressing profit margins.  
- **Location Dependency:** Poor visibility or accessibility can doom even the best concepts.  
- **Seasonal Demand:** Portland’s rainy climate may reduce patio usage, though the heated design mitigates this.  

---

## 5. Tactical Recommendations

1. **Leverage Community Amenities:**  
   - Market the reading library and puzzles as a **unique value proposition** to attract students, remote workers, and families. Host book swaps, puzzle tournaments, or quiet coworking hours.  

2. **Partner with Local Businesses:**  
   - Source baked goods from local bakeries to reduce costs and strengthen community ties. Offer exclusive "local" blends to differentiate from competitors.  

3. **Emphasize Sustainability Storytelling:**  
   - Highlight the **organic and sustainable sourcing** as a core brand pillar. Use social media and local events to build a loyal, values-driven customer base.  

---

## 6. FINAL VIABILITY SCORE

**Score: 5/10**  

**Rationale:**  
- **Strengths:** Organic focus, community amenities, and Portland’s coffee culture align with market trends.  
- **Weaknesses:** Intense competition from established players, mixed affordability due to poverty rate, and thin margins.  
- **Opportunity:** Niche differentiation (library/patio) could carve a small but loyal customer base, but success hinges on execution and marketing.  

**Recommendation:**  
Proceed with caution. Focus on **community engagement** and **sustainability messaging** to build a loyal niche audience. Consider a smaller footprint or pop-up model to test demand before committing to a full-scale launch.
```
"""

# Mock analysis response for revision analysis (with feedback)
MOCK_REVISION_RESPONSE = "MOCK REVISION: The business concept has been re-evaluated and remains promising with adjustments to address previous concerns. Strong market fit identified. (AI call mocked)"