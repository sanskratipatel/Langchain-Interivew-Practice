from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_chroma import Chroma 

embedding_model = HuggingFaceEmbeddings( 
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)
# embedding_model = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )


vector_store = Chroma( 
    collection_name="langchain_documents", 
    embedding_function=embedding_model, 
    persist_directory="./chroma_db" 
)  
query = "What is langchain and how does it help in building LLM applications?" 


retrieved_chunks = vector_store.similarity_search( 
    query= query, 
    k=3
) 

print(" \n User Query = " , query) 

print("\n Total Retrived Chunks ", len(retrieved_chunks)) 

for chunk in retrieved_chunks: 
    print("Chunk content ") 
    print("Chunks metadata " , chunk.metadata) 
    print("Chunk Content = ", chunk.page_content) 