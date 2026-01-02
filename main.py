from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
    you are an expert in answering questions about pizza restaurants 
    
    here are some relevant reviews: {reviews}
    
    here is the question to answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("\n\n----------------------------------")
    question = input("What would you like to ask? (q to quit): ")
    print("\n\n")
    if question == "q":
        break

    reviews = retriever.invoke(question)
    res = chain.invoke({"reviews": reviews, "question": {question}})
    print(res)