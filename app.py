#!/usr/bin/env python3
"""
Intelligent Role Engine MVP - Main Application
Main entry point for the Flask web application
"""

import os
from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///role_engine.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# Import modules after app initialization
from modules.llm_engine import LLMEngine
from modules.mathematical_engine import MathematicalEngine
from modules.role_mining_engine import RoleMiningEngine
from modules.risk_assessment import RiskAssessmentEngine
from modules.data_generator import SyntheticDataGenerator

# Initialize core engines (only if OpenAI API key is available)
llm_engine = None
math_engine = MathematicalEngine()
role_mining_engine = RoleMiningEngine()
risk_engine = RiskAssessmentEngine()
data_generator = SyntheticDataGenerator()

# Initialize LLM engine only if API key is available
if os.getenv('OPENAI_API_KEY'):
    try:
        llm_engine = LLMEngine()
        logger.info("LLM Engine initialized successfully")
    except Exception as e:
        logger.warning(f"LLM Engine initialization failed: {e}")
        llm_engine = None
else:
    logger.warning("OpenAI API key not found. LLM features will be disabled.")

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/analyze_role', methods=['POST'])
def analyze_role():
    """API endpoint for role analysis"""
    try:
        data = request.get_json()
        role_definition = data.get('role_definition', {})
        
        # Perform comprehensive role analysis
        analysis_result = {
            'mathematical_metrics': math_engine.calculate_all_metrics(role_definition),
            'risk_assessment': risk_engine.assess_role_risk(role_definition),
            'optimization_recommendations': role_mining_engine.generate_recommendations(role_definition)
        }
        
        # Add LLM analysis if available
        if llm_engine:
            try:
                analysis_result['llm_analysis'] = llm_engine.analyze_role(role_definition)
            except Exception as e:
                logger.warning(f"LLM analysis failed: {e}")
                analysis_result['llm_analysis'] = {'error': 'LLM analysis unavailable'}
        else:
            analysis_result['llm_analysis'] = {'message': 'LLM features disabled - no API key'}
        
        return jsonify({
            'success': True,
            'analysis': analysis_result
        })
    
    except Exception as e:
        logger.error(f"Error in role analysis: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/generate_synthetic_data', methods=['POST'])
def generate_synthetic_data():
    """API endpoint for generating synthetic datasets"""
    try:
        data = request.get_json()
        dataset_size = data.get('size', 1000)
        organization_type = data.get('organization_type', 'enterprise')
        
        synthetic_data = data_generator.generate_dataset(
            size=dataset_size,
            org_type=organization_type
        )
        
        return jsonify({
            'success': True,
            'data': synthetic_data,
            'metadata': {
                'size': dataset_size,
                'organization_type': organization_type,
                'generation_timestamp': data_generator.get_timestamp()
            }
        })
    
    except Exception as e:
        logger.error(f"Error generating synthetic data: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/benchmark_performance', methods=['POST'])
def benchmark_performance():
    """API endpoint for performance benchmarking"""
    try:
        data = request.get_json()
        dataset_size = data.get('size', 1000)
        
        benchmark_results = {
            'mathematical_engine': math_engine.benchmark_performance(dataset_size),
            'role_mining_engine': role_mining_engine.benchmark_performance(dataset_size),
            'risk_assessment_engine': risk_engine.benchmark_performance(dataset_size)
        }
        
        return jsonify({
            'success': True,
            'benchmarks': benchmark_results
        })
    
    except Exception as e:
        logger.error(f"Error in performance benchmarking: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/validate_mathematical_models', methods=['GET'])
def validate_mathematical_models():
    """API endpoint for validating mathematical models against research paper"""
    try:
        validation_results = math_engine.validate_all_equations()
        
        return jsonify({
            'success': True,
            'validation': validation_results
        })
    
    except Exception as e:
        logger.error(f"Error in mathematical model validation: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'components': {
            'llm_engine': llm_engine.is_healthy(),
            'mathematical_engine': math_engine.is_healthy(),
            'role_mining_engine': role_mining_engine.is_healthy(),
            'risk_assessment_engine': risk_engine.is_healthy()
        }
    })

if __name__ == '__main__':
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Run the application
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5002)),
        debug=debug_mode
    )
