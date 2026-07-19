import os
from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient


class Source(BaseModel):
    url: str = Field(description = 'Url of the sources')

class AgentResponse(BaseModel):
    answer:str = Field(description = 'agents answers')
    sources: List[Source] = Field(description = 'list of source urls')


def main():
    print('___start___')
    llm = ChatOpenAI(model = 'gpt-4o-mini', temperature = 0.3)
    tools = [TavilySearch()]
    agent = create_agent(model = llm,
    tools = tools,
    response_format = AgentResponse)
    response = agent.invoke({"messages": [HumanMessage(content = 'Give me list of job openings for the position of data scientist/ai engineer/ml engineer in hyderebad india')]})
    print(response)



if __name__ == "__main__":
    main()