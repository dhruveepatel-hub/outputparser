from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model ="gpt-3.5-turbo"
)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a question paper generator"),
        ("user","create a question paper for the topic{topic} with question of questiontype{questiontype} with marks{totalmarks}")

    ]
)

chain = prompt | llm
response=chain.invoke({
    "topic":"python",
    "questiontype":"mcq",
    "totalmarks":10

})
print(response.content)