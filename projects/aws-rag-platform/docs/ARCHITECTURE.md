# AWS RAG Platform Architecture

## High-Level Overview

The AWS RAG Platform is designed as a modular, production-grade system for building Retrieval-Augmented Generation applications on AWS. It separates concerns into distinct components that can be independently tested, deployed, and scaled.

## Core Components

### 1. Configuration Layer (`config/`)

**Responsibility**: Centralized configuration management using Pydantic

**Key Features**:
- Type-safe configuration with validation
- Environment variable support
- Multi-tier configuration (project, vector store, LLM, document processor)
- Flexible provider selection

**Configuration Classes**:
- `RAGConfig` - Main platform configuration
- `VectorStoreConfig` - Vector database settings
- `LLMConfig` - Language model settings
- `DocumentProcessorConfig` - Document processing settings

### 2. AWS Services Layer (`aws_services/`)

**Responsibility**: Abstraction over AWS service interactions

**Components**:
- `AWSServiceManager` - Central AWS service management and health checks
- `S3Manager` - Document storage and retrieval
- `BedrockManager` - LLM interactions via Bedrock

**Features**:
- Client caching for performance
- Error handling and logging
- Health check capabilities
- CloudWatch metric publishing

### 3. Document Processing (`document_processor/`)

**Responsibility**: Transform raw documents into retrievable chunks

**Components**:
- `DocumentChunker` - Intelligent text chunking with overlap
- `DocumentProcessor` - Multi-format document handling

**Features**:
- Configurable chunk size and overlap
- Metadata preservation
- Multiple format support (txt, md, pdf, docx)
- Batch processing

### 4. Retrieval Layer (`retriever/`)

**Responsibility**: Query vector database and retrieve relevant documents

**Components**:
- `DocumentRetriever` - Vector similarity search interface

**Features**:
- Pluggable vector store backends
- Similarity threshold configuration
- Batch operations support

### 5. Generation Layer (`generator/`)

**Responsibility**: Generate responses using LLM and retrieved context

**Components**:
- `ResponseGenerator` - LLM-based response generation

**Features**:
- Context-aware prompting
- Configurable temperature and token limits
- Response metadata and source tracking

### 6. Orchestration Layer (`orchestrator/`)

**Responsibility**: Coordinate end-to-end RAG pipeline

**Components**:
- `RAGOrchestrator` - Main orchestration engine

**Features**:
- Document ingestion workflow
- Query processing pipeline
- System health monitoring
- CloudWatch integration

## Data Flow

```
User Input (Text/Files)
        │
        ▼
  Document Processor
  (Chunking + Metadata)
        │
        ▼
  Retriever
  (Add to Vector Store)
        │
        ▼
  S3 Backup
  (Persistence)
        │
        ├─── Query Processing ───┐
        │                        │
        │                   Retriever
        │              (Similarity Search)
        │                        │
        │                   Generator
        │              (Context + LLM)
        │                        │
        └─────────────────────────┘
                    │
                    ▼
               Response Object
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
    CloudWatch   S3 Logs   User Output
```

## Deployment Architecture

```
┌────────────────────────────────────────────┐
│          AWS Account                       │
├────────────────────────────────────────────┤
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │     RAG Application (Python)         │ │
│  │  ┌────────────────────────────────┐ │ │
│  │  │  RAG Orchestrator              │ │ │
│  │  │  - Query Processing            │ │ │
│  │  │  - Document Ingestion          │ │ │
│  │  │  - Health Monitoring           │ │ │
│  │  └────────────────────────────────┘ │ │
│  └──────────────────────────────────────┘ │
│           │                 │             │
│    ┌──────▼──────┐  ┌──────▼──────┐     │
│    │             │  │             │     │
│    ▼             ▼  ▼             ▼     │
│  S3 Docs    Bedrock LLM    OpenSearch   │
│  - Documents  - Claude-3   - Vector DB  │
│  - Artifacts  - Responses  - Indexing   │
│    │                           │        │
│    └──────────┬────────────────┘        │
│               │                         │
│               ▼                         │
│         CloudWatch                      │
│         - Metrics                       │
│         - Logs                          │
│         - Alarms                        │
│                                         │
└────────────────────────────────────────────┘
```

## Security Considerations

1. **IAM Roles and Policies**
   - Least privilege principle
   - Service-specific policies
   - CloudFormation managed

2. **Data Encryption**
   - S3 server-side encryption
   - In-transit encryption via TLS
   - Configurable encryption options

3. **Logging and Auditing**
   - CloudTrail for API calls
   - CloudWatch for application logs
   - Structured JSON logging

4. **Network Isolation**
   - VPC endpoint support for AWS services
   - Security group configuration
   - Private subnet deployment option

## Scalability Patterns

### Horizontal Scaling
- Stateless orchestrator design
- Multi-instance deployment
- Load balancer integration

### Vertical Scaling
- Configurable LLM models
- Chunk size optimization
- Batch processing support

### Cost Optimization
- On-demand Bedrock pricing
- S3 lifecycle policies
- Reserved capacity options

## Monitoring and Observability

### Metrics
- Queries processed per minute
- Documents retrieved per query
- Average response time
- Error rates

### Logs
- Application logs (DEBUG to ERROR)
- Access logs for S3
- API call logs via CloudTrail

### Health Checks
- AWS service availability
- Vector store connectivity
- LLM model accessibility
