from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_chroma import Chroma 

import os 

filepath = r"C:\Users\Sanskrati Patel\Desktop\Practice\Langchain-Interivew-Practice\data\sample.pdf" 

print(filepath , "** file path *** ", os.path.exists(filepath)) 

loader =PyPDFLoader(filepath ) 

docs = loader.load()   

print("Length of Docs = ", len(docs)) 

# for doc in docs : 
#     print("****************************") 
#     print("docs page content = " , doc.page_content) 


splitter_r = RecursiveCharacterTextSplitter( 
    chunk_size = 500 , 
    chunk_overlap = 50 , 
    length_function = len, 
    add_start_index = True 
) 

chunks = splitter_r.split_documents(docs) 

print("Length of chunks = " , len(chunks)) 
embedding_model = HuggingFaceEmbeddings( 
    model_name ="sentence-transformers/all-MiniLM-L6-v2"
)


vector_store = Chroma.from_documents( 
    documents=chunks, 
    embedding=embedding_model, 
    collection_name="langchain_documents" , 
    persist_directory="./chroma_db"
)


print("\n Chroma collection created Successfully !") 

print("Total stored chunks: ",vector_store._collection.count())