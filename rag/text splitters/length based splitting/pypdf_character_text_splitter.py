from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
#chunk_size = 1000 and chunk_overlap = 200
loader = PyPDFLoader(
    file_path="machine_learning_overview.pdf"
)

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap=100, # keep the chunk overlap 10-20 percent of the chunk-size
    separator = "\n\n"
)

result = splitter.split_documents(docs)

print(result[0].page_content)
print(result[1].page_content)
print(len(result))


"""

Use Case	chunk_size (chars)	chunk_overlap (chars)	Why It Works
General RAG / PDFs
	800 – 1200	150 – 250	Balances specific fact retrieval with paragraph-level context.
Short-form Q&A / FAQs
	300 – 500	50 – 100	Keeps answers tightly focused without pulling in unrelated topics.
Dense / Technical Docs
	1500 – 2000	200 – 400	Prevents breaking complex explanations, tables, or code snippets mid-thought.

"""
