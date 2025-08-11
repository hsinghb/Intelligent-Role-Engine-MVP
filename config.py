"""
Configuration file for Intelligent Role Engine MVP
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration class"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///role_engine.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4')
    OPENAI_MAX_TOKENS = int(os.getenv('OPENAI_MAX_TOKENS', '2000'))
    OPENAI_TEMPERATURE = float(os.getenv('OPENAI_TEMPERATURE', '0.1'))
    
    # Server Configuration
    PORT = int(os.getenv('PORT', '5000'))
    HOST = os.getenv('HOST', '0.0.0.0')
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Performance Configuration
    MAX_WORKERS = int(os.getenv('MAX_WORKERS', '4'))
    TIMEOUT = int(os.getenv('TIMEOUT', '30'))
    
    # Risk Assessment Configuration
    RISK_WEIGHTS = {
        'permission_risk': 0.25,
        'resource_risk': 0.25,
        'user_behavior_risk': 0.20,
        'temporal_risk': 0.15,
        'compliance_risk': 0.15
    }
    
    # Mathematical Engine Configuration
    DEFAULT_WEIGHTS = {
        'permission_count': 0.3,
        'resource_sensitivity': 0.25,
        'user_behavior': 0.2,
        'temporal_factors': 0.15,
        'compliance_alignment': 0.1
    }
    
    # Role Mining Configuration
    MINING_PARAMS = {
        'min_cluster_size': 3,
        'max_cluster_size': 50,
        'similarity_threshold': 0.7,
        'coherence_threshold': 0.6
    }

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Override with production values
    FLASK_DEBUG = False
    SECRET_KEY = os.getenv('SECRET_KEY')  # Must be set in production

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True
    DATABASE_URL = 'sqlite:///:memory:'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on environment"""
    env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
