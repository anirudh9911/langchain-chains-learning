from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template= 'Generate a detailed report about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Give a 5 pointer summary about the following text \n {text}',
    input_variables=['text']
)

model = ChatOpenAI()

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser # type: ignore

result = chain.invoke({'topic':'unemployment in India'})

print(result)

chain.get_graph().print_ascii()

