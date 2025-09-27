"""
1inch API Utility for MarketMimic Crypto Trading Simulator
Handles balance checking, token swaps, and price data from 1inch API
"""

import requests
import json
from typing import Dict, List, Optional, Any
import time
from decimal import Decimal

class OneInchAPI:
    """
    1inch API client for crypto trading operations
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize 1inch API client
        
        Args:
            api_key: 1inch API key (optional for basic operations)
        """
        self.api_key = api_key
        self.base_url = "https://api.1inch.io/v5.0"
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        
        if api_key:
            self.headers["Authorization"] = f"Bearer {api_key}"
    
    def get_supported_chains(self) -> Dict[str, Any]:
        """
        Get list of supported blockchain networks
        
        Returns:
            Dict containing supported chains
        """
        try:
            response = requests.get(f"{self.base_url}/chains", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching supported chains: {e}")
            return {}
    
    def get_tokens(self, chain_id: int = 1) -> Dict[str, Any]:
        """
        Get list of tokens for a specific chain
        
        Args:
            chain_id: Blockchain network ID (1 for Ethereum mainnet)
            
        Returns:
            Dict containing token information
        """
        try:
            response = requests.get(f"{self.base_url}/{chain_id}/tokens", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching tokens for chain {chain_id}: {e}")
            return {}
    
    def get_token_balance(self, chain_id: int, token_address: str, wallet_address: str) -> Dict[str, Any]:
        """
        Get token balance for a specific wallet
        
        Args:
            chain_id: Blockchain network ID
            token_address: Token contract address
            wallet_address: Wallet address to check balance
            
        Returns:
            Dict containing balance information
        """
        try:
            url = f"{self.base_url}/{chain_id}/balance"
            params = {
                "tokenAddress": token_address,
                "walletAddress": wallet_address
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching balance: {e}")
            return {}
    
    def get_quote(self, chain_id: int, from_token: str, to_token: str, amount: str) -> Dict[str, Any]:
        """
        Get quote for token swap
        
        Args:
            chain_id: Blockchain network ID
            from_token: Source token address
            to_token: Destination token address
            amount: Amount to swap (in wei)
            
        Returns:
            Dict containing quote information
        """
        try:
            url = f"{self.base_url}/{chain_id}/quote"
            params = {
                "fromTokenAddress": from_token,
                "toTokenAddress": to_token,
                "amount": amount
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching quote: {e}")
            return {}
    
    def get_swap_data(self, chain_id: int, from_token: str, to_token: str, 
                     amount: str, from_address: str, slippage: float = 1.0) -> Dict[str, Any]:
        """
        Get swap transaction data
        
        Args:
            chain_id: Blockchain network ID
            from_token: Source token address
            to_token: Destination token address
            amount: Amount to swap (in wei)
            from_address: Wallet address performing swap
            slippage: Slippage tolerance percentage
            
        Returns:
            Dict containing swap transaction data
        """
        try:
            url = f"{self.base_url}/{chain_id}/swap"
            params = {
                "fromTokenAddress": from_token,
                "toTokenAddress": to_token,
                "amount": amount,
                "fromAddress": from_address,
                "slippage": slippage
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching swap data: {e}")
            return {}
    
    def get_token_prices(self, chain_id: int, token_addresses: List[str]) -> Dict[str, Any]:
        """
        Get current prices for multiple tokens
        
        Args:
            chain_id: Blockchain network ID
            token_addresses: List of token contract addresses
            
        Returns:
            Dict containing price information
        """
        try:
            url = f"{self.base_url}/{chain_id}/tokens"
            params = {
                "addresses": ",".join(token_addresses)
            }
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching token prices: {e}")
            return {}
    
    def get_health_check(self) -> Dict[str, Any]:
        """
        Check 1inch API health status
        
        Returns:
            Dict containing health status
        """
        try:
            response = requests.get(f"{self.base_url}/healthcheck", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error checking API health: {e}")
            return {"status": "error", "message": str(e)}
    
    def get_protocols(self, chain_id: int) -> Dict[str, Any]:
        """
        Get supported protocols for a chain
        
        Args:
            chain_id: Blockchain network ID
            
        Returns:
            Dict containing protocol information
        """
        try:
            response = requests.get(f"{self.base_url}/{chain_id}/protocols", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching protocols: {e}")
            return {}
    
    def get_liquidity_sources(self, chain_id: int) -> Dict[str, Any]:
        """
        Get available liquidity sources
        
        Args:
            chain_id: Blockchain network ID
            
        Returns:
            Dict containing liquidity sources
        """
        try:
            response = requests.get(f"{self.base_url}/{chain_id}/liquidity-sources", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching liquidity sources: {e}")
            return {}


class CryptoBalanceManager:
    """
    Manager class for handling crypto balances and portfolio data
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize balance manager
        
        Args:
            api_key: 1inch API key
        """
        self.api = OneInchAPI(api_key)
        self.chain_id = 1  # Ethereum mainnet by default
        
        # Common token addresses
        self.tokens = {
            "ETH": "0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee",
            "USDC": "0xa0b86a33e6c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0",
            "USDT": "0xdac17f958d2ee523a2206206994597c13d831ec7",
            "DAI": "0x6b175474e89094c44da98b954eedeac495271d0f",
            "WETH": "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2"
        }
    
    def get_wallet_balance(self, wallet_address: str, token_address: str = None) -> Dict[str, Any]:
        """
        Get balance for a specific wallet and token
        
        Args:
            wallet_address: Wallet address to check
            token_address: Token address (None for ETH)
            
        Returns:
            Dict containing balance information
        """
        if token_address is None:
            token_address = self.tokens["ETH"]
        
        return self.api.get_token_balance(self.chain_id, token_address, wallet_address)
    
    def get_portfolio_balance(self, wallet_address: str) -> Dict[str, Any]:
        """
        Get complete portfolio balance for a wallet
        
        Args:
            wallet_address: Wallet address to check
            
        Returns:
            Dict containing portfolio information
        """
        portfolio = {}
        
        for token_name, token_address in self.tokens.items():
            balance = self.get_wallet_balance(wallet_address, token_address)
            if balance:
                portfolio[token_name] = balance
        
        return portfolio
    
    def get_token_price(self, token_address: str) -> float:
        """
        Get current price of a token
        
        Args:
            token_address: Token contract address
            
        Returns:
            Token price in USD
        """
        prices = self.api.get_token_prices(self.chain_id, [token_address])
        
        if prices and "tokens" in prices:
            token_data = prices["tokens"].get(token_address, {})
            return float(token_data.get("price", 0))
        
        return 0.0
    
    def calculate_portfolio_value(self, wallet_address: str) -> Dict[str, Any]:
        """
        Calculate total portfolio value in USD
        
        Args:
            wallet_address: Wallet address to analyze
            
        Returns:
            Dict containing portfolio value breakdown
        """
        portfolio = self.get_portfolio_balance(wallet_address)
        total_value = 0.0
        breakdown = {}
        
        for token_name, balance_data in portfolio.items():
            if balance_data and "balance" in balance_data:
                balance = float(balance_data["balance"])
                token_address = self.tokens[token_name]
                price = self.get_token_price(token_address)
                value = balance * price
                
                breakdown[token_name] = {
                    "balance": balance,
                    "price": price,
                    "value": value
                }
                total_value += value
        
        return {
            "total_value": total_value,
            "breakdown": breakdown,
            "wallet_address": wallet_address
        }


# Example usage and testing functions
def test_oneinch_api():
    """
    Test function for 1inch API functionality
    """
    print("Testing 1inch API...")
    
    # Initialize API (without key for basic testing)
    api = OneInchAPI()
    
    # Test health check
    health = api.get_health_check()
    print(f"API Health: {health}")
    
    # Test supported chains
    chains = api.get_supported_chains()
    print(f"Supported chains: {len(chains.get('chains', []))}")
    
    # Test tokens for Ethereum mainnet
    tokens = api.get_tokens(1)
    print(f"Available tokens: {len(tokens.get('tokens', {}))}")
    
    print("1inch API test completed!")


def test_balance_manager():
    """
    Test function for balance manager
    """
    print("Testing Balance Manager...")
    
    # Initialize balance manager
    manager = CryptoBalanceManager()
    
    # Example wallet address (replace with actual address for testing)
    test_wallet = "0x742d35Cc6634C0532925a3b8D4C9db96C4b4d8b6"
    
    # Test portfolio calculation
    portfolio = manager.calculate_portfolio_value(test_wallet)
    print(f"Portfolio value: ${portfolio['total_value']:.2f}")
    
    print("Balance Manager test completed!")


if __name__ == "__main__":
    # Run tests
    test_oneinch_api()
    test_balance_manager()
