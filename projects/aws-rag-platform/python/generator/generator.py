"""Response Generator for RAG"""

import logging
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)


@dataclass
class RAGResponse:
    """Represents a RAG response"""
    query: str
    answer: str
    sources: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    timestamp: str
    model_id: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "query": self.query,
            "answer": self.answer,
            "sources": self.sources,
            "metadata": self.metadata,
            "timestamp": self.timestamp,
            "model_id": self.model_id,
        }


class ResponseGenerator:
    """Generates responses using LLM and retrieved context"""
    
    def __init__(self, llm_manager, model_id: str = "anthropic.claude-3-sonnet"):
        """Initialize ResponseGenerator"""
        self.llm_manager = llm_manager
        self.model_id = model_id
        logger.info(f"ResponseGenerator initialized with model: {model_id}")
    
    def generate(self, query: str, context_docs: List[Dict[str, Any]], 
                 temperature: float = 0.7, max_tokens: int = 2048) -> Optional[RAGResponse]:
        """Generate response based on query and context"""
        try:
            # Build context string from documents
            context = self._build_context(context_docs)
            
            # Generate response using LLM
            answer = self.llm_manager.invoke_model_with_context(
                prompt=query,
                context=context,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            if not answer:
                logger.error("Failed to generate response from LLM")
                return None
            
            # Create response object
            response = RAGResponse(
                query=query,
                answer=answer,
                sources=context_docs,
                metadata={
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                    "num_sources": len(context_docs),
                },
                timestamp=datetime.utcnow().isoformat(),
                model_id=self.model_id,
            )
            
            logger.info(f"Generated response for query: {query[:100]}")
            return response
        except Exception as e:
            logger.error(f"Failed to generate response: {str(e)}")
            return None
    
    def _build_context(self, context_docs: List[Dict[str, Any]]) -> str:
        """Build context string from documents"""
        if not context_docs:
            return "No context documents provided."
        
        context_parts = []
        for i, doc in enumerate(context_docs, 1):
            text = doc.get("text", "")
            source = doc.get("metadata", {}).get("file_name", f"Document {i}")
            context_parts.append(f"[{i}] {source}:\n{text}")
        
        return "\n\n".join(context_parts)
