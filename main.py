from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

load_dotenv()

def main():
    print("Hello from langchain-course!")
    # print(os.getenv("OPENAI_API_KEY"))

    prompt = PromptTemplate(
        input_variables=["input"],
        template="What is the capital of {input}?"
    )
    llm_openai = ChatOpenAI(model="o3-mini")
    llm_ollama = ChatOllama(model="gemma3:270m", temperature=0)

    chain = prompt | llm_ollama
    response = chain.invoke({"input": "France"})
    print(response.content)


if __name__ == "__main__":
    main()
