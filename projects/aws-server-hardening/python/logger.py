"""
Logger utility for AWS Server Hardening Framework
"""

import logging
from typing import Optional
from colorama import Fore, Back, Style, init

init(autoreset=True)


class Logger:
    """Custom logger with colored output"""
    
    def __init__(self, name: str, log_file: Optional[str] = None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.DEBUG)
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
        
        console_handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(console_handler)
    
    def info(self, msg: str):
        self.logger.info(f"{Fore.BLUE}{msg}{Style.RESET_ALL}")
    
    def warning(self, msg: str):
        self.logger.warning(f"{Fore.YELLOW}{msg}{Style.RESET_ALL}")
    
    def error(self, msg: str):
        self.logger.error(f"{Fore.RED}{msg}{Style.RESET_ALL}")
    
    def success(self, msg: str):
        self.logger.info(f"{Fore.GREEN}{msg}{Style.RESET_ALL}")
    
    def critical(self, msg: str):
        self.logger.critical(f"{Back.RED}{Fore.WHITE}{msg}{Style.RESET_ALL}")
    
    def debug(self, msg: str):
        self.logger.debug(msg)
