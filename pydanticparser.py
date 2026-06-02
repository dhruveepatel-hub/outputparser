from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

llm=ChatOpenAI(model="gpt-3.5-turbo")

class question(BaseModel):
    question : str
    option : list[str]
    answer : str

class questionpaper(BaseModel):
    topic : str
    passing_marks : int
    questions:list[question]

prompt = ChatPromptTemplate.from_messages([
    ("system","you are a question paper generator. {format}"),
    ("user","give me a question paper with topic {topic} with questiontype{questiontype} and totalmarks{totalmarks}")


])

parser=PydanticOutputParser(pydantic_object=questionpaper)

chain = prompt | llm | parser
response=chain.invoke(
    {
        "topic":"python",
        "questiontype":"mcq",
        "totalmarks":10,
        "format":parser.get_format_instructions()

    }
)
print (response)