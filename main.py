from langchain_ollama.llms import OllamaLLM 
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant.

Here are some relevant reviews: {reviews}

here is the question to answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model


while True:
    print("\n\n-----------------------")
    question = input("Stell deine Frage (q to quit): ")
    if question == "q":
        break

    result = chain.invoke({"reviews": [], "question": question})
    print(result)    