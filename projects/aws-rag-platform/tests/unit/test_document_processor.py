"""Unit tests for document processor"""

import pytest
from python.document_processor import DocumentProcessor, DocumentChunker


class TestDocumentChunker:
    """Test DocumentChunker"""
    
    def test_initialization(self):
        """Test chunker initialization"""
        chunker = DocumentChunker(chunk_size=500, chunk_overlap=100)
        
        assert chunker.chunk_size == 500
        assert chunker.chunk_overlap == 100
    
    def test_chunk_text_small_document(self):
        """Test chunking small documents"""
        chunker = DocumentChunker(chunk_size=1000)
        text = "This is a small document."
        metadata = {"source": "test"}
        
        chunks = chunker.chunk_text(text, metadata, "doc_1")
        
        assert len(chunks) == 1
        assert chunks[0].text == text
        assert chunks[0].chunk_id == "doc_1_0"
    
    def test_chunk_text_large_document(self):
        """Test chunking large documents"""
        chunker = DocumentChunker(chunk_size=100, chunk_overlap=20)
        text = "word " * 100  # Create long text
        metadata = {"source": "test"}
        
        chunks = chunker.chunk_text(text, metadata, "doc_1")
        
        assert len(chunks) > 1
        assert all(chunk.chunk_id.startswith("doc_1_") for chunk in chunks)
    
    def test_chunk_overlap(self):
        """Test that chunks have proper overlap"""
        chunker = DocumentChunker(chunk_size=100, chunk_overlap=20)
        text = "a" * 300
        metadata = {"source": "test"}
        
        chunks = chunker.chunk_text(text, metadata, "doc_1")
        
        # Check overlap between consecutive chunks
        for i in range(len(chunks) - 1):
            assert len(chunks[i].text) == 100


class TestDocumentProcessor:
    """Test DocumentProcessor"""
    
    def test_initialization(self):
        """Test processor initialization"""
        processor = DocumentProcessor(chunk_size=800, chunk_overlap=150)
        
        assert processor.chunker.chunk_size == 800
        assert processor.chunker.chunk_overlap == 150
    
    def test_process_text(self):
        """Test processing plain text"""
        processor = DocumentProcessor()
        text = "This is a test document for processing."
        
        chunks = processor.process_text(text, "test_doc")
        
        assert len(chunks) > 0
        assert all(hasattr(chunk, 'text') for chunk in chunks)
        assert all(hasattr(chunk, 'metadata') for chunk in chunks)
    
    def test_process_text_with_metadata(self):
        """Test processing text with metadata"""
        processor = DocumentProcessor()
        text = "Test content"
        metadata = {"author": "test_author", "category": "test"}
        
        chunks = processor.process_text(text, "doc_1", metadata)
        
        assert len(chunks) > 0
        assert chunks[0].metadata["author"] == "test_author"
        assert chunks[0].metadata["category"] == "test"
    
    def test_process_batch(self):
        """Test batch processing"""
        processor = DocumentProcessor()
        documents = [
            {"text": "Document 1", "document_id": "doc_1"},
            {"text": "Document 2", "document_id": "doc_2"},
        ]
        
        chunks = processor.process_batch(documents)
        
        assert len(chunks) >= 2
    
    def test_chunk_to_dict(self):
        """Test chunk to dictionary conversion"""
        chunker = DocumentChunker()
        chunks = chunker.chunk_text("Test text", {"source": "test"}, "doc_1")
        
        chunk_dict = chunks[0].to_dict()
        
        assert "text" in chunk_dict
        assert "metadata" in chunk_dict
        assert "chunk_id" in chunk_dict
