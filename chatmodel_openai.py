import os
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI



def main():
    print("Hello from revise-langchain-openai!")
    information = """
    Avul Pakir Jainulabdeen Abdul Kalam (/ˈʌbdʊl kəˈlɑːm/ ⓘ UB-duul kə-LAHM; 15 October 1931 – 27 July 2015) was an Indian aerospace engineer and statesman who served as the president of India from 2002 to 2007.
    Born and raised in a Muslim family in Rameswaram, Tamil Nadu, Kalam studied physics and aerospace engineering. He spent the next four decades as a scientist and science administrator, mainly at the Defence Research and Development Organisation (DRDO) and Indian Space Research Organisation (ISRO) and was intimately involved in India's civilian space programme and military missile development efforts. He was known as the "Missile Man of India" for his work on the development of ballistic missile and launch vehicle technology. He also played a pivotal organisational, technical, and political role in Pokhran-II nuclear tests in 1998, India's second such test after the first test in 1974.
    """
    template = """Given information {info} about a person. Do two things
    1. create short summary about them 
    2. give me two fun facts about them
    """
    prompt_template = PromptTemplate.from_template(template)
    prompt = prompt_template.format(info = information)
    llm = ChatOpenAI(model = 'gpt-4o-mini',
    temperature = 0.4,
    max_tokens = 200)
    response = llm.invoke(prompt)
    print(response.content)
    ##second way
    chain = prompt_template|llm
    response2 = chain.invoke({'info': information})
    print(response2.content)



if __name__ == "__main__":
    main()
