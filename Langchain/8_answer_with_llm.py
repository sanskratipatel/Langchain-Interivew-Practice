import os 
from dotenv import load_dotenv 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_chroma import Chroma 
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.output_parsers import StrOutputParser 
from langchain_groq import ChatGroq
load_dotenv() 

api_key = os.getenv("GROQ_API_KEY") 
if not api_key : 
    raise ValueError("GROQ API KEY is missing .Check your .env file ") 
print("Current Working Directory:")
print(os.getcwd())

print("\nChecking ChromaDB folders:")

print(
    "Root database:",
    os.path.exists("./chroma_db")
)

print(
    "Langchain database:",
    os.path.exists("./Langchain/chroma_db")
)



embedding_model = HuggingFaceEmbeddings(  
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
# Check root database
# root_db = Chroma(
#     collection_name="langchain_documents",
#     embedding_function=embedding_model,
#     persist_directory="./chroma_db"
# )

# print("\nRoot database count:", root_db._collection.count())


# # Check Langchain folder database
# langchain_db = Chroma(
#     collection_name="langchain_documents",
#     embedding_function=embedding_model,
#     persist_directory="./Langchain/chroma_db"
# )

# print("Langchain database count:", langchain_db._collection.count())
vector_store = Chroma(collection_name="langchain_documents" ,embedding_function=embedding_model, persist_directory="./Langchain/chroma_db")  


query = "What is Langchain and how does it help in building LLM application" 

retrived_chunk = vector_store.similarity_search( 
    query=query, 
    k = 3 , 


)

# if not retrived_chunk : 
#     raise  ValueError("No relevant Documents found") 


context = "" 
for chunk in  retrived_chunk : 
    context += chunk.page_content+"\n\n" 

llm = ChatGroq(
    model_name="openai/gpt-oss-120b" ,
    temperature=0, 
    api_key=api_key
) 

prompt = ChatPromptTemplate.from_messages([ (
    "system" , 
    """ 
    Your are a helpful AI aasistant. 
    Answer the user's question using only provided informaition in the context  
    if the answer is not available in the context clearly say that you dont know 
    Do not make up information """) , 
     ("human" , 
      """context : {context}  Question :{question}   Answer : """)
])  


rag_chain = prompt | llm | StrOutputParser() 

answer = rag_chain.invoke({ 
    "context": context, 
  "question" : query
})  

print("\n User Question : ") 
print(query) 
print("\nRetrieved Context :") 
print( context) 
print("\nLLm Generated Answer") 
print(answer)