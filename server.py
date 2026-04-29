from mcp.server.fastmcp import FastMCP
from skeptic import SkepticAgent
import os

# Create an MCP server
mcp = FastMCP("Local Skeptic")

@mcp.tool()
def challenge_agent(task: str, persona: str = "A rigorous technical auditor."):
    """
    Invokes the Local Skeptic agent to perform a task or audit.
    
    Args:
        task: The specific task or audit to perform.
        persona: The persona the skeptic should adopt.
    """
    agent = SkepticAgent()
    result = agent.run(task, persona_key=persona)
    return result

if __name__ == "__main__":
    mcp.run()
