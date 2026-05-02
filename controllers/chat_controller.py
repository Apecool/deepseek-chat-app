from flask import Blueprint, request, jsonify, render_template
from models.chat_model import ChatModel

class ChatController:
    """Controller layer - Handles business logic and routing"""
    
    def __init__(self):
        self.model = ChatModel()
        self.bp = Blueprint('chat', __name__)
        self._register_routes()
    
    def _register_routes(self):
        """Register all routes"""
        self.bp.add_url_rule('/', 'index', self.index)
        self.bp.add_url_rule('/api/chat', 'chat', self.chat, methods=['POST'])
        self.bp.add_url_rule('/api/models', 'models', self.get_models)
        self.bp.add_url_rule('/api/health', 'health', self.health_check)
    
    def index(self):
        """Render the main page"""
        return render_template('index.html')
    
    def chat(self):
        """
        Handle chat requests
        
        Request format:
        {
            "question": "User's question",
            "system_prompt": "Optional system prompt",
            "model": "Optional model selection",
            "temperature": 0.7,
            "max_tokens": 2048
        }
        """
        try:
            # Validate request
            if not request.is_json:
                return jsonify({
                    "success": False,
                    "error": "Request must be JSON format"
                }), 400
            
            data = request.get_json()
            
            if not data or 'question' not in data:
                return jsonify({
                    "success": False,
                    "error": "Please provide a question"
                }), 400
            
            # Extract parameters with defaults
            question = data['question'].strip()
            if not question:
                return jsonify({
                    "success": False,
                    "error": "Question cannot be empty"
                }), 400
            
            system_prompt = data.get('system_prompt')
            model = data.get('model')
            temperature = data.get('temperature')
            max_tokens = data.get('max_tokens')
            
            # Process the question
            result = self.model.ask(
                question=question,
                system_prompt=system_prompt,
                model=model,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            if result['success']:
                return jsonify(result), 200
            else:
                return jsonify(result), 500
                
        except Exception as e:
            return jsonify({
                "success": False,
                "error": f"Internal server error: {str(e)}"
            }), 500
    
    def get_models(self):
        """Get available models"""
        models = self.model.get_available_models()
        return jsonify({
            "success": True,
            "models": models,
            "note": "deepseek-chat and deepseek-reasoner will be deprecated. They now map to deepseek-v4-flash modes."
        })
    
    def health_check(self):
        """Health check endpoint"""
        return jsonify({
            "status": "ok",
            "message": "Service is running",
            "version": "2.0.0",
            "models_available": list(self.model.get_available_models().keys())
        })
        