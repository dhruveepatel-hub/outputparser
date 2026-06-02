from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model ="gpt-3.5-turbo"
)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a question paper generator. give output in string format"),
        ("user","create a question paper for the topic{topic} with question of questiontype{questiontype} with marks{totalmarks}")

    ]
)

parser=StrOutputParser()
chain = prompt | llm | parser
response=chain.invoke({
    "topic":"python",
    "questiontype":"mcq",
    "totalmarks":10

})
print(response)