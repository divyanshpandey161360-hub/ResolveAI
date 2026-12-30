
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    # Initialize the text splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=80,
        add_start_index=True
    )

    # Split the documents into smaller chunks
    chunks = splitter.split_documents(documents)

    return chunks
