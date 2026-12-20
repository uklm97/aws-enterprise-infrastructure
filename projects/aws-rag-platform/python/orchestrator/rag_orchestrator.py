"""Main RAG Orchestrator"""

import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..config import RAGConfig
from ..aws_services import AWSServiceManager, BedrockManager, S3Manager
from ..document_processor import DocumentProcessor
from ..retriever import DocumentRetriever
from ..generator import ResponseGenerator

logger = logging.getLogger(__name__)


class RAGOrchestrator:
    """Main orchestrator for RAG pipeline"""
    
    def __init__(self, config: RAGConfig):
        """Initialize RAG Orchestrator"""
        self.config = config
        
        # Initialize AWS services
        self.aws_manager = AWSServiceManager(region=config.region)
        self.s3_manager = S3Manager(self.aws_manager)
        self.bedrock_manager = BedrockManager(
            self.aws_manager,
            model_id=config.llm.model_id
        )
        
        # Initialize RAG components
        self.document_processor = DocumentProcessor(
            chunk_size=config.document_processor.chunk_size,
            chunk_overlap=config.document_processor.chunk_overlap
        )
        self.retriever = DocumentRetriever(
            vector_store_provider=config.vector_store.provider
        )
        self.generator = ResponseGenerator(
            self.bedrock_manager,
            model_id=config.llm.model_id
        )
        
        logger.info("RAG Orchestrator initialized successfully")
    
    def ingest_documents(self, documents: List[Dict[str, Any]]) -> bool:
        """Ingest documents into RAG system"""
        try:
            logger.info(f"Document ingestion started for {len(documents)} documents")
            
            # Process documents
            chunks = self.document_processor.process_batch(documents)
            
            if not chunks:
                logger.warning("No chunks generated from documents")
                return False
            
            # Convert chunks to dict format
            chunk_dicts = [chunk.to_dict() for chunk in chunks]
            
            # Add to retriever
            success = self.retriever.add_documents(chunk_dicts)
            
            if success:
                logger.info(f"Ingested {len(chunks)} chunks successfully")
            
            return success
        except Exception as e:
            logger.error(f"Document ingestion failed: {str(e)}")
            return False
    
    def query(self, query: str, top_k: int = 5, 
              temperature: float = 0.7, max_tokens: int = 2048) -> Optional[Dict[str, Any]]:
        """Execute RAG query"""
        try:
            logger.info(f"Processing query: {query[:100]}")
            
            # Retrieve relevant documents
            retrieved_docs = self.retriever.retrieve(
                query,
                top_k=top_k,
                similarity_threshold=self.config.vector_store.similarity_threshold
            )
            
            logger.debug(f"Retrieved {len(retrieved_docs)} documents")
            
            # Convert retrieval results to dicts for generator
            context_docs = [
                {
                    "text": result.text,
                    "metadata": result.metadata,
                    "score": result.score,
                }
                for result in retrieved_docs
            ]
            
            # Generate response
            response = self.generator.generate(
                query,
                context_docs,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            if not response:
                logger.error("Failed to generate response")
                return None
            
            logger.info("Query processing completed successfully")
            return response.to_dict()
        except Exception as e:
            logger.error(f"Query processing failed: {str(e)}")
            return None
    
    def health_check(self) -> Dict[str, Any]:
        """Perform health check"""
        logger.info("Running health check")
        
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "healthy",
            "components": {
                "aws_services": self.aws_manager.health_check(),
                "vector_store": {
                    "provider": self.config.vector_store.provider,
                    "status": "healthy"
                },
                "llm": {
                    "provider": self.config.llm.provider,
                    "model": self.config.llm.model_id,
                    "status": "healthy"
                }
            }
        }
