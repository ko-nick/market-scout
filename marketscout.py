"""
MarketScout Intelligence - Main Application Module

This is the entry point for the MarketScout CLI tool. It orchestrates the entire workflow:
1. Collects user inputs (location, industry, business description, pricing tier)
2. Initializes three specialized AI agents (Search, Analyst, Critic)
3. Runs them through a feedback loop to validate business viability
4. Outputs a final market analysis report

The application supports three execution modes via --mode flag:
- 'live': Real API calls to Google Places, Census API, and OpenRouter LLM
- 'mock': All data is hardcoded/mocked, no real API calls made
- 'dry-run': User inputs required, real data APIs called, but LLM responses mocked

Mode selection is non-interactive (passed via CLI flag), simplifying testing and automation.
"""

import re
import argparse
import os
from dotenv import load_dotenv
from agents.search_agent import SearchAgent
from agents.analyst_agent import AnalystAgent
from agents.critic_agent import CriticAgent
from rich.console import Console
from rich.prompt import Prompt
from InquirerPy import inquirer
from mock_data.mock_app_data import MOCK_USER_INPUTS
import time

console = Console()

def select_option(prompt_text, options):
    choice = inquirer.select(
        message=prompt_text,
        choices=[{"name": option.capitalize(), "value": option} for option in options],
        instruction="Use arrow keys to navigate and press Enter to select",
        default=options[0]
    ).execute()
    return choice


def validate_zip(zip_code):
    """
    Validates that a zip code is exactly 5 numeric digits.
    
    Args:
        zip_code (str): The zip code to validate
        
    Returns:
        bool: True if valid (5 digits), False otherwise
    """
    return re.match(r"^\d{5}$", zip_code) is not None

def parse_arguments():
    """
    Parses command-line arguments for the MarketScout CLI.
    
    Returns:
        argparse.Namespace: Parsed arguments including 'mode' (live/mock/dry-run) and 'verbose'
        
    The --mode flag controls which execution mode to use:
    - 'live' (default): Uses real APIs for all operations
    - 'mock': All data is mocked, no real API calls
    - 'dry-run': User provides inputs, real data APIs used, LLM calls mocked
    
    The --verbose flag enables detailed logging output.
    """
    parser = argparse.ArgumentParser(
        description="MarketScout Intelligence - Analyze market viability for your business idea"
    )
    parser.add_argument(
        "--mode",
        choices=["live", "mock", "dry-run"],
        default="live",
        help="Execution mode: 'live' (real APIs), 'mock' (all mocked), 'dry-run' (user inputs + real data APIs + mocked LLM)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging with detailed output"
    )
    return parser.parse_args()

