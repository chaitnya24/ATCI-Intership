
from langchain.document_loaders.csv_loader import CSVLoader
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.llms import OpenAI
from langchain.chat_models import ChatOpenAI
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain.memory import ConversationSummaryMemory, ChatMessageHistory
from langchain.chains.conversational_retrieval.base import ConversationalRetrievalChain


import os
  
os.environ["OPENAI_API_KEY"] = "voc-554961158126677496324169cc9b00e50b36.61162563"
os.environ["OPENAI_API_BASE"] = "https://openai.vocareum.com/v1"

questions = [   
                "How big do you want your house to be?",
                "What are 3 most important things for you in choosing this property?", 
                "Which amenities would you like?", 
                "Which transportation options are important to you?",
                "How urban do you want your neighborhood to be?",   
            ]

model_name = 'gpt-3.5-turbo'
language_model = ChatOpenAI(model=model_name,
                        temperature=0.3,
                        max_tokens=100,
                        )

loader = CSVLoader(file_path='home.csv')
docs = loader.load()


text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
split_document = text_splitter.split_documents(docs)

embeddings = OpenAIEmbeddings(
    openai_api_key = "voc-554961158126677496324169cc9b00e50b36.61162563",
    openai_api_base="https://openai.vocareum.com/v1"
    
)

db = Chroma.from_documents(documents=split_document, embedding=embeddings)

previous_chats = ChatMessageHistory()
previous_chats.add_user_message(f"""You are AI sales assisstant that will recommend user a homebased on their answers to personal questions. Ask user {len(questions)} questions""")

for i in range(len(questions)):
    previous_chat.add_ai_message(questions[i])
    previous_chat.add_user_message(answer[i])
    
previous_chat.add_ai_message("""Now tell me a summary of a home you're considering in points""")

store_memory = ConversationSummaryMemory(
    llm=language_model,
    chat_memory=previous_chat,
    memory_key="chat_history",
    input_key="question",
    buffer=f"the human answered {len(questions)} personal questions. Use them to extract home attributes like location, price, home area and number of rooms",
    return_message=True
)

prompt = PromptTemplate(
    template="you are an sales expert who buys homes. Use the following pieces of retrieved context information and customer preferences to guide the customer with information regarding available home. Use five to seven sentences maximum and keep the answer attractive. \n Context:{context} \nCustomer's preference: {chat_history} \nQuestion: {questions}\n Answer:",
    input_variables = ['context', 'chat_history', 'question']
)

print(prompt)

chain_kwargs = {'prompt':prompt}

chain = ConversationRetrivalChain.form_llm(
    llm=language_model,
    chain_type="stuff",
    retriever=db.as_retriever(),
    combine_docs_chain_kwargs=chain_kwargs,
    memory=previous_chat
)

query = "as a sales assisstant, represent the answering attractive manner"

result = chain({"question":query})
print(result['answer'])
