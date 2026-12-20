#!/usr/bin/env python
"""
Quick Start Script for AWS RAG Platform

This script demonstrates basic usage of the RAG platform.
"""

import sys
from pathlib import Path

# Add parent directory to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import logging
from python.config import RAGConfig
from python.orchestrator import RAGOrchestrator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main function"""
    
    print("=" * 60)
    print("AWS RAG Platform - Quick Start")
    print("=" * 60)
    print()
    
    # Step 1: Initialize configuration
    print("1. Initializing configuration...")
    config = RAGConfig(
        region="us-east-1",
        environment="dev",
        project_name="rag-quickstart"
    )
    print(f"   ✓ Configuration loaded")
    print(f"   - Project: {config.project_name}")
    print(f"   - Environment: {config.environment}")
    print(f"   - Region: {config.region}")
    print()
    
    # Step 2: Initialize RAG Orchestrator
    print("2. Initializing RAG Orchestrator...")
    try:
        rag = RAGOrchestrator(config)
        print("   ✓ RAG Orchestrator initialized")
    except Exception as e:
        print(f"   ✗ Error initializing: {str(e)}")
        print("   Note: AWS credentials may be required for full functionality")
    print()
    
    # Step 3: Health check
    print("3. Performing health check...")
    try:
        health = rag.health_check()
        print(f"   ✓ Health status: {health['status']}")
        print(f"   - Timestamp: {health['timestamp']}")
    except Exception as e:
        print(f"   ✗ Health check failed: {str(e)}")
    print()
    
    # Step 4: Show configuration details
    print("4. Configuration Details:")
    print(f"   LLM Configuration:")
    print(f"   - Provider: {config.llm.provider}")
    print(f"   - Model: {config.llm.model_id}")
    print(f"   - Temperature: {config.llm.temperature}")
    print()
    print(f"   Vector Store Configuration:")
    print(f"   - Provider: {config.vector_store.provider}")
    print(f"   - Index: {config.vector_store.index_name}")
    print(f"   - Similarity Threshold: {config.vector_store.similarity_threshold}")
    print()
    print(f"   Document Processing Configuration:")
    print(f"   - Chunk Size: {config.document_processor.chunk_size}")
    print(f"   - Chunk Overlap: {config.document_processor.chunk_overlap}")
    print()
    
    # Step 5: Next steps
    print("5. Next Steps:")
    print("   - Configure .env file with your AWS credentials")
    print("   - Run tests: pytest tests/ -v")
    print("   - Try the example: python examples/basic_rag_example.py")
    print("   - Deploy infrastructure: cd terraform && terraform apply")
    print()
    
    print("=" * 60)
    print("Quick start complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
