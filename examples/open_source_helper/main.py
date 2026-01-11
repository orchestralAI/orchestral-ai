"""
OpenSourceHelper
================
Local GitHub Assistant using Ollama
"""

import os
from orchestral import Agent, define_tool
from orchestral.llm import Ollama
from orchestral.tools import (
    ReadFileTool,
    FindFilesTool,
    FileSearchTool,
    WriteFileTool,
)
import app.server as app_server

# Workspace
BASE_DIR = "workspace"
os.makedirs(BASE_DIR, exist_ok=True)

# Custom tool
@define_tool()
def generate_pr_description(title: str, changes: str):
    return f"""
# {title}

## Summary
{changes}

## Changes Made
- {changes}

## Testing
- Manual testing

## Checklist
- [x] Style guidelines followed
- [x] Tested locally
- [x] Ready for review 🚀
"""

# Tools
tools = [
    ReadFileTool(base_directory=BASE_DIR),
    FindFilesTool(base_directory=BASE_DIR),
    FileSearchTool(base_directory=BASE_DIR),
    WriteFileTool(base_directory=BASE_DIR),
    generate_pr_description
]

# Ollama LLM (LOCAL)
llm = Ollama(
    model="mistral:7b"   # only model name needed
)

SYSTEM_PROMPT = """
You are OpenSourceHelper 🤝

Help developers:
- Understand repos
- Find contribution ideas
- Write PRs
- Explain code simply

Be friendly and supportive.
"""

agent = Agent(
    llm=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT
)

app_server.run_server(
    agent,
    host="127.0.0.1",
    port=8000,
    open_browser=True
)
