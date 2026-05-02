import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # DeepSeek API Configuration
    API_KEY = os.getenv('DEEPSEEK_API_KEY')
    
    # Updated model names (deepseek-v4-flash)
    # deepseek-chat and deepseek-reasoner will be deprecated
    # They now correspond to deepseek-v4-flash modes
    MODELS = {
        'chat': 'deepseek-chat',  # Non-thinking mode of deepseek-v4-flash
        'reasoner': 'deepseek-reasoner',  # Thinking mode of deepseek-v4-flash
        'flash': 'deepseek-v4-flash',  # New model name
        'pro': 'deepseek-v4-pro'  # Pro version
    }
    
    DEFAULT_MODEL = 'deepseek-v4-flash' 
    #API_URL = 'https://api.deepseek.com/v1/chat/completions'
    API_URL = 'https://api.deepseek.com/chat/completions'
    
    # API Settings
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_MAX_TOKENS = 2048
    REQUEST_TIMEOUT = 30
    
    # Server Settings
    HOST = '0.0.0.0'
    PORT = 5000
    DEBUG = True
    