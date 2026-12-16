"""
Decorators for Cost Governance Platform
"""

import time
import functools
from typing import Callable, Any, TypeVar, cast
from logging import Logger
from ..logger import setup_logger
from ..config import Config


F = TypeVar("F", bound=Callable[..., Any])


def retry_with_backoff(
    max_retries: int = None,
    backoff_factor: int = None,
    logger: Logger = None
) -> Callable[[F], F]:
    """
    Retry decorator with exponential backoff
    
    Args:
        max_retries: Maximum number of retries
        backoff_factor: Backoff factor for exponential backoff
        logger: Logger instance
    
    Returns:
        Decorated function
    """
    max_retries = max_retries or Config.API_MAX_RETRIES
    backoff_factor = backoff_factor or Config.API_RETRY_BACKOFF
    logger = logger or setup_logger(__name__)
    
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    
                    if attempt < max_retries:
                        wait_time = backoff_factor ** (attempt - 1)
                        logger.warning(
                            f"Attempt {attempt}/{max_retries} failed for {func.__name__}: {str(e)}. "
                            f"Retrying in {wait_time}s..."
                        )
                        time.sleep(wait_time)
                    else:
                        logger.error(
                            f"All {max_retries} attempts failed for {func.__name__}: {str(e)}"
                        )
            
            raise last_exception
        
        return cast(F, wrapper)
    
    return decorator


def timing(logger: Logger = None) -> Callable[[F], F]:
    """
    Timing decorator to log execution time
    
    Args:
        logger: Logger instance
    
    Returns:
        Decorated function
    """
    logger = logger or setup_logger(__name__)
    
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                return result
            finally:
                elapsed_time = time.time() - start_time
                logger.info(
                    f"{func.__name__} executed in {elapsed_time:.2f}s"
                )
        
        return cast(F, wrapper)
    
    return decorator


def log_exceptions(logger: Logger = None) -> Callable[[F], F]:
    """
    Decorator to log exceptions
    
    Args:
        logger: Logger instance
    
    Returns:
        Decorated function
    """
    logger = logger or setup_logger(__name__)
    
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Exception in {func.__name__}: {str(e)}", exc_info=True)
                raise
        
        return cast(F, wrapper)
    
    return decorator
