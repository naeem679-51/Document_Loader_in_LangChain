from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader('Document 2.pdf')

docs = loader.load()

print(len(docs))

print(docs[29].page_content)