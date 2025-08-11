"""
LLM Engine Module
Handles AI-powered role analysis using OpenAI's API with structured prompt engineering
"""

import os
import json
import logging
from typing import Dict, List, Any, Optional
from openai import OpenAI
from datetime import datetime

logger = logging.getLogger(__name__)

class LLMEngine:
    """
    LLM Engine for intelligent role analysis
    
    Implements the prompt engineering framework from the research paper
    to provide consistent, actionable insights for role optimization
    """
    
    def __init__(self):
        """Initialize the LLM Engine with OpenAI client"""
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.model = "gpt-4"  # Can be configured based on requirements
        self.max_tokens = 2000
        self.temperature = 0.1  # Low temperature for consistent outputs
        
        # Prompt templates for different analysis types
        self.prompt_templates = self._initialize_prompt_templates()
        
        # Health status
        self._is_healthy = True
    
    def _initialize_prompt_templates(self) -> Dict[str, str]:
        """Initialize the systematic prompt templates for role analysis"""
        return {
            'role_evaluation': """
You are an expert Identity and Access Management (IAM) analyst specializing in role optimization and security assessment.

Analyze the following role definition and provide a comprehensive evaluation:

ROLE DEFINITION:
{role_definition}

Please provide your analysis in the following JSON format:
{{
    "excessive_privileges": [
        {{
            "permission": "permission_name",
            "reason": "why this permission is excessive for this role",
            "risk_level": "high|medium|low",
            "recommendation": "specific action to take"
        }}
    ],
    "security_risks": [
        {{
            "risk_type": "type of security risk",
            "description": "detailed description of the risk",
            "probability": "high|medium|low",
            "impact": "high|medium|low",
            "mitigation": "how to address this risk"
        }}
    ],
    "compliance_issues": [
        {{
            "regulation": "applicable regulation",
            "issue": "compliance problem description",
            "severity": "critical|high|medium|low",
            "action_required": "what needs to be done"
        }}
    ],
    "optimization_recommendations": [
        {{
            "category": "permissions|structure|naming",
            "recommendation": "specific optimization suggestion",
            "expected_impact": "what improvement this will bring",
            "implementation_effort": "low|medium|high"
        }}
    ],
    "overall_assessment": {{
        "risk_score": "1-10 scale",
        "efficiency_score": "1-10 scale",
        "compliance_score": "1-10 scale",
        "summary": "brief overall assessment"
    }}
}}

Focus on identifying:
1. Permissions that exceed the role's intended purpose
2. Security vulnerabilities and attack vectors
3. Compliance violations with relevant regulations
4. Opportunities for role consolidation or splitting
5. Naming and organizational improvements

Be specific and actionable in your recommendations.
""",
            
            'risk_assessment': """
You are an IAM security expert conducting a comprehensive risk assessment.

Evaluate the security risks associated with this role:

ROLE DEFINITION:
{role_definition}

Provide your risk assessment in this JSON format:
{{
    "risk_factors": [
        {{
            "factor": "risk factor name",
            "description": "detailed description",
            "probability": "0.0-1.0",
            "impact": "0.0-1.0",
            "risk_score": "calculated risk score",
            "mitigation": "risk mitigation strategy"
        }}
    ],
    "attack_vectors": [
        {{
            "vector": "attack vector description",
            "likelihood": "high|medium|low",
            "potential_damage": "what could be compromised",
            "detection_methods": "how to detect this attack",
            "prevention": "how to prevent this attack"
        }}
    ],
    "compliance_risks": [
        {{
            "regulation": "regulatory framework",
            "risk": "compliance risk description",
            "penalty": "potential penalties",
            "remediation": "how to fix compliance issues"
        }}
    ],
    "overall_risk_score": "calculated overall risk score (0.0-1.0)",
    "risk_level": "critical|high|medium|low",
    "immediate_actions": ["list of immediate actions to take"]
}}
""",
            
            'compliance_check': """
You are an IAM compliance expert evaluating regulatory adherence.

Check this role against relevant compliance frameworks:

ROLE DEFINITION:
{role_definition}

Provide compliance analysis in this JSON format:
{{
    "compliance_frameworks": [
        {{
            "framework": "framework name (SOX, GDPR, HIPAA, etc.)",
            "status": "compliant|non-compliant|requires_review",
            "issues": [
                {{
                    "issue": "compliance issue description",
                    "severity": "critical|high|medium|low",
                    "regulation_reference": "specific regulation reference",
                    "remediation": "how to achieve compliance"
                }}
            ],
            "evidence": "what demonstrates compliance or non-compliance",
            "recommendations": ["specific actions to ensure compliance"]
        }}
    ],
    "audit_trail": {{
        "required_logging": "what needs to be logged",
        "retention_periods": "how long to keep records",
        "access_reviews": "frequency of access reviews needed"
    }},
    "overall_compliance_score": "0-100 percentage",
    "priority_actions": ["ordered list of compliance actions to take"]
}}
"""
        }
    
    def analyze_role(self, role_definition: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform comprehensive role analysis using LLM
        
        Args:
            role_definition: Dictionary containing role information
            
        Returns:
            Dictionary with comprehensive analysis results
        """
        try:
            logger.info(f"Starting LLM analysis for role: {role_definition.get('name', 'Unknown')}")
            
            # Perform different types of analysis
            role_evaluation = self._perform_role_evaluation(role_definition)
            risk_assessment = self._perform_risk_assessment(role_definition)
            compliance_check = self._perform_compliance_check(role_definition)
            
            # Combine results
            analysis_result = {
                'timestamp': datetime.now().isoformat(),
                'role_evaluation': role_evaluation,
                'risk_assessment': risk_assessment,
                'compliance_check': compliance_check,
                'analysis_metadata': {
                    'model_used': self.model,
                    'analysis_type': 'comprehensive_role_analysis',
                    'prompt_version': '1.0'
                }
            }
            
            logger.info("LLM analysis completed successfully")
            return analysis_result
            
        except Exception as e:
            logger.error(f"Error in LLM role analysis: {str(e)}")
            self._is_healthy = False
            raise
    
    def _perform_role_evaluation(self, role_definition: Dict[str, Any]) -> Dict[str, Any]:
        """Perform role evaluation analysis"""
        prompt = self.prompt_templates['role_evaluation'].format(
            role_definition=json.dumps(role_definition, indent=2)
        )
        
        response = self._call_openai_api(prompt)
        return self._parse_json_response(response, 'role_evaluation')
    
    def _perform_risk_assessment(self, role_definition: Dict[str, Any]) -> Dict[str, Any]:
        """Perform security risk assessment"""
        prompt = self.prompt_templates['risk_assessment'].format(
            role_definition=json.dumps(role_definition, indent=2)
        )
        
        response = self._call_openai_api(prompt)
        return self._parse_json_response(response, 'risk_assessment')
    
    def _perform_compliance_check(self, role_definition: Dict[str, Any]) -> Dict[str, Any]:
        """Perform compliance framework check"""
        prompt = self.prompt_templates['compliance_check'].format(
            role_definition=json.dumps(role_definition, indent=2)
        )
        
        response = self._call_openai_api(prompt)
        return self._parse_json_response(response, 'compliance_check')
    
    def _call_openai_api(self, prompt: str) -> str:
        """Make API call to OpenAI"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert IAM analyst providing structured analysis."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"OpenAI API call failed: {str(e)}")
            raise
    
    def _parse_json_response(self, response: str, analysis_type: str) -> Dict[str, Any]:
        """Parse JSON response from LLM, with fallback handling"""
        try:
            # Try to extract JSON from the response
            if '```json' in response:
                json_start = response.find('```json') + 7
                json_end = response.find('```', json_start)
                json_str = response[json_start:json_end].strip()
            else:
                json_str = response.strip()
            
            return json.loads(json_str)
            
        except json.JSONDecodeError as e:
            logger.warning(f"Failed to parse JSON response for {analysis_type}: {str(e)}")
            # Return structured error response
            return {
                'error': 'Failed to parse LLM response',
                'raw_response': response[:500],  # First 500 chars for debugging
                'analysis_type': analysis_type
            }
    
    def is_healthy(self) -> bool:
        """Check if the LLM engine is healthy"""
        return self._is_healthy
    
    def get_analysis_summary(self, analysis_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a summary of the analysis results"""
        try:
            summary = {
                'overall_risk_score': analysis_result.get('risk_assessment', {}).get('overall_risk_score', 'Unknown'),
                'compliance_score': analysis_result.get('compliance_check', {}).get('overall_compliance_score', 'Unknown'),
                'excessive_privileges_count': len(analysis_result.get('role_evaluation', {}).get('excessive_privileges', [])),
                'security_risks_count': len(analysis_result.get('risk_assessment', {}).get('risk_factors', [])),
                'compliance_issues_count': len(analysis_result.get('compliance_check', {}).get('compliance_frameworks', [])),
                'optimization_recommendations_count': len(analysis_result.get('role_evaluation', {}).get('optimization_recommendations', []))
            }
            
            return summary
            
        except Exception as e:
            logger.error(f"Error generating analysis summary: {str(e)}")
            return {'error': 'Failed to generate summary'}
