"""Unit tests for response generator"""

import pytest
from unittest.mock import Mock, MagicMock
from python.generator import ResponseGenerator


class TestResponseGenerator:
    """Test ResponseGenerator"""
    
    def setup_method(self):
        """Setup for each test"""
        self.mock_llm = Mock()
        self.generator = ResponseGenerator(self.mock_llm)
    
    def test_initialization(self):
        """Test generator initialization"""
        assert self.generator.model_id == "anthropic.claude-3-sonnet"
        assert self.generator.llm_manager is not None
    
    def test_build_context(self):
        """Test building context from documents"""
        docs = [
            {
                "text": "Content 1",
                "metadata": {"file_name": "doc1.txt"}
            },
            {
                "text": "Content 2",
                "metadata": {"file_name": "doc2.txt"}
            }
        ]
        
        context = self.generator._build_context(docs)
        
        assert "Content 1" in context
        assert "Content 2" in context
        assert "doc1.txt" in context
        assert "doc2.txt" in context
    
    def test_build_context_empty(self):
        """Test building context with no documents"""
        context = self.generator._build_context([])
        
        assert "No context documents provided" in context
    
    def test_generate(self):
        """Test generating response"""
        # Mock the LLM manager
        self.mock_llm.invoke_model_with_context.return_value = "Generated answer"
        
        docs = [
            {
                "text": "Test content",
                "metadata": {"file_name": "test.txt"}
            }
        ]
        
        response = self.generator.generate("Test query", docs)
        
        assert response is not None
        assert response.query == "Test query"
        assert response.answer == "Generated answer"
        assert len(response.sources) == 1
    
    def test_generate_llm_failure(self):
        """Test generate when LLM fails"""
        self.mock_llm.invoke_model_with_context.return_value = None
        
        docs = [{"text": "Test", "metadata": {}}]
        
        response = self.generator.generate("Query", docs)
        
        assert response is None
    
    def test_response_to_dict(self):
        """Test converting response to dictionary"""
        self.mock_llm.invoke_model_with_context.return_value = "Answer"
        
        docs = [{"text": "Test", "metadata": {"file": "test.txt"}}]
        
        response = self.generator.generate("Query", docs)
        response_dict = response.to_dict()
        
        assert isinstance(response_dict, dict)
        assert "query" in response_dict
        assert "answer" in response_dict
        assert "sources" in response_dict
        assert "timestamp" in response_dict
        assert "model_id" in response_dict
