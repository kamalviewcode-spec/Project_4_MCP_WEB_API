import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio
import asyncio
from IPython.display import Markdown, display
from datetime import datetime
from polygon import RESTClient
from market import get_share_price
from rich.markdown import Markdown as RichMarkdown
from rich.console import Console

load_dotenv(override=True)

async def main():
    console = Console()

    # Brave Search API key is required to use the Brave Search tool. You can get one for free at https://brave.com/search-api/
    
    env = {"BRAVE_API_KEY": os.getenv("BRAVE_API_KEY")}
    params = {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-brave-search"], "env": env}

    async with MCPServerStdio(params=params, client_session_timeout_seconds=30) as server:
        mcp_tools = await server.list_tools()
      #  console.print(RichMarkdown(str(mcp_tools)))

    instructions = "You are able to search the web for information and briefly summarize the takeaways."
    request = f"Please research the latest news on UHN stock price and briefly summarize its outlook. \
    For context, the current date is {datetime.now().strftime('%Y-%m-%d')}"
    model = "gpt-4o-mini"

    # async with MCPServerStdio(params=params, client_session_timeout_seconds=30) as mcp_server:
    #     agent = Agent(name="agent", instructions=instructions, model=model, mcp_servers=[mcp_server])
    #     with trace("conversation"):
    #         result = await Runner.run(agent, request)
    #     console.print(RichMarkdown(result.final_output))    

    # Polygon API key is required to use the Polygon tool. You can get one for free at https://polygon.io/

    polygon_api_key = os.getenv("POLYGON_API_KEY")
    if not polygon_api_key:
        print("POLYGON_API_KEY is not set")

    
    client = RESTClient(polygon_api_key)
    client.get_previous_close_agg("UHN")[0]

    
    #print(get_share_price("UNH"))

    # for i in range(1000):
    #     print("First " + str(i) + " :" + str(get_share_price("UNH")))
    # print("Second :" + str(get_share_price("UNH")))

    # params = {"command": "uv", "args": ["run", "market_server.py"]}
    # async with MCPServerStdio(params=params, client_session_timeout_seconds=60) as server:
    #     mcp_tools = await server.list_tools()

    # instructions = "You answer questions about the stock market."
    # request = "What's the share price of UHN(UnitedHealth Group)?"
    # model = "gpt-4.1-mini"

    # async with MCPServerStdio(params=params, client_session_timeout_seconds=60) as mcp_server:
    #     agent = Agent(name="agent", instructions=instructions, model=model, mcp_servers=[mcp_server])
    #     with trace("conversation"):
    #         result = await Runner.run(agent, request)
    #     console.print(RichMarkdown(result.final_output))
      

    params = {"command": "uvx",
          "args": ["--from", "git+https://github.com/polygon-io/mcp_polygon@v0.1.0", "mcp_polygon"],
          "env": {"POLYGON_API_KEY": polygon_api_key}
          }
    
    async with MCPServerStdio(params=params, client_session_timeout_seconds=60) as server:
        mcp_tools = await server.list_tools()
    
    instructions = "You answer questions about the stock market."
    request = "What's the current share price of UNH (UnitedHealth Group)? "
    model = "gpt-4.1-mini"

    async with MCPServerStdio(params=params, client_session_timeout_seconds=60) as mcp_server:
        agent = Agent(name="agent", instructions=instructions, model=model, mcp_servers=[mcp_server])
        with trace("conversation"):
            result = await Runner.run(agent, request)
        console.print(RichMarkdown(result.final_output))
   

    polygon_plan = os.getenv("POLYGON_PLAN")
    is_paid_polygon = polygon_plan == "paid"
    is_realtime_polygon = polygon_plan == "realtime"

    if is_paid_polygon:
        print("You've chosen to subscribe to the paid Polygon plan, so the code will look at prices on a 15 min delay")
    elif is_realtime_polygon:
        print("Wowzer - you've chosen to subscribe to the realtime Polygon plan, so the code will look at realtime prices")
    else:
        print("According to your .env file, you've chosen to subscribe to the free Polygon plan, so the code will look at EOD prices")


if __name__ == "__main__":
    asyncio.run(main())