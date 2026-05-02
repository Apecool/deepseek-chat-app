from flask import Flask
from config import Config
from controllers.chat_controller import ChatController

def create_app():
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(Config)
    
    # Initialize controller
    chat_controller = ChatController()
    
    # Register blueprints
    app.register_blueprint(chat_controller.bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {"success": False, "error": "Resource not found"}, 404
    
    @app.errorhandler(500)
    def server_error(error):
        return {"success": False, "error": "Internal server error"}, 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    # Check API key
    if not Config.API_KEY or Config.API_KEY == 'your-api-key-here':
        print("⚠️  Please configure your API key!")
        print("📝  Set DEEPSEEK_API_KEY in .env file")
        print("🔑  Get your key at: https://platform.deepseek.com")
    else:
        print("🚀 DeepSeek AI Chat Service Started!")
        print(f"📍  Address: http://localhost:{Config.PORT}")
        print("📮  API Endpoints:")
        print("   - GET  /          Web interface")
        print("   - POST /api/chat  Chat API")
        print("   - GET  /api/models Available models")
        print("   - GET  /api/health Health check")
        print(f"\n🤖  Default Model: {Config.DEFAULT_MODEL}")
        print("💡  Note: deepseek-chat and deepseek-reasoner will be deprecated")
        print("   They now correspond to deepseek-v4-flash modes")
        
        app.run(
            host=Config.HOST,
            port=Config.PORT,
            debug=Config.DEBUG
        )
        