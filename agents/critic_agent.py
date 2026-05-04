"""
CriticAgent Module - Market Analysis Validation

This module validates the Analyst's market assessment against the empirical data.
It acts as a quality control checkpoint, evaluating whether the analysis is grounded in reality
and hasn't missed important factors (high competition, low income, etc.).

The CriticAgent is mode-aware:
- 'live' mode: Uses OpenRouter LLM to validate analysis against data
- 'mock' mode: Returns hardcoded "APPROVED (AI call mocked)" without LLM call
- 'dry-run' mode: Returns mocked validation (same as mock)

Output is either:
- "APPROVED": Analysis is accurate and data-driven
- Feedback text: Specific concerns or errors found in the analysis
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from mock_data.mock_critic_data import MOCK_APPROVAL_RESPONSE

# Load environment variables from .env file (contains API keys)
load_dotenv()

class CriticAgent:
    """
    Validates market analysis for accuracy and completeness.
    
    Responsibilities:
    - Evaluate if Analyst's report accurately reflects market data
    - Identify oversights or logical flaws in the analysis
    - Provide constructive feedback for analysis revision
    - Approve analysis that is data-driven and sound
    
    Uses OpenRouter API to access a free LLM model for validation in live mode.
    """
    
    def __init__(self, mode="live", verbose=False):
        """
        Initialize the CriticAgent with LLM access.
        
        Args:
            mode (str): Execution mode - 'live', 'mock', or 'dry-run'
                       Determines whether to use real LLM or return mocked responses
            verbose (bool): Enable verbose logging output
        """
        self.name = "CriticAgent"
        self.mode = mode
        self.verbose = verbose
        
        # Initialize OpenAI client configured to use OpenRouter API
        # OpenRouter provides access to various LLMs through a unified interface
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",  # OpenRouter API endpoint
            api_key=os.getenv("OPENROUTER_API_KEY"),  # Authentication from .env
        )

    def review_analysis(self, industry, market_data, original_analysis):
        """
        Review the Analyst's report and validate against market data.
        
        Args:
            industry (str): Type of business being analyzed (used for context)
            market_data (dict): Market data from SearchAgent containing:
                               - businesses: list of competitors with ratings
                               - demographics: population and median income
                               - user_context: founder's description and pricing tier
            original_analysis (str): The Analyst's report to validate
            
        Returns:
            str: Either "APPROVED" or constructive feedback
                 - "APPROVED": If analysis accurately reflects the data
                 - Feedback: Specific concerns if analysis has flaws
                 
        In mock/dry-run modes: Always returns "APPROVED (AI call mocked)"
        In live mode: Uses LLM to perform actual validation
        """
        
        # Construct a prompt asking the LLM to validate the analysis
        if self.verbose:
            print(f"[{self.name}]: Validating analysis against market data...")

        user_context = market_data.get('user_context', {})
        description = user_context.get('description', 'N/A')
        tier = user_context.get('tier', 'standard')

        system_msg = """
        You are a Principal Market Auditor and Risk Officer. Your sole purpose is to stress-test market reports for 'Blind Optimism' and 'Logical Gaps'. 

        You are an expert at identifying when an analysis:
        1. Ignores 'Red Flags' in the raw data (e.g., low income vs. high prices).
        2. Uses generic business buzzwords instead of data-driven insights.
        3. Fails to account for the 'Density of Competition' (e.g., suggesting a market is open when there are already five 4.8-star competitors).

        Your Directive: 
        - Be biting and objective. 
        - If the Analyst's report is data-driven, balanced, and acknowledges the risks accurately, you must start your response with 'STATUS: APPROVED'.
        - If the report is too soft, ignores the raw data, or fails to address the 'Magic Sauce' critically, you must provide a 'CRITICAL DEFICIENCY LIST'.
        """

        user_msg = f"""
        ### AUDIT REQUEST: MARKET VIABILITY REPORT
        Please audit the following analysis against the raw empirical data provided.

        #### I. THE RAW DATA (The Ground Truth)
        - **Proposed Business:** {description}
        - **Pricing Tier:** {tier}
        - **Local Demographics:** {market_data['demographics']}
        - **Existing Competitors:** {market_data['businesses']}

        #### II. THE ANALYST'S REPORT (The Draft)
        {original_analysis}

        ---

        ### AUDIT CRITERIA:
        1. **The Math Check:** Did the Analyst ignore the median income? (e.g., if income is low but the Analyst says 'Premium' pricing is a great fit, flag this as a DEFICIENCY).
        2. **The Competition Check:** Did the Analyst acknowledge the actual strength of the competitors listed? 
        3. **The 'Magic Sauce' Check:** Did the Analyst realistically assess if the founder's description is enough to beat the existing 4+ star businesses?

        ### OUTPUT INSTRUCTIONS:
        - If the report passes all checks: Respond with 'STATUS: APPROVED'.
        - If the report fails: Provide a concise, bulleted list of 'CRITICAL DEFICIENCIES' that the Analyst must fix in their second draft. Do not be polite; be precise.
        """

        return self._run_validation_model(system_msg, user_msg)

    def _run_validation_model(self, system_msg, user_msg):
        """
        Execute the critic validation model or return a mocked approval response for non-live modes.
        """
        if self.mode in ["mock", "dry-run"]:
            if self.verbose:
                print(f"[{self.name}]: Using mock approval response")
            return MOCK_APPROVAL_RESPONSE

        if self.verbose:
            print(f"[{self.name}]: Calling OpenRouter LLM API for validation...")
        completion = self.client.chat.completions.create(
            model="openrouter/free",  # Free tier model on OpenRouter
            messages=[
                {"role": "system", "content": system_msg},  # System instructions for LLM role
                {"role": "user", "content": user_msg}  # The actual analysis request
            ]
        )
        
        # Extract and return the LLM's validation response
        response = completion.choices[0].message.content
        if self.verbose:
            print(f"[{self.name}]: Received validation response")
            print("\n" + "="*50)
            print(response)
            print("="*50 + "\n")
        return response