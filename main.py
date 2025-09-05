from dotenv import load_dotenv
from langchain import hub
from langchain.agents import create_react_agent
from langchain.agents import AgentExecutor
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


load_dotenv()
tools = [TavilySearch()]
openai_llm = ChatOpenAI(model="gpt-4o-mini")
react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(openai_llm, tools, prompt=react_prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
chain = agent_executor



def main():
    print("Hello from langchain-course!")
    result = chain.invoke({"input": '''What is the capital of France? Give 2 interesting facts about it.
    Ensure you have the current date and time using the tools. Whats the latest news about it?'''})
    print(result)


if __name__ == "__main__":
    main()
