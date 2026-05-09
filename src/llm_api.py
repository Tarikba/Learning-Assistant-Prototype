import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate

#loading key
load_dotenv()

class LLMEngine:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        
        #initializing
        self.llm = ChatOpenAI(model="gpt-3.5-turbo", api_key=self.api_key)
        self.embeddings = OpenAIEmbeddings(api_key=self.api_key)
        
        self.setup_info_base()

    def setup_info_base(self):
        #loading data
        loader = TextLoader("data/information.txt", encoding="utf-8")
        documents = loader.load()
        
        #splitting the info into chunks
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        docs = text_splitter.split_documents(documents)
        
        #create vector db using Chroma
        self.vector_store = Chroma.from_documents(docs, self.embeddings)
        self.retriever = self.vector_store.as_retriever()
        
        #prompt
        system_prompt = (
            "You are a helpful university tutor. Use the following pieces of retrieved context to answer the question. "
            "If you don't know the answer based on the context, just say that you don't know. "
            "Explain concepts step by step. NEVER use Markdown or LaTeX formatting. Use plain text.\n\n"
            "Context: {context}"
        )
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}"),
        ])
        
        #retrieval chain
        self.question_answer_chain = create_stuff_documents_chain(self.llm, self.prompt)
        self.rag_chain = create_retrieval_chain(self.retriever, self.question_answer_chain)

    def get_api_response(self, user_input):
        #passing the user input into the RAG chain instead of the standard API
        response = self.rag_chain.invoke({"input": user_input})
        return response["answer"]