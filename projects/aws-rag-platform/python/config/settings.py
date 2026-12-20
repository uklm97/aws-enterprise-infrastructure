"""Configuration settings for AWS RAG Platform using Pydantic"""

from typing import Optional, List
from pydantic import BaseModel, Field, field_validator


class VectorStoreConfig(BaseModel):
    """Vector Store Configuration"""
    
    provider: str = Field(default="opensearch", description="Vector store provider: opensearch, pinecone, weaviate")
    endpoint: str = Field(default="", description="Vector store endpoint URL")
    index_name: str = Field(default="rag-documents", description="Index name for vector storage")
    embedding_dimension: int = Field(default=1536, description="Embedding dimension size")
    similarity_threshold: float = Field(default=0.7, description="Similarity threshold for retrieval")
    region: Optional[str] = Field(default="us-east-1", description="AWS region for managed vector stores")
    
    @field_validator("similarity_threshold")
    @classmethod
    def validate_threshold(cls, v):
        if not 0 <= v <= 1:
            raise ValueError("Similarity threshold must be between 0 and 1")
        return v
    
    class Config:
        env_prefix = "VECTOR_STORE_"


class LLMConfig(BaseModel):
    """LLM Configuration"""
    
    provider: str = Field(default="bedrock", description="LLM provider: bedrock, sagemaker, openai")
    model_id: str = Field(default="anthropic.claude-3-sonnet", description="Model identifier")
    temperature: float = Field(default=0.7, description="Temperature for generation")
    max_tokens: int = Field(default=2048, description="Maximum tokens in response")
    region: Optional[str] = Field(default="us-east-1", description="AWS region")
    api_key: Optional[str] = Field(default=None, description="API key for external providers")
    
    @field_validator("temperature")
    @classmethod
    def validate_temperature(cls, v):
        if not 0 <= v <= 2:
            raise ValueError("Temperature must be between 0 and 2")
        return v
    
    class Config:
        env_prefix = "LLM_"


class DocumentProcessorConfig(BaseModel):
    """Document Processor Configuration"""
    
    chunk_size: int = Field(default=1000, description="Document chunk size in characters")
    chunk_overlap: int = Field(default=200, description="Overlap between chunks")
    supported_formats: List[str] = Field(
        default=["pdf", "txt", "docx", "md"],
        description="Supported document formats"
    )
    max_file_size_mb: int = Field(default=50, description="Maximum file size in MB")
    enable_ocr: bool = Field(default=False, description="Enable OCR for document processing")
    
    @field_validator("chunk_size")
    @classmethod
    def validate_chunk_size(cls, v):
        if v < 100:
            raise ValueError("Chunk size must be at least 100 characters")
        return v
    
    class Config:
        env_prefix = "DOC_PROCESSOR_"


class RAGConfig(BaseModel):
    """Main RAG Platform Configuration"""
    
    # Project settings
    project_name: str = Field(default="aws-rag-platform", description="Project name")
    environment: str = Field(default="dev", description="Environment: dev, staging, prod")
    region: str = Field(default="us-east-1", description="AWS region")
    
    # Feature flags
    enable_caching: bool = Field(default=True, description="Enable response caching")
    enable_monitoring: bool = Field(default=True, description="Enable CloudWatch monitoring")
    enable_logging: bool = Field(default=True, description="Enable structured logging")
    
    # Service configuration
    vector_store: VectorStoreConfig = Field(default_factory=VectorStoreConfig)
    llm: LLMConfig = Field(default_factory=LLMConfig)
    document_processor: DocumentProcessorConfig = Field(default_factory=DocumentProcessorConfig)
    
    # S3 Configuration
    documents_bucket: str = Field(default="rag-documents", description="S3 bucket for documents")
    artifacts_bucket: str = Field(default="rag-artifacts", description="S3 bucket for artifacts")
    
    # Logging
    log_level: str = Field(default="INFO", description="Logging level")
    enable_json_logging: bool = Field(default=True, description="Enable JSON structured logging")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        
    @field_validator("environment")
    @classmethod
    def validate_environment(cls, v):
        if v not in ["dev", "staging", "prod"]:
            raise ValueError("Environment must be dev, staging, or prod")
        return v
