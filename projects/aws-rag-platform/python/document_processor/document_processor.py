"""Main Document Processor"""

import logging
from typing import List, Dict, Any, Optional
from pathlib import Path
from .chunker import DocumentChunker, Chunk

logger = logging.getLogger(__name__)


class DocumentProcessor:
    """Processes documents for RAG pipeline"""
    
    SUPPORTED_FORMATS = ["txt", "pdf", "md", "docx"]
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """Initialize DocumentProcessor"""
        self.chunker = DocumentChunker(chunk_size, chunk_overlap)
        logger.info("DocumentProcessor initialized")
    
    def process_text(self, text: str, document_id: str, 
                     metadata: Optional[Dict[str, Any]] = None) -> List[Chunk]:
        """Process plain text document"""
        try:
            if metadata is None:
                metadata = {}
            
            metadata.update({
                "document_id": document_id,
                "format": "text",
            })
            
            chunks = self.chunker.chunk_text(text, metadata, document_id)
            logger.info(f"Processed text document {document_id} into {len(chunks)} chunks")
            return chunks
        except Exception as e:
            logger.error(f"Failed to process text document: {str(e)}")
            return []
    
    def process_file(self, file_path: str, document_id: Optional[str] = None,
                     metadata: Optional[Dict[str, Any]] = None) -> List[Chunk]:
        """Process file from path"""
        try:
            path = Path(file_path)
            
            if not path.exists():
                logger.error(f"File not found: {file_path}")
                return []
            
            # Determine file format
            file_format = path.suffix.lstrip(".").lower()
            
            if file_format not in self.SUPPORTED_FORMATS:
                logger.warning(f"Unsupported format: {file_format}")
                return []
            
            # Use filename as document_id if not provided
            if document_id is None:
                document_id = path.stem
            
            # Read file content
            if file_format == "txt":
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
            elif file_format == "md":
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
            else:
                # For PDF and DOCX, placeholder
                logger.warning(f"Full support for {file_format} requires additional libraries")
                return []
            
            # Add file metadata
            if metadata is None:
                metadata = {}
            
            metadata.update({
                "file_path": file_path,
                "file_name": path.name,
                "file_format": file_format,
            })
            
            return self.process_text(content, document_id, metadata)
        except Exception as e:
            logger.error(f"Failed to process file {file_path}: {str(e)}")
            return []
    
    def process_batch(self, documents: List[Dict[str, Any]]) -> List[Chunk]:
        """Process batch of documents"""
        all_chunks = []
        
        for doc in documents:
            if "text" in doc:
                chunks = self.process_text(
                    doc["text"],
                    doc.get("document_id", "unknown"),
                    doc.get("metadata", {})
                )
                all_chunks.extend(chunks)
            elif "file_path" in doc:
                chunks = self.process_file(
                    doc["file_path"],
                    doc.get("document_id"),
                    doc.get("metadata", {})
                )
                all_chunks.extend(chunks)
        
        logger.info(f"Batch processing complete: {len(all_chunks)} total chunks")
        return all_chunks
