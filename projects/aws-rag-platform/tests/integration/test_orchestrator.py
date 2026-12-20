"""Integration tests for RAG Orchestrator"""

import pytest
from unittest.mock import Mock, patch
from python.config import RAGConfig
from python.orchestrator import RAGOrchestrator


class TestRAGOrchestrator:
    """Test RAGOrchestrator integration"""
    
    def setup_method(self):
        """Setup for each test"""
        self.config = RAGConfig(
            environment="dev",
            project_name="test-rag-platform"
        )
    
    @patch('python.aws_services.AWSServiceManager')
    def test_initialization(self, mock_aws_manager):
        """Test orchestrator initialization"""
        with patch('python.orchestrator.rag_orchestrator.AWSServiceManager'):
            orchestrator = RAGOrchestrator(self.config)
            
            assert orchestrator.config is not None
            assert orchestrator.document_processor is not None
            assert orchestrator.retriever is not None
            assert orchestrator.generator is not None
    
    @patch('python.aws_services.AWSServiceManager')
    def test_ingest_documents(self, mock_aws_manager):
        """Test document ingestion"""
        with patch('python.orchestrator.rag_orchestrator.AWSServiceManager'):
            orchestrator = RAGOrchestrator(self.config)
            
            documents = [
                {
                    "text": "This is test document 1",
                    "document_id": "doc_1"
                },
                {
                    "text": "This is test document 2",
                    "document_id": "doc_2"
                }
            ]
            
            result = orchestrator.ingest_documents(documents)
            
            assert isinstance(result, bool)
    
    @patch('python.aws_services.AWSServiceManager')
    def test_health_check(self, mock_aws_manager):
        """Test health check"""
        with patch('python.orchestrator.rag_orchestrator.AWSServiceManager') as mock:
            mock_instance = Mock()
            mock_instance.health_check.return_value = {
                "account_id": "123456789",
                "services": {"s3": "healthy"}
            }
            mock.return_value = mock_instance
            
            orchestrator = RAGOrchestrator(self.config)
            health = orchestrator.health_check()
            
            assert health is not None
            assert "timestamp" in health
            assert "status" in health
            assert "components" in health
