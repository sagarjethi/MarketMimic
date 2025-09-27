"""
API Configuration for MarketMimic Crypto Trading Simulator
Contains API keys and configuration settings for external services
"""

import os
from typing import Dict, Optional

class APIConfig:
    """
    Configuration class for API keys and settings
    """
    
    def __init__(self):
        """
        Initialize API configuration from environment variables
        """
        # 1inch API Configuration
        self.oneinch_api_key = os.getenv('ONEINCH_API_KEY')
        self.oneinch_base_url = "https://api.1inch.io/v5.0"
        
        # Cerebras AI API Configuration
        self.cerebras_api_key = os.getenv('CEREBRAS_API_KEY')
        self.cerebras_base_url = "https://api.cerebras.ai"
        
        # ASI:One API Configuration (Fetch.ai)
        self.asi_one_api_key = os.getenv('ASI_ONE_API_KEY')
        self.asi_one_base_url = "https://api.asi1.ai/v1"
        
        # AWS Configuration
        self.aws_access_key = os.getenv('AWS_ACCESS_KEY_ID')
        self.aws_secret_key = os.getenv('AWS_SECRET_ACCESS_KEY')
        self.aws_region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
        
        # CoinGecko API (free tier)
        self.coingecko_api_key = os.getenv('COINGECKO_API_KEY')
        self.coingecko_base_url = "https://api.coingecko.com/api/v3"
        
        # Alchemy API for blockchain data
        self.alchemy_api_key = os.getenv('ALCHEMY_API_KEY')
        self.alchemy_base_url = "https://eth-mainnet.g.alchemy.com/v2"
        
        # Infura API for blockchain data
        self.infura_api_key = os.getenv('INFURA_API_KEY')
        self.infura_base_url = "https://mainnet.infura.io/v3"
    
    def get_oneinch_config(self) -> Dict[str, str]:
        """
        Get 1inch API configuration
        
        Returns:
            Dict containing 1inch API settings
        """
        return {
            "api_key": self.oneinch_api_key,
            "base_url": self.oneinch_base_url,
            "headers": {
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
        }
    
    def get_cerebras_config(self) -> Dict[str, str]:
        """
        Get Cerebras AI API configuration
        
        Returns:
            Dict containing Cerebras API settings
        """
        return {
            "api_key": self.cerebras_api_key,
            "base_url": self.cerebras_base_url,
            "headers": {
                "Authorization": f"Bearer {self.cerebras_api_key}",
                "Content-Type": "application/json"
            }
        }
    
    def get_asi_one_config(self) -> Dict[str, str]:
        """
        Get ASI:One API configuration
        
        Returns:
            Dict containing ASI:One API settings
        """
        return {
            "api_key": self.asi_one_api_key,
            "base_url": self.asi_one_base_url,
            "headers": {
                "Authorization": f"Bearer {self.asi_one_api_key}",
                "Content-Type": "application/json"
            }
        }
    
    def get_aws_config(self) -> Dict[str, str]:
        """
        Get AWS configuration
        
        Returns:
            Dict containing AWS settings
        """
        return {
            "access_key": self.aws_access_key,
            "secret_key": self.aws_secret_key,
            "region": self.aws_region
        }
    
    def get_coingecko_config(self) -> Dict[str, str]:
        """
        Get CoinGecko API configuration
        
        Returns:
            Dict containing CoinGecko API settings
        """
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        
        if self.coingecko_api_key:
            headers["x-cg-demo-api-key"] = self.coingecko_api_key
        
        return {
            "api_key": self.coingecko_api_key,
            "base_url": self.coingecko_base_url,
            "headers": headers
        }
    
    def get_alchemy_config(self) -> Dict[str, str]:
        """
        Get Alchemy API configuration
        
        Returns:
            Dict containing Alchemy API settings
        """
        return {
            "api_key": self.alchemy_api_key,
            "base_url": f"{self.alchemy_base_url}/{self.alchemy_api_key}",
            "headers": {
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
        }
    
    def get_infura_config(self) -> Dict[str, str]:
        """
        Get Infura API configuration
        
        Returns:
            Dict containing Infura API settings
        """
        return {
            "api_key": self.infura_api_key,
            "base_url": f"{self.infura_base_url}/{self.infura_api_key}",
            "headers": {
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
        }
    
    def validate_config(self) -> Dict[str, bool]:
        """
        Validate API configuration
        
        Returns:
            Dict containing validation status for each API
        """
        return {
            "oneinch": bool(self.oneinch_api_key),
            "cerebras": bool(self.cerebras_api_key),
            "asi_one": bool(self.asi_one_api_key),
            "aws": bool(self.aws_access_key and self.aws_secret_key),
            "coingecko": True,  # Free tier available
            "alchemy": bool(self.alchemy_api_key),
            "infura": bool(self.infura_api_key)
        }
    
    def get_available_apis(self) -> list:
        """
        Get list of available APIs based on configuration
        
        Returns:
            List of available API names
        """
        validation = self.validate_config()
        return [api for api, available in validation.items() if available]


# Global configuration instance
api_config = APIConfig()


def get_api_config(service: str) -> Optional[Dict[str, str]]:
    """
    Get configuration for a specific API service
    
    Args:
        service: API service name (oneinch, cerebras, aws, coingecko, alchemy, infura)
        
    Returns:
        Dict containing API configuration or None if not available
    """
    config_methods = {
        "oneinch": api_config.get_oneinch_config,
        "cerebras": api_config.get_cerebras_config,
        "asi_one": api_config.get_asi_one_config,
        "aws": api_config.get_aws_config,
        "coingecko": api_config.get_coingecko_config,
        "alchemy": api_config.get_alchemy_config,
        "infura": api_config.get_infura_config
    }
    
    if service in config_methods:
        return config_methods[service]()
    
    return None


def print_config_status():
    """
    Print current API configuration status
    """
    print("=== MarketMimic API Configuration Status ===")
    
    validation = api_config.validate_config()
    available_apis = api_config.get_available_apis()
    
    print(f"Available APIs: {', '.join(available_apis)}")
    print()
    
    for service, available in validation.items():
        status = "✅ Available" if available else "❌ Not configured"
        print(f"{service.upper()}: {status}")
    
    print()
    print("To configure APIs, set the following environment variables:")
    print("- ONEINCH_API_KEY: For 1inch DEX aggregator")
    print("- CEREBRAS_API_KEY: For AI news generation")
    print("- ASI_ONE_API_KEY: For Fetch.ai ASI:One AI agents")
    print("- AWS_ACCESS_KEY_ID: For AWS DynamoDB")
    print("- AWS_SECRET_ACCESS_KEY: For AWS DynamoDB")
    print("- COINGECKO_API_KEY: For crypto price data (optional)")
    print("- ALCHEMY_API_KEY: For blockchain data")
    print("- INFURA_API_KEY: For blockchain data")


if __name__ == "__main__":
    print_config_status()
