"""
Mock Data for CriticAgent

Contains hardcoded sample responses used in mock/dry-run modes to simulate
analysis validation without making actual LLM API calls to OpenRouter.
"""

# Mock approval response for analysis validation
MOCK_APPROVAL_RESPONSE = """
STATUS: APPROVED  
The report passes the initial compliance test, but significant gaps remain.  

- **Critical Deficiencies:**  
  - Ignores median income in pricing decisions (fundamental misalignment).  
  - Relies on vague "aspirational positioning" rather than concrete growth models.  
  - Fails to quantify the "Density of Competition" (e.g., no mention of market saturation risks).  

Proceed with caution and demand more rigorous validation.
"""