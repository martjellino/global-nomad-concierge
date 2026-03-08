import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain import hub
from tools import tools

load_dotenv()

def get_agent_executor():
    # Use the modern ChatOpenAI model which supports tool calling natively
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7)
    
    # Pull the modern tool-calling-agent prompt
    prompt = hub.pull("hwchase17/openai-tools-agent")
    
    # Create the modern tool-calling agent
    agent = create_tool_calling_agent(llm, tools, prompt)
    
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True,
        handle_parsing_errors=True
    )
    
    return agent_executor
