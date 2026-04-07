# Project 4: MCP Web API

A Python-based web application that leverages Model Context Protocol (MCP) servers to provide intelligent stock market queries and web search capabilities using AI agents.

## Overview

This project integrates multiple services to create an AI-powered stock market information system:
- **MCP Servers**: Brave Search and Polygon stock market data
- **AI Agents**: Claude-based agents that can answer stock market questions
- **APIs**: Polygon REST API for real-time and EOD stock prices

## Features

- 🔍 **Web Search**: Brave Search integration for latest news and information
- 📈 **Stock Price Tracking**: Real-time and EOD stock prices via Polygon API
- 🤖 **AI Agents**: Intelligent agents that answer stock market questions
- 📊 **Market Data**: Historical and current market data retrieval
- 🔄 **MCP Integration**: Multiple MCP servers for extended functionality

## Project Structure

```
Project_4_MCP_WEB_API/
├── Src/
│   └── index.py              # Main application entry point
├── market.py                 # Stock price functions using Polygon API
├── market_server.py          # MCP server for market data
├── database.py               # Database operations for market data
├── pyproject.toml            # Project dependencies and configuration
├── .env                      # Environment variables (not in repo)
└── README.md                 # This file
```

## Prerequisites

- Python 3.12 or higher
- API Keys:
  - `BRAVE_API_KEY`: Get from https://brave.com/search-api/
  - `POLYGON_API_KEY`: Get from https://polygon.io/
- `uv` package manager (for running MCP servers)

## Installation

1. **Clone or navigate to the project:**
   ```bash
   cd Project_4_MCP_WEB_API
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -e .
   ```

4. **Configure environment variables:**
   Create a `.env` file in the project root:
   ```env
   BRAVE_API_KEY=your_brave_api_key
   POLYGON_API_KEY=your_polygon_api_key
   POLYGON_PLAN=free  # or 'paid' or 'realtime'
   ```

## Usage

Run the main application:
```bash
python Src/index.py
```

### What It Does

The script:
1. Connects to Brave Search MCP server for web search capabilities
2. Fetches previous close data for stocks (e.g., UHN, UNH)
3. Runs an AI agent to answer stock market questions
4. Connects to market_server.py for additional market data
5. Returns formatted results using Rich Markdown

## API Keys Setup

### Brave Search API
- Visit https://brave.com/search-api/
- Sign up for a free account
- Generate and copy your API key
- Add to `.env` as `BRAVE_API_KEY`

### Polygon.io API
- Visit https://polygon.io/
- Create an account
- Choose plan: Free (EOD data), Paid (15-min delay), or Realtime
- Generate and copy your API key
- Add to `.env` as `POLYGON_API_KEY`
- Set `POLYGON_PLAN` accordingly

## Configuration

### Polygon Plan Options

- **free**: End-of-day (EOD) historical data only
- **paid**: 15-minute delayed market data
- **realtime**: Real-time market data (premium plan)

Updates `POLYGON_PLAN` in `.env` to use different data frequency.

## Troubleshooting

### ModuleNotFoundError: No module named 'market'
The `sys.path.insert()` at the top of `Src/index.py` adds the parent directory to Python's path so the script can import modules from the root directory.

### Stock Price Returns 0.0
- Verify the ticker symbol is valid (e.g., "UNH" not "UHN")
- Check that `POLYGON_API_KEY` is correctly set in `.env`
- Ensure market is open (EOD data won't update during market hours in the free plan)

### MCP Server Won't Start
- Ensure `uv` is installed: `pip install uv`
- Verify `npx` is available (requires Node.js)
- Check that API keys are set in environment variables

## Future Enhancements

- Web API endpoint exposure (Flask/FastAPI)
- Real-time WebSocket updates
- Caching layer for performance
- Multiple agent types for different queries
- Database integration for historical analysis

## License

Private project

## Contact

For questions or issues, please check the code comments and error messages for debugging information.
