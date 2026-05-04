"""
AnalystAgent Module - Market Viability Analysis

This module analyzes a business idea against real market data. It performs a gap analysis
between a founder's vision (description + pricing tier) and empirical market data
(competitor ratings, demographics).

The AnalystAgent is mode-aware:
- 'live' mode: Uses OpenRouter LLM to generate intelligent market analysis
- 'mock' mode: Returns hardcoded mock analysis without calling the LLM
- 'dry-run' mode: Returns mocked analysis (same as mock)

This supports two workflows:
1. Initial analysis: Gap analysis between vision and ground truth
2. Revision analysis: Re-evaluation based on Critic Agent feedback
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from mock_data.mock_analyst_data import MOCK_ANALYSIS_RESPONSE, MOCK_REVISION_RESPONSE

# Load environment variables from .env file (contains API keys)
load_dotenv()

class AnalystAgent:
    """
    Analyzes business viability by comparing founder vision against market reality.
    
    Responsibilities:
    - Perform gap analysis between the founder's business description and market data
    - Evaluate whether pricing tier matches local demographics
    - Generate viability assessments and scores
    - Support revision workflows when Critic Agent provides feedback
    
    Uses OpenRouter API to access a free LLM model for analysis in live mode.
    """
    
    def __init__(self, mode="live", verbose=False):
        """
        Initialize the AnalystAgent with LLM access.
        
        Args:
            mode (str): Execution mode - 'live', 'mock', or 'dry-run'
                       Determines whether to use real LLM or return mocked responses
            verbose (bool): Enable verbose logging output
        """
        self.name = "AnalystAgent"
        self.mode = mode
        self.verbose = verbose
        
        # Initialize OpenAI client configured to use OpenRouter API
        # OpenRouter provides access to various LLMs through a unified interface
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",  # OpenRouter API endpoint
            api_key=os.getenv("OPENROUTER_API_KEY"),  # Authentication from .env
        )

    def analyze_viability(self, industry, location, market_data, feedback=None):
        """
        Analyze business viability given market data.
        
        Args:
            industry (str): Type of business (e.g., "Pizza")
            location (str): Geographic location (e.g., "Zip Code 10001")
            market_data (dict): Market data from SearchAgent containing:
                               - businesses: list of competitors with ratings
                               - demographics: population information
                               - user_context: founder's description and pricing tier
            feedback (str, optional): Critic Agent feedback for revision workflow
                                     If provided, this is a REVISION request, not initial analysis
            
        Returns:
            str: Market viability assessment (typically 2-3 sentences with score)
                 In mock/dry-run: Returns predetermined mock response
                 In live: Returns LLM-generated analysis
        
        Two workflows are supported:
        1. Initial analysis (feedback=None): Compares founder vision to market data
        2. Revision (feedback provided): Re-analyzes considering Critic's concerns
        """
        # Extract founder's business description and pricing tier from market data
        # These are added to market_data in marketscout.py
        user_context = market_data.get('user_context', {})
        description = user_context.get('description', 'N/A')
        tier = user_context.get('tier', 'standard')

        is_revision = bool(feedback)

        if feedback:
            # REVISION WORKFLOW
            # The Critic found issues with the previous analysis.
            if self.verbose:
                print(f"[{self.name}]: Performing revision analysis based on critic feedback")
            system_msg = "You are a Principal Market Strategist refining a report based on critical audit feedback."
            user_msg = f"""
            REVISION REQUIRED.
            
            The Critic found flaws in your previous analysis:
            "{feedback}"
            
            Please re-evaluate the Founder's Vision against the Ground Truth and provide a corrected report.
            
            Founder's Vision: {description} ({tier} pricing)
            Ground Truth Data: {market_data['demographics']} and competitors {market_data['businesses']}
            """
        else:
            # INITIAL ANALYSIS WORKFLOW
            if self.verbose:
                print(f"[{self.name}]: Performing initial gap analysis")
            system_msg = """
            You are a Principal Venture Strategist and Market Analyst. Your goal is to determine if a business idea is a 'High-Signal Opportunity' or a 'Logical Failure.'

            ### YOUR OPERATIONAL FRAMEWORK:
            1. THE SANITY CHECK (Pre-Flight): Before analyzing data, you must evaluate the basic logic of the business. Flag 'Fantasy Concepts' (e.g., selling unicorns) or 'Ethical/Logical Mismatches' (e.g., chainsaws for children). This can be nuanced - a novel or ambitious idea can actually be an advantage, so should not be dismissed immediately, however, ideas that are clearly fantasies or ethical/logical mismatches should be flagged.
            2. ECONOMIC GRAVITY: Compare the 'Pricing Tier' against the local 'Median Household Income.' If they are mismatched, identify the 'Affordability Gap.'
            3. DEMOGRAPHIC ANALYSIS: You are being provided a rich data set about the population in that location, including population size, median age, male/female count, race breakdown, poverty count, average household size, and homeowner count. Take all of this into consideration, and analyze how the spending habits or the population match with the business idea. 
            4. COMPETITIVE SATURATION: You are also provided a rich data set of potential similar businesses in the area from Google Places, including things like their name, user rating, review count, prince level, summary, categories, and a snippet of their top reviews. Use this info to do a thorough analysis of competitive saturation. Evaluate if the market is 'Red Ocean' (saturated) or 'Blue Ocean' (underserved).
            5. HISTORICAL PRECEDENCE: Use your knowledge of business history to identify common reasons for failure in this specific niche (e.g., high inventory costs, low margins).

            ### TONE & FORMAT:
            - Be intellectually honest and data-driven. 
            - Use professional, executive-level Markdown.
            - If an idea is absurd, you must state it clearly in the 'Pre-Flight Check' section.
            """
            user_msg = f"""
            ### VENTURE EVALUATION REQUEST: {industry.upper()}
            **Proposed Location:** {location}

            #### FOUNDER'S INPUT
            - **The 'Magic Sauce':** {description}
            - **Target Positioning:** {tier}
            - **Industry:** {industry}

            #### RAW MARKET DATA
            - **Demographic Profile:** {market_data['demographics']}
            - **Local Competitors:** {market_data['businesses']}

            ---

            ### REQUIRED ANALYSIS SECTIONS:

            ## 1. Pre-Flight Sanity Check
            Identify any fundamental logical or ethical flaws in the business model. Is the concept grounded in reality? Is the target demographic appropriate for the product? If there are red flags here, the score should be a 0 or 1.

            ## 2. Market Appetite & Opportunity
            Evaluate the demand. Does the population size, demographic, male/female ratio, income level, and other info provided about {location} actually support a new entrant in the {industry} space? Analyze the 'Disposable Income Ratio' for the {tier} pricing tier.

            ## 3. Competitive 'Moat' Analysis
            Look at the existing competitors, and the provided info about them. Based on the founder's 'Magic Sauce' description, does this business have a 'Moat' (a unique advantage), or will it be crushed by established players?

            ## 4. Historical Precedent & Risk Factors
            - **Success Case:** Briefly mention what a 'Winner' in this niche looks like.
            - **Common Failure Modes:** Why do 80% of businesses like this fail? (e.g., seasonal demand, high customer acquisition costs, or location-dependency).

            ## 5. Tactical Recommendations
            Provide three actionable 'Pivots' or 'Strategic Focus Areas' to improve the odds of success.

            ## 6. FINAL VIABILITY SCORE
            Provide a score from 1-10.
            - **0-3:** Conceptually flawed or severely mismatched to the market.
            - **4-6:** Average opportunity; requires significant differentiation.
            - **7-10:** High-Signal opportunity with clear Product-Market Fit.

            IMPORTANT: Be conservative in your scoring. Running a small business is hard. Let's be pragmatic and truthful.

            """
        return self._run_analysis_model(system_msg, user_msg, is_revision)

    def _run_analysis_model(self, system_msg, user_msg, is_revision=False):
        """
        Execute the analysis model, returning mocked output for non-live modes.
        """
        if self.mode in ["mock", "dry-run"]:
            response = MOCK_REVISION_RESPONSE if is_revision else MOCK_ANALYSIS_RESPONSE
            if self.verbose:
                mode_label = "revision" if is_revision else "initial"
                print(f"[{self.name}]: Using mock {mode_label} analysis response")
            return response

        if self.verbose:
            print(f"[{self.name}]: Calling OpenRouter LLM API...")
        completion = self.client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg}
            ]
        )
        response = completion.choices[0].message.content
        if self.verbose:
            print(f"[{self.name}]: Received LLM response ({len(response)} characters)")
            print("\n" + "="*50)
            print(response)
            print("="*50 + "\n")
        return response
