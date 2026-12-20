"""Unit tests for configuration"""

import pytest
from python.config import RAGConfig, VectorStoreConfig, LLMConfig, DocumentProcessorConfig


class TestVectorStoreConfig:
    """Test VectorStoreConfig"""
    
    def test_default_values(self):
        """Test default configuration values"""
        config = VectorStoreConfig()
        
        assert config.provider == "opensearch"
        assert config.index_name == "rag-documents"
        assert config.embedding_dimension == 1536
        assert config.similarity_threshold == 0.7
    
    def test_similarity_threshold_validation(self):
        """Test similarity threshold validation"""
        with pytest.raises(ValueError):
            VectorStoreConfig(similarity_threshold=1.5)
        
        with pytest.raises(ValueError):
            VectorStoreConfig(similarity_threshold=-0.1)


class TestLLMConfig:
    """Test LLMConfig"""
    
    def test_default_values(self):
        """Test default configuration values"""
        config = LLMConfig()
        
        assert config.provider == "bedrock"
        assert config.temperature == 0.7
        assert config.max_tokens == 2048
    
    def test_temperature_validation(self):
        """Test temperature validation"""
        with pytest.raises(ValueError):
            LLMConfig(temperature=3.0)
        
        with pytest.raises(ValueError):
            LLMConfig(temperature=-1.0)


class TestDocumentProcessorConfig:
    """Test DocumentProcessorConfig"""
    
    def test_default_values(self):
        """Test default configuration values"""
        config = DocumentProcessorConfig()
        
        assert config.chunk_size == 1000
        assert config.chunk_overlap == 200
        assert "pdf" in config.supported_formats
    
    def test_chunk_size_validation(self):
        """Test chunk size validation"""
        with pytest.raises(ValueError):
            DocumentProcessorConfig(chunk_size=50)


class TestRAGConfig:
    """Test main RAGConfig"""
    
    def test_default_values(self):
        """Test default configuration values"""
        config = RAGConfig()
        
        assert config.project_name == "aws-rag-platform"
        assert config.environment == "dev"
        assert config.region == "us-east-1"
        assert config.enable_caching is True
        assert config.enable_monitoring is True
    
    def test_environment_validation(self):
        """Test environment validation"""
        with pytest.raises(ValueError):
            RAGConfig(environment="invalid")
        
        config = RAGConfig(environment="prod")
        assert config.environment == "prod"
    
    def test_nested_configs(self):
        """Test nested configuration objects"""
        config = RAGConfig()
        
        assert isinstance(config.vector_store, VectorStoreConfig)
        assert isinstance(config.llm, LLMConfig)
        assert isinstance(config.document_processor, DocumentProcessorConfig)
