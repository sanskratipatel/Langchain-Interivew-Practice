from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter 
import os 

filepath =r"C:\Users\Sanskrati Patel\Desktop\Practice\Langchain-Interivew-Practice\data\sample.pdf" 

print(filepath, "file path ",os.path.exists(filepath)) 

loader = PyPDFLoader(filepath)

docs = loader.load() 

print("\n Total PDF pages = ", len(docs)) 

for doc in docs : 
    print("Pagecontent = ", doc.page_content) 
    
    print("Meta Data = " , doc.metadata) 


sep = ["\n\n" , "\n" , " " , ""] 

splitter_r = RecursiveCharacterTextSplitter( 
    separators = sep, 
    chunk_size = 500 , 
    chunk_overlap =50,
    length_function = len, 
    add_start_index=True
    
) 


chunks =splitter_r.split_documents(docs) 
print("\n total chunks = ", len(chunks)) 

print("**************** Keep metadata *************************") 

for chunk in chunks : 
    print("\n ********************************************") 
    print("Chunk content " , chunk.page_content) 
    print("Chunk Metadata " , chunk.metadata)
