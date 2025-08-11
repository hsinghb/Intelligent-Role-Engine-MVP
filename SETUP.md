# Intelligent Role Engine MVP - Setup & Deployment Guide 🚀

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Quick Start](#quick-start)
3. [Detailed Installation](#detailed-installation)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [Testing the System](#testing-the-system)
7. [Troubleshooting](#troubleshooting)
8. [Production Deployment](#production-deployment)
9. [API Documentation](#api-documentation)

## Prerequisites

### System Requirements
- **Operating System**: Linux, macOS, or Windows
- **Python**: 3.8 or higher
- **Memory**: Minimum 4GB RAM (8GB+ recommended)
- **Storage**: 2GB free disk space
- **Network**: Internet access for OpenAI API calls

### Software Dependencies
- Python 3.8+
- pip (Python package manager)
- Git (for cloning the repository)

## Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd RoleIntelligence
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
export FLASK_ENV=development
export FLASK_DEBUG=True
```

### 5. Run the Application
```bash
python app.py
```

### 6. Access the Dashboard
Open your browser and navigate to: `http://localhost:5000`

## Detailed Installation

### Step 1: Environment Setup

#### Option A: Using Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Verify Python version
python --version  # Should be 3.8+
```

#### Option B: Using Conda
```bash
# Create conda environment
conda create -n role_engine python=3.9
conda activate role_engine

# Verify Python version
python --version
```

### Step 2: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Verify installation
python -c "import flask, openai, numpy, pandas, sklearn; print('All dependencies installed successfully!')"
```

### Step 3: OpenAI API Setup

1. **Get API Key**:
   - Visit [OpenAI Platform](https://platform.openai.com/)
   - Sign up or log in
   - Navigate to API Keys section
   - Create a new API key

2. **Set Environment Variable**:
   ```bash
   export OPENAI_API_KEY="sk-your-api-key-here"
   ```

3. **Verify API Key**:
   ```bash
   python -c "import openai; openai.api_key = 'your-key'; print('API key set successfully')"
   ```

### Step 4: Database Setup

The application uses SQLite by default, which requires no additional setup. For production, you can configure other databases:

```bash
# SQLite (default) - no setup required
export DATABASE_URL="sqlite:///role_engine.db"

# PostgreSQL (optional)
export DATABASE_URL="postgresql://user:password@localhost/role_engine"

# MySQL (optional)
export DATABASE_URL="mysql://user:password@localhost/role_engine"
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key-here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production

# Database Configuration
DATABASE_URL=sqlite:///role_engine.db

# Server Configuration
PORT=5000
HOST=0.0.0.0

# Logging Configuration
LOG_LEVEL=INFO

# Performance Configuration
MAX_WORKERS=4
TIMEOUT=30
```

### Configuration Classes

The application uses different configuration classes based on environment:

- **Development**: `DevelopmentConfig` - Debug enabled, detailed logging
- **Production**: `ProductionConfig` - Debug disabled, production settings
- **Testing**: `TestingConfig` - Test-specific settings

Set the environment:
```bash
export FLASK_ENV=development  # or production, testing
```

## Running the Application

### Development Mode

```bash
# Set development environment
export FLASK_ENV=development
export FLASK_DEBUG=True

# Run the application
python app.py
```

### Production Mode

```bash
# Set production environment
export FLASK_ENV=production
export FLASK_DEBUG=False

# Run with Gunicorn (recommended for production)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Flask CLI

```bash
# Set environment variables
export FLASK_APP=app.py
export FLASK_ENV=development

# Run Flask
flask run --host=0.0.0.0 --port=5000
```

## Testing the System

### Automated Test Suite

Run the comprehensive test suite:

```bash
python test_system.py
```

This will test:
- Mathematical Engine
- Risk Assessment Engine
- Role Mining Engine
- Synthetic Data Generator
- Performance Benchmarks
- Mathematical Model Validation

### Manual Testing

1. **Start the application**:
   ```bash
   python app.py
   ```

2. **Access the dashboard**: `http://localhost:5000`

3. **Test role analysis**:
   - Use sample role definitions
   - Input custom role data
   - Verify analysis results

4. **Test synthetic data generation**:
   - Generate datasets of different sizes
   - Verify data structure and quality

5. **Test performance benchmarks**:
   - Run benchmarks on different dataset sizes
   - Verify complexity claims

### API Testing

Test the REST API endpoints:

```bash
# Health check
curl http://localhost:5000/health

# Role analysis
curl -X POST http://localhost:5000/api/analyze_role \
  -H "Content-Type: application/json" \
  -d '{"role_definition": {"name": "test", "permissions": ["read"]}}'

# Generate synthetic data
curl -X POST http://localhost:5000/api/generate_synthetic_data \
  -H "Content-Type: application/json" \
  -d '{"size": 100, "organization_type": "startup"}'

# Run benchmarks
curl -X POST http://localhost:5000/api/benchmark_performance \
  -H "Content-Type: application/json" \
  -d '{"size": 1000}'

# Validate mathematical models
curl http://localhost:5000/api/validate_mathematical_models
```

## Troubleshooting

### Common Issues

#### 1. OpenAI API Errors
```
Error: OpenAI API call failed
```
**Solution**:
- Verify API key is set correctly
- Check API key has sufficient credits
- Ensure internet connectivity

#### 2. Import Errors
```
ModuleNotFoundError: No module named 'sklearn'
```
**Solution**:
```bash
pip install scikit-learn
# or
pip install -r requirements.txt
```

#### 3. Database Errors
```
sqlite3.OperationalError: no such table
```
**Solution**:
- Ensure database tables are created
- Check database permissions
- Verify database URL

#### 4. Port Already in Use
```
Address already in use
```
**Solution**:
```bash
# Find process using port 5000
lsof -i :5000
# Kill the process
kill -9 <PID>
# Or use different port
export PORT=5001
```

### Debug Mode

Enable debug mode for detailed error information:

```bash
export FLASK_DEBUG=True
export LOG_LEVEL=DEBUG
```

### Logs

Check application logs for detailed error information:

```bash
# View logs in real-time
tail -f logs/app.log

# Search for errors
grep -i error logs/app.log
```

## Production Deployment

### Docker Deployment

1. **Create Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

2. **Build and run**:
```bash
docker build -t role-engine .
docker run -p 5000:5000 -e OPENAI_API_KEY=your-key role-engine
```

### Cloud Deployment

#### AWS Deployment
```bash
# Install AWS CLI
pip install awscli

# Deploy to Elastic Beanstalk
eb init role-engine
eb create role-engine-prod
eb deploy
```

#### Heroku Deployment
```bash
# Install Heroku CLI
# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy
git add .
git commit -m "Deploy to production"
heroku create role-engine-app
heroku config:set OPENAI_API_KEY=your-key
git push heroku main
```

### Environment-Specific Configuration

#### Production Environment
```bash
export FLASK_ENV=production
export FLASK_DEBUG=False
export SECRET_KEY=your-production-secret-key
export DATABASE_URL=postgresql://user:pass@host/db
export LOG_LEVEL=WARNING
```

#### Staging Environment
```bash
export FLASK_ENV=staging
export FLASK_DEBUG=False
export DATABASE_URL=postgresql://user:pass@staging-host/db
export LOG_LEVEL=INFO
```

## API Documentation

### Core Endpoints

#### 1. Health Check
```
GET /health
```
Returns system health status and component status.

#### 2. Role Analysis
```
POST /api/analyze_role
Content-Type: application/json

{
  "role_definition": {
    "name": "role_name",
    "permissions": ["perm1", "perm2"],
    "users": ["user1", "user2"],
    "resources": ["resource1", "resource2"]
  }
}
```

#### 3. Synthetic Data Generation
```
POST /api/generate_synthetic_data
Content-Type: application/json

{
  "size": 1000,
  "organization_type": "enterprise"
}
```

#### 4. Performance Benchmarking
```
POST /api/benchmark_performance
Content-Type: application/json

{
  "size": 10000
}
```

#### 5. Mathematical Model Validation
```
GET /api/validate_mathematical_models
```

### Response Formats

All API responses follow this format:
```json
{
  "success": true,
  "data": {...},
  "metadata": {...}
}
```

Error responses:
```json
{
  "success": false,
  "error": "Error description"
}
```

## Performance Optimization

### Database Optimization
- Use connection pooling for production databases
- Implement database indexing for large datasets
- Consider read replicas for heavy read workloads

### Caching
- Implement Redis caching for LLM responses
- Cache mathematical calculations
- Use in-memory caching for frequently accessed data

### Scaling
- Horizontal scaling with load balancers
- Vertical scaling for CPU-intensive operations
- Asynchronous processing for long-running tasks

## Security Considerations

### API Security
- Implement rate limiting
- Use HTTPS in production
- Implement API key authentication
- Validate all input data

### Data Security
- Encrypt sensitive data at rest
- Implement proper access controls
- Regular security audits
- Compliance with data protection regulations

## Monitoring and Maintenance

### Health Monitoring
- Regular health checks
- Performance metrics collection
- Error rate monitoring
- Resource usage tracking

### Backup and Recovery
- Regular database backups
- Configuration backup
- Disaster recovery procedures
- Data retention policies

## Support and Community

### Getting Help
- Check the troubleshooting section
- Review error logs
- Search existing issues
- Create detailed bug reports

### Contributing
- Fork the repository
- Create feature branches
- Submit pull requests
- Follow coding standards

### Documentation
- Keep documentation updated
- Add examples for new features
- Document configuration options
- Maintain API documentation

---

## Quick Reference Commands

```bash
# Start development server
python app.py

# Run tests
python test_system.py

# Install dependencies
pip install -r requirements.txt

# Check system health
curl http://localhost:5000/health

# Generate synthetic data
curl -X POST http://localhost:5000/api/generate_synthetic_data \
  -H "Content-Type: application/json" \
  -d '{"size": 100}'

# Run benchmarks
curl -X POST http://localhost:5000/api/benchmark_performance \
  -H "Content-Type: application/json" \
  -d '{"size": 1000}'
```

For additional support or questions, please refer to the project documentation or create an issue in the repository.
