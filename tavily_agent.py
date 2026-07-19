import os

from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient

tavily = TavilyClient()

##custom tool
@tool
def search(query:str)->str:
    """
    This tool searches your query
    Args:
    query - this is the thing you search for
    Returns:
    returns your search result
    """
    print(f"Searching for {query}")
    return tavily.search(query = query)



def main():
    print('___start___')
    llm = ChatOpenAI(model = 'gpt-4o-mini',
    temperature = 0.3,
    max_tokens = 100)
    tools = [search]
    tools2 = [TavilySearch()]
    agent = create_agent(model = llm,
    tools = tools)
    ##tavily's own func
    agent2 = create_agent(model = llm,
    tools = tools2)
    response = agent.invoke({"messages": [HumanMessage(content = 'what is the weather like in hyderabad india')]})
    response2 = agent2.invoke({"messages": [HumanMessage(content = 'what is the weather like in hyderabad india')]})
    print(response['messages'][-1].content)
    print(response2['messages'][-1].content)


if __name__ == "__main__":
    main()