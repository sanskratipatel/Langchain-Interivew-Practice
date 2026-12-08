from langchain_community.document_loaders import PyPDFLoader  
import os
print("PyPDFLoader loaded successfully")
filepath = r"C:\Users\Sanskrati Patel\Desktop\Practice\Langchain-Interivew-Practice\data\sample.pdf" 
print(filepath , "file exists : ", os.path.exists(filepath)) 

loader= PyPDFLoader(filepath)  

documents = loader.load() 
print("all docs length : ", len(documents)) 

print("first doc : ", documents[0]) 
print() 

print("first doc page content  : " , documents[0].page_content ) 

print("first doc metadata  : " , documents[0].metadata )