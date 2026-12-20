# AWS RAG Platform

A production-grade Retrieval-Augmented Generation (RAG) platform built on AWS with enterprise-grade features, comprehensive monitoring, and scalable architecture.

## 🚀 Features

- **Multi-Provider LLM Support** - Bedrock, SageMaker, OpenAI integration
- **Vector Store Flexibility** - OpenSearch, Pinecone, Weaviate support
- **Document Processing** - Intelligent chunking with overlap and metadata management
- **Production Ready** - Error handling, logging, monitoring, and health checks
- **Scalable Architecture** - AWS-native services for enterprise deployments
- **Comprehensive Testing** - Unit and integration tests with high coverage
- **Infrastructure as Code** - Terraform for reproducible deployments
- **Full Documentation** - Extensive docs and examples

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                      AWS RAG PLATFORM                              │
└─────────────────────────────────────────────────────────────────────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         │                       │                       │
         ▼                       ▼                       ▼
  ┌────────────────┐    ┌────────────────┐    ┌──────────────────┐
  │   Document     │    │   Retriever    │    │   LLM Models     │
  │  Processor     │    │                │    │                  │
  │  - Chunking    │    │  - Vector DB   │    │  - Bedrock       │
  │  - Metadata    │    │  - Similarity  │    │  - SageMaker     │
  └────────────────┘    └────────────────┘    └──────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌────────────▼─────────────┐
                    │  RAG Orchestrator        │
                    │  - Query Processing      │
                    │  - Context Retrieval     │
                    │  - Response Generation   │
                    └────────────┬─────────────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         │                       │                       │
         ▼                       ▼                       ▼
   ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
   │  CloudWatch  │      │  S3 Storage  │      │  AWS Logs    │
   │  Monitoring  │      │  & Backups   │      │  & Metrics   │
   └──────────────┘      └──────────────┘      └──────────────┘
```

## 📁 Project Structure

```
aws-rag-platform/
├── python/
│   ├── config/                  # Configuration management
│   ├── aws_services/           # AWS service wrappers
│   ├── document_processor/     # Document processing
│   ├── retriever/              # Document retrieval
│   ├── generator/              # Response generation
│   └── orchestrator/           # Main orchestration
├── tests/
│   ├── unit/                   # Unit tests
│   └── integration/            # Integration tests
├── terraform/                  # Infrastructure code
├── docs/                       # Documentation
├── examples/                   # Usage examples
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+, AWS Account, AWS CLI configured, Git

### Installation

```bash
# Clone repository
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-rag-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your AWS configuration
```

## 🧪 Running Tests

```bash
# Unit tests
pytest tests/unit/ -v

# Integration tests
pytest tests/integration/ -v

# All tests with coverage
pytest tests/ -v --cov=python --cov-report=html
```

## 📚 Usage Examples

### Basic RAG Query
```python
from python.config import RAGConfig
from python.orchestrator import RAGOrchestrator

config = RAGConfig(region="us-east-1")
rag = RAGOrchestrator(config)

# Ingest documents
documents = [{
    "text": "Your document content",
    "document_id": "doc_1"
}]
rag.ingest_documents(documents)

# Query
response = rag.query("Your question")
print(response["answer"])
```

### Document Processing
```python
from python.document_processor import DocumentProcessor

processor = DocumentProcessor(chunk_size=1000)
chunks = processor.process_text(
    text="Content here",
    document_id="doc_1"
)
```

### AWS Services
```python
from python.aws_services import AWSServiceManager, BedrockManager

aws_mgr = AWSServiceManager(region="us-east-1")
bedrock = BedrockManager(aws_mgr)

response = bedrock.invoke_model(prompt="Your prompt")
```

## 🔧 Configuration

Configure via `.env`:
```env
AWS_REGION=us-east-1
LLM_PROVIDER=bedrock
LLM_MODEL_ID=anthropic.claude-3-sonnet-20240229
VECTOR_STORE_PROVIDER=opensearch
ENVIRONMENT=dev
```

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Add tests
4. Run `pytest tests/ -v`
5. Commit and push
6. Open Pull Request

## 📄 License

MIT License - see LICENSE file

## 🆘 Support

- 📖 Documentation in [docs](./docs)
- 🐛 Issues on GitHub
- 💬 GitHub Discussions
