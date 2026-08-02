import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
#from tavily import TavilyClient
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field

load_dotenv()

class Source(BaseModel):
    """Schema for a source used by the agent"""
    url: str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for the agent response"""
    answer: str = Field(description="The answer from the agent to the query")
    sources: List[Source] = Field(default_factory = list, description="The list of sources used to generate the answerby the agent")

# For seraching over internet
# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet.
#     Args:
#         query: The query to search for
#     Returns:
#         The search result
#     """
#     print(f'Searching for {query}')
#     return tavily.search(query)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
#tools = [search]
tools = [TavilySearch()]
agent = create_agent(
    model = llm,
    tools = tools,
    response_format = AgentResponse
)

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("GOOGLE_API_KEY"))

    #result = agent.invoke({'messages': HumanMessage(content="What is the weather in Tokyo?")})
    result = agent.invoke({'messages': HumanMessage(content="Search for 3 job postings for an AI Engineer using LangChain in the Bay are on linkedin and list their details.")})
    print(result)

if __name__ == "__main__":
    main()