def main():
    """
    Main application workflow orchestrator.
    
    This function:
    1. Parses command-line arguments to determine execution mode
    2. Collects user inputs for business analysis (location, industry, description, tier)
    3. Initializes all three AI agents with the selected mode
    4. Executes the Search Agent to gather market data
    5. Executes the Analyst Agent to perform gap analysis
    6. Executes the Critic Agent to validate the analysis
    7. Performs revision if Critic finds issues
    8. Outputs the final market report
    
    In mock mode, user inputs are hardcoded (no prompts). In live/dry-run, user is prompted.
    All three agents are aware of the execution mode and adjust their behavior accordingly.
    """

    # Parse command-line arguments to get execution mode
    args = parse_arguments()
    mode = args.mode
    verbose = args.verbose

    # PHASE 0: ENVIRONMENT VALIDATION
    # Check that all required API keys are available in .env file
    # This prevents cryptic errors later when agents try to make API calls
    if verbose:
        console.print("[dim]Validating API keys are present...[/dim]")
    
    # Load environment variables from .env file
    load_dotenv()
    
    # Check for required API keys
    required_keys = {
        "CENSUS_API_KEY": "US Census Bureau API key for demographic data",
        "GOOGLE_PLACES_API_KEY": "Google Places API key for competitor data", 
        "OPENROUTER_API_KEY": "OpenRouter API key for LLM analysis"
    }
    
    missing_keys = []
    for key, description in required_keys.items():
        value = os.getenv(key)
        if not value or value.strip() == "":
            missing_keys.append(f"- {key}: {description}")
    
    if missing_keys:
        console.print("\n[red]❌ Configuration Error: Missing required API keys[/red]")
        console.print("\nThe following API keys are required but not found in your .env file:")
        for key_info in missing_keys:
            console.print(f"  {key_info}")
        
        console.print("\n[bold yellow]How to fix this:[/bold yellow]")
        console.print("1. Create a .env file in the project root (if it doesn't exist)")
        console.print("2. Add the missing API keys in this format:")
        console.print("   CENSUS_API_KEY=your_census_api_key_here")
        console.print("   GOOGLE_PLACES_API_KEY=your_google_api_key_here")
        console.print("   OPENROUTER_API_KEY=your_openrouter_api_key_here")
        console.print("\n[blue]Get API keys from:[/blue]")
        console.print("- Census API: https://www.census.gov/data/developers/data-sets.html")
        console.print("- Google Places API: https://console.cloud.google.com/apis/credentials")
        console.print("- OpenRouter API: https://openrouter.ai/keys")
        
        # Exit the program with error code
        exit(1)
    
    if verbose:
        console.print("[green]✓ API keys are there.[/green]\n")

    # Display welcome message and current mode to user
    console.print("[bold cyan]Welcome to MarketScout Intelligence[/bold cyan]\n")
    console.print(f"[dim]Mode: {mode}[/dim]\n")
    if verbose:
        console.print("[dim]Verbose logging enabled[/dim]\n")

    # PHASE 1: COLLECT USER INPUTS
    if verbose:
        console.print(f"[dim]Starting Phase 1: Collecting user input[/dim]")
    # In mock mode, use hardcoded values for quick testing
    # In live/dry-run modes, prompt the user for their business details
    if mode == "mock":
        # Mock mode: Display hardcoded values without prompting
        console.print("[bold yellow]1. Location[/bold yellow]")
        zip_code = MOCK_USER_INPUTS["zip_code"]
        console.print(f"[dim](mock mode) Using zip code: {zip_code}[/dim]")
        
        console.print("\n[bold yellow]2. Industry[/bold yellow]")
        industry = MOCK_USER_INPUTS["industry"]
        console.print(f"[dim](mock mode) Using industry: {industry}[/dim]")
        
        console.print("\n[bold yellow]3. Description[/bold yellow]")
        business_desc = MOCK_USER_INPUTS["business_desc"]
        console.print(f"[dim](mock mode) Using description: {business_desc}[/dim]")
        
        console.print("\n[bold yellow]4. Market Positioning[/bold yellow]")
        tier = MOCK_USER_INPUTS["tier"]
        console.print(f"[dim](mock mode) Using tier: {tier}[/dim]")
    else:
        # Live/Dry-Run mode: Prompt user for input
        # Zip code input with validation loop - repeats until valid 5-digit number
        while True:
            zip_code = Prompt.ask("\n[bold yellow]1. Location[/bold yellow]\nEnter the zip code for your business")
            if validate_zip(zip_code):
                break
            console.print("[red]Invalid Zip Code. Please enter a 5-digit number.[/red]")

        # Industry input - free text, brief description
        industry = Prompt.ask("\n[bold yellow]2. Industry[/bold yellow]\nIn a few words, what is your business? (eg. Coffee shop)")

        # Business description input - detailed explanation of business concept
        business_desc = Prompt.ask(
            "\n[bold yellow]3. Description[/bold yellow]\nIn plain english, describe your business. Who is the target demographic? What makes it different? The more info the better",
        )

        # Pricing tier input - constrained choice from three options
        tier_options = ["value", "standard", "premium"]
        tier = select_option(
            "\n[bold yellow]4. Market Positioning[/bold yellow]\nWhere do you sit on the price/quality spectrum?",
            tier_options
        )

    # PHASE 2: INITIALIZE AI AGENTS
    # Create instances of all three agents, passing the execution mode
    # Agents will use this to determine whether to make real API calls or return mocked responses
    if verbose:
        console.print(f"[dim]Starting Phase 2: Initializing AI agents[/dim]")

    searcher = SearchAgent(mode=mode, verbose=verbose)
    analyst = AnalystAgent(mode=mode, verbose=verbose)
    critic = CriticAgent(mode=mode, verbose=verbose)
    
    # PHASE 3: DATA ACQUISITION (Search Agent)
    # The Search Agent fetches real market data from Google Places and Census APIs
    # In mock mode, it returns hardcoded sample data
    # In live/dry-run modes, it makes real API calls
    if verbose:
        console.print(f"[dim]Starting Phase 3: Data Acquisition[/dim]")
    with console.status("[bold magenta]Search-Agent is fetching data about this location...", spinner="dots"):     
        location = f"Zip Code {zip_code}" # Format location for API queries
        market_data = searcher.get_market_data(industry, location, zip_code)
        
    console.log("[green]Search Agent Task Complete.[/green] Handing data off to Analyst Agent for analysis.")

    # Attach user's business context to market data so the Analyst can use it
    # This includes the business description and pricing tier
    market_data['user_context'] = {
        "description": business_desc,
        "tier": tier
    }
    if verbose:
        console.print(f"[dim]Market data collected: {len(market_data.get('businesses', []))} competitors found[/dim]")
        
    # PHASE 4: ANALYSIS (Analyst Agent)
    # The Analyst Agent performs a gap analysis comparing the founder's vision
    # against the real market data (competition, demographics, etc.)
    # In mock/dry-run modes, returns a mocked analysis
    # In live mode, uses OpenRouter LLM to generate analysis
    if verbose:
        console.print(f"[dim]Starting Phase 4: Market Analysis[/dim]")
    with console.status("[bold magenta]Analyst-Agent is performing a gap-analysis of this idea...", spinner="dots"):
        report = analyst.analyze_viability(industry, location, market_data)
    
    # PHASE 5: VALIDATION (Critic Agent)
    # The Critic Agent reviews the Analyst's report to catch oversights or errors
    # Evaluates if the analysis accurately reflects the market data
    # Returns either "APPROVED" or constructive feedback
    if verbose:
        console.print(f"[dim]Starting Phase 5: Analysis Validation[/dim]")
    console.log("[green]Analyst Agent Task Complete.[/green] Handing results to Critic Agent.")

    with console.status("[bold magenta]Critic-Agent reviewing results against ground truth...", spinner="dots"):
        feedback = critic.review_analysis(industry, market_data, report)        
    
    # PHASE 6: REVISION (if needed)
    # If the Critic found issues with the analysis, send feedback back to Analyst
    # The Analyst revises the report based on the Critic's concerns
    if "APPROVED" not in feedback.upper():
        if verbose:
            console.print(f"[dim]Starting Phase 6: Report Revision (critic feedback: {feedback[:50]}...)[/dim]")
            console.log("[red]Critic Agent Task Complete.[/red] Critic found flaws. Sending back to Analysis Agent.")
    
        # Revision phase: Analyst re-analyzes with feedback from Critic
        with console.status("[bold magenta]AnalystAgent is revising the report...", spinner="dots"):
            report = analyst.analyze_viability(industry, location, market_data, feedback=feedback)
    
    console.log("[green]Critic Agent Task Complete.[/green] Revision finished.")
    if verbose:
        console.print(f"[dim]Final report length: {len(report)} characters[/dim]")
    
    # Display the final report to the user
    console.print(f"\n[bold green]Final market report for {industry.upper()}:[/bold green]\n{report}")

    # Save the final report as markdown in the outputs folder
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    safe_industry = re.sub(r"[^A-Za-z0-9_-]+", "_", industry).strip("_")[:50]
    safe_zip = re.sub(r"\D", "", zip_code)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    output_filename = f"{safe_industry}_{safe_zip}_{timestamp}.md"
    output_path = os.path.join(output_dir, output_filename)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(f"# MarketScout Report for {industry}\n\n")
        file.write(f"**Location**: {location}\n\n")
        file.write(f"**Pricing Tier**: {tier}\n\n")
        file.write(f"**Business Description**: {business_desc}\n\n")
        file.write("## Final Market Report\n\n")
        file.write(report)

    console.print(f"\n[bold blue]Saved report to {output_path}[/bold blue]")

if __name__ == "__main__":
    # Entry point - runs main() when script is executed directly
    main()