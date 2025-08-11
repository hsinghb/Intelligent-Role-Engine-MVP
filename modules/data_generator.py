"""
Synthetic Data Generator Module
Creates realistic enterprise datasets for testing and validation
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import random
import logging

logger = logging.getLogger(__name__)

class SyntheticDataGenerator:
    """
    Synthetic Data Generator for creating realistic enterprise datasets
    
    Implements the methodology from the research paper using Poisson distributions
    and realistic enterprise patterns for validation and testing
    """
    
    def __init__(self):
        """Initialize the Synthetic Data Generator"""
        self._is_healthy = True
        
        # Enterprise organization types and their characteristics
        self.org_types = {
            'startup': {
                'user_count_range': (10, 100),
                'role_count_range': (5, 20),
                'permission_count_range': (50, 200),
                'resource_count_range': (20, 100)
            },
            'medium_business': {
                'user_count_range': (100, 1000),
                'role_count_range': (20, 100),
                'permission_count_range': (200, 1000),
                'resource_count_range': (100, 500)
            },
            'enterprise': {
                'user_count_range': (1000, 10000),
                'role_count_range': (100, 500),
                'permission_count_range': (1000, 5000),
                'resource_count_range': (500, 2000)
            },
            'large_enterprise': {
                'user_count_range': (10000, 50000),
                'role_count_range': (500, 2000),
                'permission_count_range': (5000, 20000),
                'resource_count_range': (2000, 10000)
            }
        }
        
        # Common permission patterns
        self.permission_patterns = {
            'read': ['view', 'access', 'list', 'browse', 'search'],
            'write': ['create', 'update', 'modify', 'edit', 'add'],
            'delete': ['remove', 'delete', 'trash', 'purge'],
            'execute': ['run', 'execute', 'launch', 'start'],
            'admin': ['manage', 'configure', 'administer', 'control']
        }
        
        # Common resource types
        self.resource_types = {
            'database': ['users', 'products', 'orders', 'inventory', 'reports'],
            'file': ['documents', 'images', 'videos', 'archives', 'backups'],
            'application': ['web_app', 'mobile_app', 'desktop_app', 'api', 'service'],
            'network': ['servers', 'routers', 'switches', 'firewalls', 'load_balancers'],
            'security': ['certificates', 'keys', 'tokens', 'policies', 'logs']
        }
    
    def generate_dataset(self, size: int = 1000, org_type: str = 'enterprise') -> Dict[str, Any]:
        """
        Generate synthetic dataset following research paper methodology
        
        Args:
            size: Number of records to generate
            org_type: Type of organization to simulate
            
        Returns:
            Dictionary containing synthetic dataset
        """
        try:
            logger.info(f"Generating synthetic dataset: {size} records for {org_type}")
            
            if org_type not in self.org_types:
                raise ValueError(f"Unsupported organization type: {org_type}")
            
            org_config = self.org_types[org_type]
            
            # Generate base organizational structure
            users = self._generate_users(org_config['user_count_range'])
            roles = self._generate_roles(org_config['role_count_range'])
            permissions = self._generate_permissions(org_config['permission_count_range'])
            resources = self._generate_resources(org_config['resource_count_range'])
            
            # Generate access patterns and relationships
            access_patterns = self._generate_access_patterns(size, users, roles, permissions, resources)
            user_role_assignments = self._generate_user_role_assignments(users, roles)
            role_permission_assignments = self._generate_role_permission_assignments(roles, permissions)
            
            # Generate compliance and risk data
            compliance_data = self._generate_compliance_data(roles, org_type)
            risk_data = self._generate_risk_data(roles, permissions, resources)
            
            dataset = {
                'metadata': {
                    'generation_timestamp': datetime.now().isoformat(),
                    'dataset_size': size,
                    'organization_type': org_type,
                    'organization_config': org_config
                },
                'organizational_structure': {
                    'users': users,
                    'roles': roles,
                    'permissions': permissions,
                    'resources': resources
                },
                'relationships': {
                    'user_role_assignments': user_role_assignments,
                    'role_permission_assignments': role_permission_assignments
                },
                'access_patterns': access_patterns,
                'compliance_data': compliance_data,
                'risk_data': risk_data
            }
            
            logger.info(f"Successfully generated synthetic dataset with {len(users)} users, {len(roles)} roles")
            return dataset
            
        except Exception as e:
            logger.error(f"Error generating synthetic dataset: {str(e)}")
            self._is_healthy = False
            raise
    
    def _generate_users(self, count_range: tuple) -> List[Dict[str, Any]]:
        """Generate synthetic users"""
        try:
            user_count = random.randint(*count_range)
            users = []
            
            departments = ['IT', 'HR', 'Finance', 'Marketing', 'Sales', 'Operations', 'Legal', 'Engineering']
            locations = ['HQ', 'Branch_1', 'Branch_2', 'Remote', 'International']
            
            for i in range(user_count):
                user = {
                    'id': f'user_{i:06d}',
                    'username': f'user{i:04d}',
                    'email': f'user{i:04d}@company.com',
                    'department': random.choice(departments),
                    'location': random.choice(locations),
                    'employee_type': random.choice(['full_time', 'part_time', 'contractor', 'intern']),
                    'hire_date': self._generate_random_date(),
                    'status': random.choice(['active', 'inactive', 'suspended'])
                }
                users.append(user)
            
            return users
            
        except Exception as e:
            logger.error(f"Error generating users: {str(e)}")
            return []
    
    def _generate_roles(self, count_range: tuple) -> List[Dict[str, Any]]:
        """Generate synthetic roles"""
        try:
            role_count = random.randint(*count_range)
            roles = []
            
            role_templates = [
                'Admin', 'Manager', 'User', 'Viewer', 'Editor', 'Analyst',
                'Developer', 'Tester', 'Support', 'Auditor', 'Compliance'
            ]
            
            for i in range(role_count):
                base_template = random.choice(role_templates)
                role = {
                    'id': f'role_{i:06d}',
                    'name': f'{base_template}_{i:04d}',
                    'description': f'{base_template} role for department operations',
                    'category': base_template.lower(),
                    'priority': random.choice(['low', 'medium', 'high', 'critical']),
                    'creation_date': self._generate_random_date(),
                    'status': random.choice(['active', 'inactive', 'deprecated']),
                    'hierarchy_level': random.randint(1, 5)
                }
                roles.append(role)
            
            return roles
            
        except Exception as e:
            logger.error(f"Error generating roles: {str(e)}")
            return []
    
    def _generate_permissions(self, count_range: tuple) -> List[Dict[str, Any]]:
        """Generate synthetic permissions"""
        try:
            permission_count = random.randint(*count_range)
            permissions = []
            
            for i in range(permission_count):
                action = random.choice(list(self.permission_patterns.keys()))
                resource_type = random.choice(list(self.resource_types.keys()))
                resource = random.choice(self.resource_types[resource_type])
                
                permission = {
                    'id': f'perm_{i:06d}',
                    'name': f'{action}_{resource}_{i:04d}',
                    'action': action,
                    'resource': resource,
                    'resource_type': resource_type,
                    'sensitivity': random.choice(['low', 'medium', 'high', 'critical']),
                    'category': f'{action}_{resource_type}',
                    'description': f'Permission to {action} {resource}'
                }
                permissions.append(permission)
            
            return permissions
            
        except Exception as e:
            logger.error(f"Error generating permissions: {str(e)}")
            return []
    
    def _generate_resources(self, count_range: tuple) -> List[Dict[str, Any]]:
        """Generate synthetic resources"""
        try:
            resource_count = random.randint(*count_range)
            resources = []
            
            for i in range(resource_count):
                resource_type = random.choice(list(self.resource_types.keys()))
                base_name = random.choice(self.resource_types[resource_type])
                
                resource = {
                    'id': f'resource_{i:06d}',
                    'name': f'{base_name}_{i:04d}',
                    'type': resource_type,
                    'sensitivity': random.choice(['low', 'medium', 'high', 'critical']),
                    'location': random.choice(['on_premise', 'cloud', 'hybrid']),
                    'access_frequency': random.randint(1, 1000),
                    'last_accessed': self._generate_random_date()
                }
                resources.append(resource)
            
            return resources
            
        except Exception as e:
            logger.error(f"Error generating resources: {str(e)}")
            return []
    
    def _generate_access_patterns(self, size: int, users: List[Dict], 
                                 roles: List[Dict], permissions: List[Dict], 
                                 resources: List[Dict]) -> List[Dict[str, Any]]:
        """Generate synthetic access patterns"""
        try:
            access_patterns = []
            
            for i in range(size):
                user = random.choice(users)
                role = random.choice(roles)
                permission = random.choice(permissions)
                resource = random.choice(resources)
                
                # Generate realistic access patterns using Poisson distribution
                access_frequency = np.random.poisson(5)  # Average 5 accesses per pattern
                time_complexity = np.random.poisson(3)   # Average complexity level
                geographic_complexity = np.random.poisson(2)  # Average geographic spread
                
                pattern = {
                    'id': f'pattern_{i:06d}',
                    'user_id': user['id'],
                    'role_id': role['id'],
                    'permission_id': permission['id'],
                    'resource_id': resource['id'],
                    'access_frequency': access_frequency,
                    'time_complexity': time_complexity,
                    'geographic_complexity': geographic_complexity,
                    'permission_count': random.randint(1, 10),
                    'resource_count': random.randint(1, 5),
                    'timestamp': self._generate_random_date()
                }
                access_patterns.append(pattern)
            
            return access_patterns
            
        except Exception as e:
            logger.error(f"Error generating access patterns: {str(e)}")
            return []
    
    def _generate_user_role_assignments(self, users: List[Dict], roles: List[Dict]) -> List[Dict[str, Any]]:
        """Generate user-role assignments"""
        try:
            assignments = []
            
            # Each user gets 1-3 roles on average
            for user in users:
                num_roles = np.random.poisson(2) + 1  # At least 1 role
                selected_roles = random.sample(roles, min(num_roles, len(roles)))
                
                for role in selected_roles:
                    assignment = {
                        'user_id': user['id'],
                        'role_id': role['id'],
                        'assignment_date': self._generate_random_date(),
                        'assigned_by': random.choice(users)['id'],
                        'status': 'active'
                    }
                    assignments.append(assignment)
            
            return assignments
            
        except Exception as e:
            logger.error(f"Error generating user-role assignments: {str(e)}")
            return []
    
    def _generate_role_permission_assignments(self, roles: List[Dict], permissions: List[Dict]) -> List[Dict[str, Any]]:
        """Generate role-permission assignments"""
        try:
            assignments = []
            
            # Each role gets 5-20 permissions on average
            for role in roles:
                num_permissions = np.random.poisson(12) + 5  # At least 5 permissions
                selected_permissions = random.sample(permissions, min(num_permissions, len(permissions)))
                
                for permission in selected_permissions:
                    assignment = {
                        'role_id': role['id'],
                        'permission_id': permission['id'],
                        'assignment_date': self._generate_random_date(),
                        'assigned_by': random.choice(roles)['id'],
                        'status': 'active'
                    }
                    assignments.append(assignment)
            
            return assignments
            
        except Exception as e:
            logger.error(f"Error generating role-permission assignments: {str(e)}")
            return []
    
    def _generate_compliance_data(self, roles: List[Dict], org_type: str) -> Dict[str, Any]:
        """Generate compliance framework data"""
        try:
            compliance_frameworks = ['SOX', 'GDPR', 'HIPAA', 'PCI-DSS', 'ISO27001']
            
            compliance_data = {}
            for framework in compliance_frameworks:
                framework_data = {
                    'framework': framework,
                    'compliance_score': random.uniform(0.7, 1.0),
                    'last_audit_date': self._generate_random_date(),
                    'next_audit_date': self._generate_future_date(),
                    'violations': [],
                    'recommendations': []
                }
                
                # Generate some violations for realism
                if random.random() < 0.3:  # 30% chance of violations
                    num_violations = random.randint(1, 3)
                    for i in range(num_violations):
                        violation = {
                            'id': f'violation_{framework}_{i}',
                            'description': f'Compliance violation in {framework} framework',
                            'severity': random.choice(['low', 'medium', 'high']),
                            'status': random.choice(['open', 'in_progress', 'resolved'])
                        }
                        framework_data['violations'].append(violation)
                
                compliance_data[framework] = framework_data
            
            return compliance_data
            
        except Exception as e:
            logger.error(f"Error generating compliance data: {str(e)}")
            return {}
    
    def _generate_risk_data(self, roles: List[Dict], permissions: List[Dict], 
                           resources: List[Dict]) -> Dict[str, Any]:
        """Generate risk assessment data"""
        try:
            risk_data = {}
            
            for role in roles:
                # Calculate risk factors based on role characteristics
                permission_count = len([p for p in permissions if p.get('role_id') == role['id']])
                high_sensitivity_permissions = len([p for p in permissions 
                                                 if p.get('role_id') == role['id'] and p.get('sensitivity') in ['high', 'critical']])
                
                risk_score = min((permission_count / 100) + (high_sensitivity_permissions / 20), 1.0)
                
                risk_data[role['id']] = {
                    'risk_score': risk_score,
                    'risk_level': self._categorize_risk_level(risk_score),
                    'risk_factors': {
                        'permission_count': permission_count,
                        'high_sensitivity_permissions': high_sensitivity_permissions,
                        'role_priority': role.get('priority', 'medium'),
                        'hierarchy_level': role.get('hierarchy_level', 1)
                    },
                    'mitigation_recommendations': self._generate_risk_recommendations(risk_score)
                }
            
            return risk_data
            
        except Exception as e:
            logger.error(f"Error generating risk data: {str(e)}")
            return {}
    
    def _generate_random_date(self) -> str:
        """Generate random date within last 2 years"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=730)
        random_days = random.randint(0, 730)
        random_date = start_date + timedelta(days=random_days)
        return random_date.isoformat()
    
    def _generate_future_date(self) -> str:
        """Generate future date within next year"""
        start_date = datetime.now()
        future_days = random.randint(30, 365)
        future_date = start_date + timedelta(days=future_days)
        return future_date.isoformat()
    
    def _categorize_risk_level(self, risk_score: float) -> str:
        """Categorize risk level based on score"""
        if risk_score >= 0.8:
            return 'Critical'
        elif risk_score >= 0.6:
            return 'High'
        elif risk_score >= 0.4:
            return 'Medium'
        elif risk_score >= 0.2:
            return 'Low'
        else:
            return 'Very Low'
    
    def _generate_risk_recommendations(self, risk_score: float) -> List[str]:
        """Generate risk mitigation recommendations"""
        recommendations = []
        
        if risk_score >= 0.8:
            recommendations.extend([
                'Immediate role review required',
                'Consider role splitting',
                'Implement additional monitoring'
            ])
        elif risk_score >= 0.6:
            recommendations.extend([
                'Review role permissions',
                'Consider permission reduction',
                'Implement access reviews'
            ])
        elif risk_score >= 0.4:
            recommendations.extend([
                'Monitor role usage',
                'Regular permission audits',
                'User behavior analysis'
            ])
        
        return recommendations
    
    def get_timestamp(self) -> str:
        """Get current timestamp"""
        return datetime.now().isoformat()
    
    def is_healthy(self) -> bool:
        """Check if the data generator is healthy"""
        return self._is_healthy
