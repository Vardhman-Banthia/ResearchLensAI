import pytest
from unittest.mock import patch, MagicMock
from backend.rag_engine import setup_rag_pipeline, generate_answer
from langchain_core.documents import Document

@pytest.fixture
def mock_pages():
    return [
        "This is the first page of the research paper. It introduces the main problem.",
        "This is the second page. It details the methodology and dataset used.",
        "This is the third page. It discusses the results and limitations."
    ]

@patch("backend.rag_engine.GEMINI_API_KEY", "fake_api_key")
@patch("backend.rag_engine.validate_config", return_value=True)
@patch("backend.rag_engine.GoogleGenerativeAIEmbeddings")
@patch("backend.rag_engine.Chroma.from_documents")
def test_setup_rag_pipeline(mock_chroma, mock_embeddings, mock_validate, mock_pages):
    # Given
    mock_vectorstore = MagicMock()
    mock_chroma.return_value = mock_vectorstore
    
    # Mock embeddings to prevent actual API calls during the auth check
    mock_embeddings_instance = MagicMock()
    mock_embeddings.return_value = mock_embeddings_instance

    # When
    vectorstore, count = setup_rag_pipeline(mock_pages)

    # Then
    assert vectorstore == mock_vectorstore
    mock_embeddings.assert_called_once_with(model="models/gemini-embedding-2", google_api_key="fake_api_key")
    mock_embeddings_instance.embed_query.assert_called_once_with("authentication check")
    
    # Verify chunking and metadata
    args, kwargs = mock_chroma.call_args
    documents = kwargs['documents']
    
    assert len(documents) >= 3 # At least 3 chunks
    assert count == len(documents)
    assert documents[0].metadata['page'] == 1
    assert "problem" in documents[0].page_content
    assert documents[1].metadata['page'] == 2
    assert "methodology" in documents[1].page_content

@patch("backend.rag_engine.GEMINI_API_KEY", "fake_api_key")
@patch("backend.rag_engine.validate_config", return_value=True)
@patch("backend.rag_engine.ChatGoogleGenerativeAI")
def test_generate_answer(mock_llm, mock_validate):
    # Given
    mock_vectorstore = MagicMock()
    mock_retriever = MagicMock()
    mock_vectorstore.as_retriever.return_value = mock_retriever
    
    # Mock retriever to return some docs
    mock_docs = [
        Document(page_content="The model achieves 95% accuracy.", metadata={"page": 4})
    ]
    mock_retriever.invoke.return_value = mock_docs
    
    # Mock LLM response
    mock_response = MagicMock()
    mock_response.content = "Based on the text, the accuracy is 95%."
    mock_llm_instance = MagicMock()
    mock_llm_instance.invoke.return_value = mock_response
    mock_llm.return_value = mock_llm_instance

    # When
    answer, docs = generate_answer(
        vectorstore=mock_vectorstore,
        question="What is the accuracy?",
        chat_history=[],
        mode="Beginner"
    )

    # Then
    assert answer == "Based on the text, the accuracy is 95%."
    assert docs == mock_docs
    mock_retriever.invoke.assert_called_once_with("What is the accuracy?")
    mock_llm_instance.invoke.assert_called_once()
