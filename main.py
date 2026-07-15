import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
#from tavily import TavilyClient
from langchain_tavily import TavilySearch


load_dotenv()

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
    tools = tools
)

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("GOOGLE_API_KEY"))

    #result = agent.invoke({'messages': HumanMessage(content="What is the weather in Tokyo?")})
    result = agent.invoke({'messages': HumanMessage(content="Search for 3 job postings for an AI Engineer using LangChain in the Bay are on linkedin and list their details.")})
    print(result)

if __name__ == "__main__":
    main()
