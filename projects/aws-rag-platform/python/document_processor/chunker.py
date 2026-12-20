"""Document Chunking functionality"""

import logging
from typing import List, Dict, Any
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class Chunk:
    """Represents a document chunk"""
    text: str
    metadata: Dict[str, Any]
    chunk_id: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert chunk to dictionary"""
        return {
            "text": self.text,
            "metadata": self.metadata,
            "chunk_id": self.chunk_id,
        }


class DocumentChunker:
    """Handles document chunking strategies"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """Initialize DocumentChunker"""
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        logger.info(f"DocumentChunker initialized - size: {chunk_size}, overlap: {chunk_overlap}")
    
    def chunk_text(self, text: str, metadata: Dict[str, Any], 
                   document_id: str) -> List[Chunk]:
        """Chunk text with overlap"""
        chunks = []
        
        # Remove extra whitespace
        text = " ".join(text.split())
        
        if len(text) <= self.chunk_size:
            chunk = Chunk(
                text=text,
                metadata=metadata,
                chunk_id=f"{document_id}_0"
            )
            chunks.append(chunk)
            return chunks
        
        # Create overlapping chunks
        step = self.chunk_size - self.chunk_overlap
        for i in range(0, len(text), step):
            chunk_text = text[i:i + self.chunk_size]
            
            if len(chunk_text.strip()) > 0:
                chunk = Chunk(
                    text=chunk_text,
                    metadata={**metadata, "chunk_index": len(chunks)},
                    chunk_id=f"{document_id}_{len(chunks)}"
                )
                chunks.append(chunk)
            
            if i + self.chunk_size >= len(text):
                break
        
        logger.debug(f"Created {len(chunks)} chunks from document {document_id}")
        return chunks
