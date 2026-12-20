"""Bedrock Manager for LLM interactions"""

import logging
import json
from typing import Optional, Dict, Any, List
from botocore.exceptions import ClientError
from .aws_manager import AWSServiceManager

logger = logging.getLogger(__name__)


class BedrockManager:
    """Manages AWS Bedrock LLM operations"""
    
    def __init__(self, aws_manager: AWSServiceManager, model_id: str = "anthropic.claude-3-sonnet-20240229"):
        """Initialize Bedrock Manager"""
        self.aws_manager = aws_manager
        self.bedrock_client = aws_manager.get_bedrock_runtime_client()
        self.model_id = model_id
        logger.info(f"Bedrock Manager initialized with model: {model_id}")
    
    def invoke_model(self, prompt: str, temperature: float = 0.7, 
                     max_tokens: int = 2048, system: Optional[str] = None) -> Optional[str]:
        """Invoke Bedrock model"""
        try:
            messages = []
            
            if system:
                # For Claude 3, system is part of messages
                pass
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            body = {
                "messages": messages,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "anthropic_version": "bedrock-2023-06-01",
            }
            
            if system:
                body["system"] = system
            
            response = self.bedrock_client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(body)
            )
            
            result = json.loads(response["body"].read())
            text = result["content"][0]["text"]
            
            logger.debug(f"Model invocation successful. Input tokens: {result.get('usage', {}).get('input_tokens')}")
            return text
        except ClientError as e:
            logger.error(f"Failed to invoke model: {str(e)}")
            return None
    
    def invoke_model_with_context(self, prompt: str, context: str, 
                                  temperature: float = 0.7,
                                  max_tokens: int = 2048) -> Optional[str]:
        """Invoke model with context (for RAG)"""
        system = f"""You are a helpful assistant. Use the following context to answer the question.

Context:
{context}

Please provide a clear and accurate answer based on the context provided."""
        
        return self.invoke_model(prompt, temperature, max_tokens, system)
    
    def list_available_models(self) -> List[Dict[str, Any]]:
        """List available Bedrock models"""
        try:
            bedrock = self.aws_manager.get_bedrock_client()
            response = bedrock.list_foundation_models()
            
            models = []
            for model in response.get("modelSummaries", []):
                models.append({
                    "model_id": model["modelId"],
                    "provider": model["provider"],
                    "name": model["modelName"],
                })
            
            logger.info(f"Listed {len(models)} available models")
            return models
        except ClientError as e:
            logger.error(f"Failed to list models: {str(e)}")
            return []
    
    def set_model(self, model_id: str) -> bool:
        """Set the model to use for invocations"""
        try:
            self.model_id = model_id
            logger.info(f"Set Bedrock model to: {model_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to set model: {str(e)}")
            return False
