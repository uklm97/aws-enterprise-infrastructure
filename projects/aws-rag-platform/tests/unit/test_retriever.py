"""Unit tests for retriever"""

import pytest
from python.retriever import DocumentRetriever


class TestDocumentRetriever:
    """Test DocumentRetriever"""
    
    def test_initialization(self):
        """Test retriever initialization"""
        retriever = DocumentRetriever(vector_store_provider="opensearch")
        
        assert retriever.vector_store_provider == "opensearch"
        assert len(retriever.embeddings_cache) == 0
    
    def test_add_documents(self):
        """Test adding documents to retriever"""
        retriever = DocumentRetriever()
        
        chunks = [
            {
                "chunk_id": "chunk_1",
                "text": "Test content 1",
                "metadata": {"source": "doc1"},
            },
            {
                "chunk_id": "chunk_2",
                "text": "Test content 2",
                "metadata": {"source": "doc1"},
            },
        ]
        
        result = retriever.add_documents(chunks)
        
        assert result is True
        assert len(retriever.embeddings_cache) == 2
    
    def test_delete_documents(self):
        """Test deleting documents from retriever"""
        retriever = DocumentRetriever()
        
        # Add documents
        chunks = [
            {
                "chunk_id": "doc1_chunk_0",
                "text": "Test content 1",
                "metadata": {"source": "doc1"},
            },
            {
                "chunk_id": "doc1_chunk_1",
                "text": "Test content 2",
                "metadata": {"source": "doc1"},
            },
            {
                "chunk_id": "doc2_chunk_0",
                "text": "Test content 3",
                "metadata": {"source": "doc2"},
            },
        ]
        
        retriever.add_documents(chunks)
        assert len(retriever.embeddings_cache) == 3
        
        # Delete documents
        result = retriever.delete_documents(["doc1"])
        
        assert result is True
        assert len(retriever.embeddings_cache) == 1
    
    def test_retrieve(self):
        """Test retrieving documents"""
        retriever = DocumentRetriever()
        
        # Add some test documents
        retriever.add_documents([
            {
                "chunk_id": "chunk_1",
                "text": "Test content",
                "metadata": {"source": "doc1"},
            },
        ])
        
        # Retrieve (should return empty in mock implementation)
        results = retriever.retrieve("test query", top_k=5)
        
        assert isinstance(results, list)
