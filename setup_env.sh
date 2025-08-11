#!/bin/bash

# Setup script for Intelligent Role Engine MVP
echo "🚀 Setting up Intelligent Role Engine MVP environment..."

# Activate virtual environment
source venv/bin/activate

# Set environment variables
export FLASK_ENV=development
export FLASK_DEBUG=True

# Check if OpenAI API key is set
if [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  Warning: OPENAI_API_KEY environment variable is not set"
    echo "   LLM features will be disabled"
    echo "   To enable LLM features, set your OpenAI API key:"
    echo "   export OPENAI_API_KEY='your-actual-api-key-here'"
else
    echo "✅ OpenAI API key is set - LLM features will be enabled"
fi

echo "✅ Environment setup complete!"
echo "🌐 To run the application: python app.py"
echo "📊 The application will be available at: http://localhost:5002"
echo ""
echo "🔧 Available commands:"
echo "   - python app.py                    # Run the application"
echo "   - python test_system.py            # Run system tests"
echo "   - source venv/bin/activate         # Activate virtual environment"
