from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM

embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

llm = OllamaLLM(
    model="mistral"
)
# Function to load PDF
def load_pdf(pdf_path):

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    return documents
# chunking function
def create_chunks(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)

    return chunks

def setup_vectorstore(pdf_path):

    documents = load_pdf(pdf_path)

    chunks = create_chunks(documents)

    vectorstore = create_vectorstore(chunks)

    return vectorstore

# create vectorstore
def create_vectorstore(chunks):

    vectorstore = FAISS.from_documents(
        chunks,
        embedding_model
    )

    return vectorstore



# retrieval function
def retrieve_context(query, vectorstore):

    results = vectorstore.max_marginal_relevance_search(
    query,
    k=5,
    fetch_k=10
)

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    return context, results

# answer generation
def generate_answer(query, context):

    prompt = f"""
You are a document question-answering assistant.

Answer the question ONLY using the retrieved context below.

If the answer is not explicitly stated in the context,
respond ONLY with:
"I could not find the answer in the provided document."

Do not use prior knowledge.
Do not make assumptions.
Do not infer beyond the retrieved context.

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)

    return response
#NEW setup function
def setup_vectorstore(pdf_path):

    documents = load_pdf(pdf_path)

    chunks = create_chunks(documents)

    vectorstore = create_vectorstore(chunks)

    return vectorstore
#main pipeline function
def ask_question(query, vectorstore):

    context, results = retrieve_context(
    query,
    vectorstore
)

    answer = generate_answer(
        query,
        context
    )

    return answer, results
   