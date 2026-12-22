from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough,RunnableLambda


load_dotenv()


model = init_chat_model(model="google_genai:gemini-3.5-flash-lite")


def fake_retriever(question:str) -> str:
    return "Langchain uses the pipe (|) operator to connect runnables"


prompt = PromptTemplate(
    template="""
    Answer the question only from the context below
    question: {question}
    """,
    input_variables=['context','question']
)

rag_chain = (RunnableParallel({"context":RunnableLambda(fake_retriever),"question":RunnablePassthrough()})|prompt|model|StrOutputParser())
response = rag_chain.invoke("What operator does LangChain use?")
print(response)
