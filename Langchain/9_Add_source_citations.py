import os 
from dotenv import load_dotenv 
from langchain_chroma import Chroma 
from langchain_core.prompts import ChatPromptTemplate 
from langchain_groq import ChatGroq 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_core.output_parsers import StrOutputParser 
load_dotenv()  

api_key = os.getenv("GROQ_API_KEY") 

if not api_key: 
    raise ValueError("Groq Api key is missing") 

embedding_model=HuggingFaceEmbeddings( 
    model_name="sentence-transformers/all-MiniLM-L6-v2"
) 
vector_store =Chroma( 
    collection_name="langchain_documents", 
    embedding_function=embedding_model, 
    persist_directory="./Langchain/chroma_db"
) 

query ="What is langchain and how does it help in building llm application?" 

retrieved_chunk=vector_store.similarity_search( 
    query=query,
    k=3
) 
if not retrieved_chunk: 
    raise ValueError("No relevant document found") 

context_parts =[] 
sources =[] 

for index , chunk in enumerate(retrieved_chunk , start=1) : 
    source = chunk.metadata.get("source" , "Unknown source") 
    page=chunk.metadata.get("page") 

    if page is not None : 
        page_number = page +1 
    else : 
        page_number = "Unknown" 
    source_name =os.path.basename(source) 
    source_label =f"Source {index}" 

    context_parts.append( 
        f""" 
       [{source_label} ] 
       Document : {source_name} 
       Page: {page_number}  

       content : 
       {chunk.page_content} """ 


    )   
    sources.append( 
        f"[{source_label}] {source_name} , page {page_number}"
    )
context = "\n\n".join(context_parts) 

llm = ChatGroq( 
    model_name="openai/gpt-oss-120b" , 
    temperature=0,
    api_key=api_key
)

promt = ChatPromptTemplate.from_messages([( 
     "system",
        """
        You are a helpful AI assistant.

        Answer the user's question using only the
        information provided in the context.

        Important rules:
        1. Do not make up information.
        2. If the answer is not available in the context,
           clearly say that you don't know.
        3. Whenever you use information from a source,
           add its citation label, such as [Source 1].
        4. Only use citation labels provided in the context.
        5. Do not invent sources or page numbers.
        """ 
),     (
        "human",
        """
        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )
])


rag_chain = promt | llm| StrOutputParser() 

answer = rag_chain.invoke({ 
    "context" : context,
    "question" : query
}) 


print("\n User  Question") 
print(query) 

print("\n Retrived Context :") 
print(context) 

print("\n LLM generated Answer :") 
print(answer) 


print("\n Sources") 

for source in sources : 
    print(source) 

