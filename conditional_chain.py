from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda

load_dotenv()


model = ChatOpenAI()

parser = StrOutputParser()

class Feedback(BaseModel):

    sentiment : Literal['positive', 'negative'] = Field(description='Give the sentiment of the feeback given by the user')


parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback into Positive or Negative \n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction' : parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2


prompt2 = PromptTemplate(
    template='Write an appropriate response to the following positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template='Write an appropriate response to the following negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch = RunnableBranch(
    (lambda x : x.sentiment == 'positive', prompt2 | model | parser), #type:ignore
    (lambda x : x.sentiment == 'negative', prompt3 | model | parser), #type:ignore
    RunnableLambda(lambda x :"Could not find sentiment")
)

chain = classifier_chain | branch

result = chain.invoke({'feedback':'This is a terrible smartphone'})

print(result)

chain.get_graph().print_ascii()