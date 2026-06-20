import os
import tempfile
import streamlit as st
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_classic.chains import RetrievalQA
from langchain_community.document_loaders import PyPDFLoader


def load_text(file_path: str):
    if file_path.lower().endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        docs = loader.load()
        return "\n\n".join([d.page_content for d in docs])

    with open(file_path, "rb") as f:
        return f.read().decode(errors="ignore")


def build_vectorstore(raw_text: str):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    docs = splitter.create_documents([raw_text])

    embeddings = OpenAIEmbeddings()
    return FAISS.from_documents(docs, embeddings)


def main():
    load_dotenv()

    st.set_page_config(page_title="DocuMind RAG", page_icon="📄")
    st.title("DocuMind RAG")
    st.write("Upload a document and ask questions about it using RAG.")

    if not os.getenv("OPENAI_API_KEY"):
        st.error("OPENAI_API_KEY is missing. Add it to your .env file.")
        return

    uploaded = st.file_uploader("Upload a file", type=["txt", "md", "pdf"])

    if uploaded is None:
        st.info("Please upload a txt, md, or pdf file.")
        return

    suffix = os.path.splitext(uploaded.name)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(uploaded.read())
        tmp_path = tmp_file.name

    with st.spinner("Indexing document..."):
        text = load_text(tmp_path)

        if not text.strip():
            st.error("No readable text found in this document.")
            return

        store = build_vectorstore(text)
        retriever = store.as_retriever(search_kwargs={"k": 4})

        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

        chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            chain_type="stuff"
        )

    question = st.text_input("Ask a question about the document:")

    if question:
        with st.spinner("Thinking..."):
            answer = chain.invoke({"query": question})

        st.subheader("Answer")
        st.write(answer["result"])


if __name__ == "__main__":
    main()