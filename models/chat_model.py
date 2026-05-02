import requests
import json
from config import Config

class ChatModel:
    """Model layer - Handles API communication"""
    
    def __init__(self):
        self.api_key = Config.API_KEY
        self.api_url = Config.API_URL
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
    
    def ask(self, question, system_prompt=None, model=None, temperature=None, max_tokens=None):
        """
        Send question to DeepSeek API and get response
        
        Args:
            question: User's question
            system_prompt: System prompt for AI behavior
            model: Model to use (deepseek-chat, deepseek-reasoner, deepseek-v4-flash, deepseek-v4-pro)
            temperature: Creativity level (0-2)
            max_tokens: Maximum response length
            
        Returns:
            dict: Response data
        """
        try:
            # Use default values if not specified
            model = model or Config.DEFAULT_MODEL
            temperature = temperature if temperature is not None else Config.DEFAULT_TEMPERATURE
            max_tokens = max_tokens or Config.DEFAULT_MAX_TOKENS
            system_prompt = system_prompt or "You are a helpful AI assistant. Please respond in English."
            
            # Prepare request data
            data = {
                "model": model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": question}
                ],
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": False
            }
            
            # Send request with timeout
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=data,
                timeout=Config.REQUEST_TIMEOUT
            )
            
            # Handle response
            if response.status_code == 200:
                result = response.json()
                return {
                    "success": True,
                    "answer": result['choices'][0]['message']['content'],
                    "model": result.get('model', model),
                    "usage": result.get('usage', {
                        "prompt_tokens": 0,
                        "completion_tokens": 0,
                        "total_tokens": 0
                    })
                }
            else:
                return {
                    "success": False,
                    "error": f"API request failed with status code: {response.status_code}",
                    "details": response.text
                }
                
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Request timeout. Please try again later."
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Network error: {str(e)}"
            }
        except json.JSONDecodeError:
            return {
                "success": False,
                "error": "Invalid response format from API"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }
    
    def get_available_models(self):
        """Get list of available models"""
        return {
            "deepseek-chat": "DeepSeek V4 Flash (Non-thinking mode) - Default",
            "deepseek-reasoner": "DeepSeek V4 Flash (Thinking mode)",
            "deepseek-v4-flash": "DeepSeek V4 Flash - Latest",
            "deepseek-v4-pro": "DeepSeek V4 Pro - Premium"
        }
        