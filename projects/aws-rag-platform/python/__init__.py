"""AWS RAG Platform - Production-Grade RAG Solution on AWS"""

__version__ = "1.0.0"
__author__ = "AWS RAG Platform Team"

from .config import RAGConfig
from .orchestrator import RAGOrchestrator
from .aws_services import AWSServiceManager
from .document_processor import DocumentProcessor
from .retriever import DocumentRetriever
from .generator import ResponseGenerator

__all__ = [
    "RAGConfig",
    "RAGOrchestrator",
    "AWSServiceManager",
    "DocumentProcessor",
    "DocumentRetriever",
    "ResponseGenerator",
]
