import ollama
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.retrievers.multi_query import MultiQueryRetriever
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. AYARLAR
MODEL_NAME = "llama3.2"
EMBEDDING_MODEL = "nomic-embed-text"
DOC_PATH = "data/Boi.pdf"  # PDF dosyanın yolu (data klasörü içinde olmalı)

def run_rag_system():
    # --- PDF YÜKLEME ---
    print("1/5 - PDF dosyası yükleniyor...")
    loader = UnstructuredPDFLoader(file_path=DOC_PATH)
    data = loader.load()

    # --- METİN PARÇALAMA ---
    print("2/5 - Metin parçalara bölünüyor...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)
    chunks = text_splitter.split_documents(data)

    # --- VEKTÖR VERİTABANI OLUŞTURMA ---
    print(f"3/5 - {EMBEDDING_MODEL} ile vektör veritabanı oluşturuluyor...")
    # Modeli önceden çekiyoruz (Hata almamak için)
    ollama.pull(EMBEDDING_MODEL)
    
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=OllamaEmbeddings(model=EMBEDDING_MODEL),
        collection_name="local-rag"
    )

    # --- LLM VE RETRIEVER AYARLARI ---
    print("4/5 - Yapay zeka ve sorgu mekanizması kuruluyor...")
    llm = ChatOllama(model=MODEL_NAME)

    # Çoklu Sorgu (Multi-Query) için özel prompt
    query_prompt = PromptTemplate(
        input_variables=["question"],
        template="""Sen bir AI asistanısın. Görevin, verilen kullanıcı sorusunun 5 farklı versiyonunu üretmektir.
        Amacımız vektör veritabanından en doğru belgeleri çekmek.
        Orijinal Soru: {question}"""
    )

    retriever = MultiQueryRetriever.from_llm(
        retriever=vector_db.as_retriever(),
        llm=llm,
        prompt=query_prompt
    )

    # --- RAG ZİNCİRİ (CHAIN) ---
    rag_template = """
    Aşağıdaki bağlamı (context) kullanarak soruyu cevapla. 
    Eğer cevabı bağlamda bulamazsan "Bilmiyorum" de, uydurma.
    
    Bağlam: {context}
    Soru: {question}
    """
    rag_prompt = ChatPromptTemplate.from_template(rag_template)

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | rag_prompt
        | llm
        | StrOutputParser()
    )

    # --- SORU SORMA ---
    print("5/5 - Sistem hazır!")
    soru = "Belgeye göre, formları zamanında doldurmamanın cezası nedir?"
    
    print(f"\nSoru: {soru}")
    print("-" * 30)
    
    response = chain.invoke(soru)
    
    print("\nAI CEVABI:")
    print(response)

if __name__ == "__main__":
    run_rag_system()