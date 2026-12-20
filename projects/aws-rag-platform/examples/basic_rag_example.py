"""Basic RAG Platform Example"""

import logging
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "python"))

from config import RAGConfig
from orchestrator import RAGOrchestrator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main example function"""
    
    logger.info("Starting RAG Platform Example")
    
    # Initialize configuration
    config = RAGConfig(
        region="us-east-1",
        environment="dev",
        project_name="rag-example"
    )
    
    logger.info(f"Configuration loaded: {config.project_name}")
    
    # Initialize RAG orchestrator
    rag = RAGOrchestrator(config)
    logger.info("RAG Orchestrator initialized")
    
    # Sample documents to ingest
    sample_documents = [
        {
            "text": """
            AWS Bedrock is a fully managed service that provides access to 
            large language models (LLMs) through an API. It enables you to 
            build and scale generative AI applications with ease.
            """,
            "document_id": "doc_bedrock",
            "metadata": {
                "source": "aws-docs",
                "topic": "bedrock"
            }
        },
        {
            "text": """
            Amazon OpenSearch is a fully managed, open-source search and 
            analytics suite. Use it to perform interactive log analytics, 
            full-text search, and application performance monitoring.
            """,
            "document_id": "doc_opensearch",
            "metadata": {
                "source": "aws-docs",
                "topic": "opensearch"
            }
        },
        {
            "text": """
            Amazon S3 is an object storage service that offers industry-leading 
            scalability, data availability, security, and performance. Store and 
            retrieve any amount of data from anywhere.
            """,
            "document_id": "doc_s3",
            "metadata": {
                "source": "aws-docs",
                "topic": "s3"
            }
        }
    ]
    
    # Ingest documents
    logger.info(f"Ingesting {len(sample_documents)} documents")
    success = rag.ingest_documents(sample_documents)
    
    if success:
        logger.info("Documents ingested successfully")
    else:
        logger.warning("Document ingestion completed with warnings")
    
    # Perform health check
    logger.info("Performing health check")
    health = rag.health_check()
    logger.info(f"Health status: {health['status']}")
    logger.info(f"Components: {health['components']}")
    
    # Example queries
    queries = [
        "What is AWS Bedrock?",
        "Tell me about OpenSearch",
        "How do I use Amazon S3?"
    ]
    
    logger.info("Processing sample queries")
    for query in queries:
        logger.info(f"\nQuery: {query}")
        
        response = rag.query(query, top_k=3)
        
        if response:
            logger.info(f"Answer: {response['answer']}")
            logger.info(f"Sources: {len(response['sources'])} documents")
            logger.info(f"Model: {response['model_id']}")
        else:
            logger.warning("Failed to generate response")
    
    logger.info("Example completed successfully")


if __name__ == "__main__":
    main()
