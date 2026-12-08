from langchain_community.document_loaders import PyPDFLoader 
import os 
from langchain_text_splitters import  (
     CharacterTextSplitter,
     RecursiveCharacterTextSplitter , 
     TokenTextSplitter, 
     MarkdownHeaderTextSplitter , 

     ) 


filepath = r"C:\Users\Sanskrati Patel\Desktop\Practice\Langchain-Interivew-Practice\data\sample.pdf"  
print(filepath , "file exists : ", os.path.exists(filepath))  


loader = PyPDFLoader(filepath) 

docs = loader.load() 
print("Length of docs = " , len(docs) ) 

# Character TextSplitter 

splitter_c = CharacterTextSplitter( 
    separator = "\n" , 
    chunk_size = 100 , 
    chunk_overlap = 20, 
    length_function = len
) 
chunks_c = splitter_c.split_documents(docs) 

print("Length of chunks = ", len(chunks_c)) 

for i in chunks_c :  
    print("**************************************************************")
    print("Chunk : " , i  ) 
    print("Chunk page content : ", i.page_content) 
    print("Chunk metadata : ", i.metadata) 

#  Recursive Character Textsplitter 

splitter_r = RecursiveCharacterTextSplitter( 
    separators = ["\n\n", "\n", " ", ""], 
    chunk_size = 100, 
    chunk_overlap =20, 
    length_function = len
)

chunks_r = splitter_r.split_documents(docs) 
print("length of docs = " , len(chunks_r)) 

i = 0
for i in chunks_r : 
    print("*******************************")  
    print("Chunk : ", i ) 
    print("Chunk page content :" , i.page_content) 
    print("Chunk Metadata : " , i.metadata) 

print("i = &&&&&&&&&&&&&&&&&", i)
# Token Text Splitter 

splitter_t = TokenTextSplitter( 
    encoding_name = "cl100k_base",  
    chunk_size = 100 , 
    chunk_overlap = 20 , 
    length_function = len

) 

chunks_t = splitter_t.split_documents(docs) 

print("length of docs = " , len(chunks_t) ) 
i = 0
for i in chunks_t : 
    print("*******************************")   
    print("Chunk : ", i  ) 

# Markdown Text Splitter  

markdown_text = """
# LangChain

Introduction to LangChain.

## Models

Information about LLM models.

## Retrievers

Information about retrievers.

### Vector Search

Information about vector search.
"""

header_to_split_on = [ 
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3")
]

 
splitter_m = MarkdownHeaderTextSplitter(  
    header_to_split_on = header_to_split_on,

) 

chunks_m = splitter_m.split_text(markdown_text) 

print("length of docs = " , len(chunks_m) ) 
i = 0 

for i in chunks_m :
    print("*******************************")   
    print("Chunk : ", i  )
    print("Chunk page content : ", i.page_content)
    print("Chunk Metadata : ", i.metadata) 


from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_core.documents import Document 

# Semantic Chunker 

embedding = HuggingFaceEmbeddings( 
    model_name = "sentence-transformers/all-MiniLM-L6-v2" 
) 

# splitter_sc = SemanticChunker( 
#     embeddings = embedding,
#     buffer_size: int = 1,
#     add_start_index: bool = False,
#     breakpoint_threshold_type: BreakpointThresholdType = "percentile",
#     breakpoint_threshold_amount: float | None = None,
#     number_of_chunks: int | None = None,
#     sentence_split_regex: str = r"(?<=[.?!])\s+",
#     min_chunk_size: int | None = None
# )
splitter_sc = SemanticChunker( )