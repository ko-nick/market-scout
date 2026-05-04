# MarketScout CLI

MarketScout CLI is a lightweight multi-agent business viability analysis tool for local markets. It collects a business concept and location, pulls market intelligence, runs an analyst-style gap analysis, validates the results, and saves a polished Markdown report.

## What It Does

MarketScout helps founders and operators quickly evaluate whether a new local business idea is likely to succeed in a specific zip code.

The workflow includes:

- Collecting business inputs (zip code, industry, description, pricing tier)
- Gathering market data from Google Places and the US Census API
- Performing analysis with an LLM-backed Analyst agent
- Validating the analysis with a Critic agent
- Saving the final report to `outputs/`

This project is built as a modular multi-agent system with separate responsibilities for market research, analysis, and validation.

## Value Proposition

MarketScout is useful for:

- early-stage founders validating location fit
- market researchers sizing local demand
- operators checking whether pricing and positioning match local demographics
- developers who want a reusable, mode-aware CLI for testing and prototyping

It supports real API powered insights as well as mock and dry-run modes for fast local development.

## Prerequisites

- Python 3.13+ installed (managed via `.python-version`)
- `uv` package manager installed
- A working terminal/shell
- API keys for:
  - `CENSUS_API_KEY` (US Census API)
  - `GOOGLE_PLACES_API_KEY` (Google Places API)
  - `OPENROUTER_API_KEY` (OpenRouter LLM)

## Setup

1. Clone the repository:

```bash
git clone <your-repo-url>
cd marketscout-cli
```

2. Install dependencies and create virtual environment:

```bash
uv sync
```

3. Create a `.env` file in the project root with the required API keys:

```env
CENSUS_API_KEY=your_census_api_key_here
GOOGLE_PLACES_API_KEY=your_google_places_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

4. Confirm the keys are correct and available in `.env`.

## Usage

Run the main application:

```bash
uv run python3 marketscout.py
```

## Modes and Flags

The CLI supports the following execution modes and flags:

- `--mode live`
  - Uses real API calls for Google Places, Census, and OpenRouter
- `--mode mock`
  - Uses hardcoded mock data instead of live API results
  - Useful for fast testing and demos
- `--mode dry-run`
  - Uses real Google Places and Census API calls
  - Uses mocked LLM responses for analysis and validation
- `--verbose`
  - Prints detailed debug and progress output to the console

## Project Structure

- `marketscout.py` — main orchestrator and CLI entry point
- `agents/` — agent modules for search, analysis, and critique
- `mock_data/` — centralized mock responses and sample market data
- `sample_reports/` — example Markdown reports showing output format
- `outputs/` — generated report files (gitignored)
- `pyproject.toml` — project configuration and dependencies (uv)
- `uv.lock` — locked dependency versions (uv)
- `tests/` — API connectivity tests

## Reports

Generated reports are saved to the `outputs/` folder as Markdown files.

For ready-made examples, review the `sample_reports/` directory. Those files show the exact report layout and content style that MarketScout produces.

## Notes

- The `outputs/` directory is ignored by git so generated reports are not committed.
- Sample output files in `sample_reports/` are useful for validating formatting and report structure.
- If you are publishing the project, make sure your `.env` file is never checked in.

## Running Tests

There are lightweight connectivity tests in `tests/`:

```bash
python3 tests/test_google_connection.py
python3 tests/test_census_connection.py
```

## License

This project is released under the [MIT License](LICENSE).
