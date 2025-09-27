"""
ASI:One AI Integration for MarketMimic Crypto Trading Simulator
Enhanced news generation using Fetch.ai's ASI:One platform
"""

import requests
import json
import os
from typing import Dict, List, Optional, Any
from datetime import datetime
import time

class ASIOneNewsGenerator:
    """
    ASI:One powered news generator for crypto market simulation
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize ASI:One news generator
        
        Args:
            api_key: ASI:One API key from Fetch.ai
        """
        self.api_key = api_key or os.getenv('ASI_ONE_API_KEY')
        self.base_url = "https://api.asi1.ai/v1"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        # Available models for different use cases
        self.models = {
            "news": "asi1-mini",           # Balanced performance for news
            "analysis": "asi1-extended",   # Enhanced capabilities for analysis
            "agentic": "asi1-agentic",     # Specialized for agent interactions
            "fast": "asi1-fast"            # Quick responses
        }
    
    def generate_crypto_news(self, market_data: Dict[str, Any], 
                           sentiment: str = "neutral") -> Dict[str, Any]:
        """
        Generate crypto market news using ASI:One AI
        
        Args:
            market_data: Current market data (prices, volumes, etc.)
            sentiment: Market sentiment (bullish, bearish, neutral)
            
        Returns:
            Dict containing generated news article
        """
        try:
            # Create context-aware prompt for news generation
            prompt = self._create_news_prompt(market_data, sentiment)
            
            # Use ASI:One API for news generation
            response = self._call_asi_one_api(
                model=self.models["news"],
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500
            )
            
            if response and "choices" in response:
                content = response["choices"][0]["message"]["content"]
                
                return {
                    "title": self._extract_title(content),
                    "content": content,
                    "sentiment": sentiment,
                    "timestamp": datetime.now().isoformat(),
                    "source": "ASI:One AI",
                    "market_data": market_data,
                    "ai_model": self.models["news"]
                }
            
        except Exception as e:
            print(f"Error generating news with ASI:One: {e}")
            return self._fallback_news(market_data, sentiment)
    
    def analyze_market_sentiment(self, price_data: List[float], 
                               volume_data: List[float]) -> Dict[str, Any]:
        """
        Analyze market sentiment using ASI:One's reasoning capabilities
        
        Args:
            price_data: Historical price data
            volume_data: Historical volume data
            
        Returns:
            Dict containing sentiment analysis
        """
        try:
            # Create analysis prompt
            prompt = f"""
            Analyze the following crypto market data and provide sentiment analysis:
            
            Price Data: {price_data[-10:]}  # Last 10 prices
            Volume Data: {volume_data[-10:]}  # Last 10 volumes
            
            Please provide:
            1. Overall sentiment (bullish/bearish/neutral)
            2. Confidence level (0-100%)
            3. Key factors influencing sentiment
            4. Short-term price prediction
            5. Risk assessment
            """
            
            response = self._call_asi_one_api(
                model=self.models["analysis"],
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=300
            )
            
            if response and "choices" in response:
                analysis = response["choices"][0]["message"]["content"]
                
                return {
                    "sentiment": self._extract_sentiment(analysis),
                    "confidence": self._extract_confidence(analysis),
                    "analysis": analysis,
                    "timestamp": datetime.now().isoformat(),
                    "ai_model": self.models["analysis"]
                }
                
        except Exception as e:
            print(f"Error analyzing sentiment with ASI:One: {e}")
            return {"sentiment": "neutral", "confidence": 50, "error": str(e)}
    
    def generate_trading_signals(self, market_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate AI-powered trading signals using ASI:One
        
        Args:
            market_conditions: Current market conditions and indicators
            
        Returns:
            Dict containing trading signals and recommendations
        """
        try:
            prompt = f"""
            As an expert crypto trading AI, analyze these market conditions and provide trading signals:
            
            Market Conditions: {json.dumps(market_conditions, indent=2)}
            
            Provide:
            1. Trading signal (BUY/SELL/HOLD)
            2. Entry price recommendation
            3. Stop loss level
            4. Take profit targets
            5. Risk level (LOW/MEDIUM/HIGH)
            6. Reasoning for the recommendation
            """
            
            response = self._call_asi_one_api(
                model=self.models["agentic"],
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                max_tokens=400
            )
            
            if response and "choices" in response:
                signal_content = response["choices"][0]["message"]["content"]
                
                return {
                    "signal": self._extract_signal(signal_content),
                    "recommendation": signal_content,
                    "timestamp": datetime.now().isoformat(),
                    "market_conditions": market_conditions,
                    "ai_model": self.models["agentic"]
                }
                
        except Exception as e:
            print(f"Error generating trading signals: {e}")
            return {"signal": "HOLD", "error": str(e)}
    
    def _call_asi_one_api(self, model: str, messages: List[Dict], 
                         temperature: float = 0.7, max_tokens: int = 500) -> Optional[Dict]:
        """
        Make API call to ASI:One
        
        Args:
            model: ASI:One model to use
            messages: List of message objects
            temperature: Response creativity (0-1)
            max_tokens: Maximum tokens in response
            
        Returns:
            API response or None if error
        """
        try:
            url = f"{self.base_url}/chat/completions"
            data = {
                "model": model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            response = requests.post(url, headers=self.headers, json=data, timeout=30)
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"ASI:One API error: {e}")
            return None
    
    def _create_news_prompt(self, market_data: Dict[str, Any], sentiment: str) -> str:
        """
        Create context-aware prompt for news generation
        
        Args:
            market_data: Current market data
            sentiment: Market sentiment
            
        Returns:
            Formatted prompt string
        """
        return f"""
        As a professional crypto market journalist, write a compelling news article about the current market conditions.
        
        Market Data:
        - Current Price: ${market_data.get('price', 'N/A')}
        - 24h Change: {market_data.get('change_24h', 'N/A')}%
        - Volume: ${market_data.get('volume', 'N/A')}
        - Market Cap: ${market_data.get('market_cap', 'N/A')}
        
        Sentiment: {sentiment.upper()}
        
        Write a 150-200 word news article that:
        1. Captures the current market mood
        2. Explains key price movements
        3. Provides context for traders
        4. Uses professional financial journalism tone
        5. Includes relevant market insights
        
        Make it engaging and informative for crypto traders.
        """
    
    def _extract_title(self, content: str) -> str:
        """Extract title from generated content"""
        lines = content.split('\n')
        for line in lines:
            if line.strip() and len(line.strip()) < 100:
                return line.strip()
        return "Crypto Market Update"
    
    def _extract_sentiment(self, analysis: str) -> str:
        """Extract sentiment from analysis"""
        analysis_lower = analysis.lower()
        if "bullish" in analysis_lower:
            return "bullish"
        elif "bearish" in analysis_lower:
            return "bearish"
        else:
            return "neutral"
    
    def _extract_confidence(self, analysis: str) -> int:
        """Extract confidence level from analysis"""
        import re
        confidence_match = re.search(r'(\d+)%', analysis)
        if confidence_match:
            return int(confidence_match.group(1))
        return 50
    
    def _extract_signal(self, content: str) -> str:
        """Extract trading signal from content"""
        content_upper = content.upper()
        if "BUY" in content_upper:
            return "BUY"
        elif "SELL" in content_upper:
            return "SELL"
        else:
            return "HOLD"
    
    def _fallback_news(self, market_data: Dict[str, Any], sentiment: str) -> Dict[str, Any]:
        """Fallback news generation if ASI:One is unavailable"""
        return {
            "title": f"Crypto Market Shows {sentiment.title()} Sentiment",
            "content": f"The crypto market is currently showing {sentiment} sentiment with price at ${market_data.get('price', 'N/A')}.",
            "sentiment": sentiment,
            "timestamp": datetime.now().isoformat(),
            "source": "Fallback Generator",
            "market_data": market_data,
            "ai_model": "fallback"
        }


class ASIOneAgentManager:
    """
    Manager for ASI:One agent interactions in MarketMimic
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize ASI:One agent manager
        
        Args:
            api_key: ASI:One API key
        """
        self.api_key = api_key or os.getenv('ASI_ONE_API_KEY')
        self.news_generator = ASIOneNewsGenerator(api_key)
    
    def create_trading_agent(self, user_preferences: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a personalized trading agent using ASI:One
        
        Args:
            user_preferences: User's trading preferences and risk tolerance
            
        Returns:
            Dict containing agent configuration
        """
        try:
            prompt = f"""
            Create a personalized crypto trading agent based on these preferences:
            
            User Preferences: {json.dumps(user_preferences, indent=2)}
            
            Design an AI agent that:
            1. Matches the user's risk tolerance
            2. Follows their trading style
            3. Provides appropriate recommendations
            4. Adapts to market conditions
            5. Maintains consistent communication style
            
            Provide agent personality, trading strategy, and communication guidelines.
            """
            
            response = self.news_generator._call_asi_one_api(
                model="asi1-agentic",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=600
            )
            
            if response and "choices" in response:
                agent_config = response["choices"][0]["message"]["content"]
                
                return {
                    "agent_config": agent_config,
                    "user_preferences": user_preferences,
                    "created_at": datetime.now().isoformat(),
                    "ai_model": "asi1-agentic"
                }
                
        except Exception as e:
            print(f"Error creating trading agent: {e}")
            return {"error": str(e)}
    
    def get_agent_recommendation(self, market_data: Dict[str, Any], 
                               user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get personalized trading recommendation from AI agent
        
        Args:
            market_data: Current market data
            user_profile: User's trading profile and history
            
        Returns:
            Dict containing personalized recommendation
        """
        try:
            prompt = f"""
            As a personalized crypto trading agent, provide a recommendation for this user:
            
            User Profile: {json.dumps(user_profile, indent=2)}
            Market Data: {json.dumps(market_data, indent=2)}
            
            Provide:
            1. Personalized trading recommendation
            2. Risk assessment based on user profile
            3. Position sizing advice
            4. Timeline for the recommendation
            5. Alternative strategies
            """
            
            response = self.news_generator._call_asi_one_api(
                model="asi1-agentic",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=500
            )
            
            if response and "choices" in response:
                recommendation = response["choices"][0]["message"]["content"]
                
                return {
                    "recommendation": recommendation,
                    "user_profile": user_profile,
                    "market_data": market_data,
                    "timestamp": datetime.now().isoformat(),
                    "ai_model": "asi1-agentic"
                }
                
        except Exception as e:
            print(f"Error getting agent recommendation: {e}")
            return {"error": str(e)}


# Example usage and testing
def test_asi_one_integration():
    """
    Test ASI:One integration functionality
    """
    print("Testing ASI:One Integration...")
    
    # Initialize ASI:One components
    news_generator = ASIOneNewsGenerator()
    agent_manager = ASIOneAgentManager()
    
    # Sample market data
    market_data = {
        "price": 45000,
        "change_24h": 2.5,
        "volume": 2500000000,
        "market_cap": 850000000000
    }
    
    # Test news generation
    print("Generating crypto news...")
    news = news_generator.generate_crypto_news(market_data, "bullish")
    print(f"Generated news: {news.get('title', 'No title')}")
    
    # Test sentiment analysis
    print("Analyzing market sentiment...")
    sentiment = news_generator.analyze_market_sentiment([44000, 44500, 45000], [2000000, 2200000, 2500000])
    print(f"Sentiment: {sentiment.get('sentiment', 'Unknown')}")
    
    # Test trading signals
    print("Generating trading signals...")
    signals = news_generator.generate_trading_signals(market_data)
    print(f"Trading signal: {signals.get('signal', 'Unknown')}")
    
    print("ASI:One integration test completed!")


if __name__ == "__main__":
    test_asi_one_integration()
