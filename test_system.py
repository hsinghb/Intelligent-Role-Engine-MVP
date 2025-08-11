#!/usr/bin/env python3
"""
Test script for Intelligent Role Engine MVP
Demonstrates core functionality without requiring web interface
"""

import os
import sys
import json
from datetime import datetime

# Add modules to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

def test_mathematical_engine():
    """Test the Mathematical Engine"""
    print("🧮 Testing Mathematical Engine...")
    
    try:
        from mathematical_engine import MathematicalEngine
        
        engine = MathematicalEngine()
        
        # Test role definition
        test_role = {
            'name': 'Test_Admin_Role',
            'permissions': ['read_users', 'write_users', 'delete_users', 'admin_system', 'manage_backups'],
            'resources': ['user_database', 'system_config', 'backup_systems'],
            'users': ['admin1', 'admin2', 'admin3'],
            'hierarchy_depth': 3,
            'required_permissions': ['read_users', 'write_users'],
            'comparison_roles': [
                {'name': 'Similar_Role', 'permissions': ['read_users', 'write_users', 'execute_scripts']}
            ],
            'compliance_frameworks': [
                {'name': 'SOX', 'compliance_score': 0.9, 'weight': 1.0}
            ]
        }
        
        # Calculate all metrics
        results = engine.calculate_all_metrics(test_role)
        
        print("✅ Mathematical Engine Test Results:")
        print(f"   - Total equations processed: {results['calculation_metadata']['equations_processed']}")
        print(f"   - Successful calculations: {results['calculation_metadata']['successful_calculations']}")
        print(f"   - Calculation time: {results['calculation_metadata']['calculation_time_seconds']:.3f}s")
        
        # Show some key metrics
        metrics = results['metrics']
        if 'wsc' in metrics and 'error' not in metrics['wsc']:
            print(f"   - WSC Score: {metrics['wsc']['wsc_score']:.3f}")
        if 'risk' in metrics and 'error' not in metrics['risk']:
            print(f"   - Risk Score: {metrics['risk']['overall_risk_score']:.3f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Mathematical Engine Test Failed: {str(e)}")
        return False

def test_risk_assessment():
    """Test the Risk Assessment Engine"""
    print("\n⚠️  Testing Risk Assessment Engine...")
    
    try:
        from risk_assessment import RiskAssessmentEngine
        
        engine = RiskAssessmentEngine()
        
        # Test role definition
        test_role = {
            'name': 'High_Risk_Role',
            'permissions': ['admin_system', 'delete_users', 'manage_security', 'configure_network'],
            'resources': ['system_config', 'security_policies', 'network_devices'],
            'user_behavior': {
                'failed_logins': 15,
                'unusual_access_times': 8,
                'geographic_anomalies': 3,
                'device_changes': 12
            },
            'temporal_factors': {
                'off_hours_access': 25,
                'weekend_access': 18,
                'holiday_access': 12
            },
            'compliance': {
                'violations': ['Minor violation', 'Access review overdue']
            }
        }
        
        # Assess risk
        risk_assessment = engine.assess_role_risk(test_role)
        
        print("✅ Risk Assessment Test Results:")
        print(f"   - Overall Risk Score: {risk_assessment['overall_risk_score']:.3f}")
        print(f"   - Risk Level: {risk_assessment['risk_level']}")
        print(f"   - Assessment time: {risk_assessment['assessment_metadata']['assessment_time_seconds']:.3f}s")
        
        # Show risk factors
        for factor, score in risk_assessment['risk_factors'].items():
            print(f"   - {factor.replace('_', ' ').title()}: {score:.3f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Risk Assessment Test Failed: {str(e)}")
        return False

def test_role_mining():
    """Test the Role Mining Engine"""
    print("\n⛏️  Testing Role Mining Engine...")
    
    try:
        from role_mining_engine import RoleMiningEngine
        
        engine = RoleMiningEngine()
        
        # Test role definition
        test_role = {
            'name': 'Complex_Role',
            'permissions': ['read_users', 'write_users', 'delete_users', 'read_reports', 'write_reports', 'admin_system'],
            'users': ['user1', 'user2', 'user3', 'user4', 'user5', 'user6', 'user7', 'user8'],
            'resources': ['user_database', 'reports_database', 'system_config'],
            'comparison_roles': [
                {'name': 'Similar_Role_1', 'permissions': ['read_users', 'write_users', 'read_reports']},
                {'name': 'Similar_Role_2', 'permissions': ['admin_system', 'manage_backups']}
            ]
        }
        
        # Generate recommendations
        recommendations = engine.generate_recommendations(test_role)
        
        print("✅ Role Mining Test Results:")
        print(f"   - Total recommendations: {recommendations['recommendation_metadata']['total_recommendations']}")
        print(f"   - Processing time: {recommendations['recommendation_metadata']['processing_time_seconds']:.3f}s")
        
        # Show some recommendations
        strategies = recommendations['recommendations']['optimization_strategies']
        if strategies:
            print(f"   - Optimization strategies found: {len(strategies)}")
            for strategy in strategies[:2]:  # Show first 2
                print(f"     * {strategy['type'].replace('_', ' ').title()}: {strategy['description']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Role Mining Test Failed: {str(e)}")
        return False

def test_synthetic_data_generator():
    """Test the Synthetic Data Generator"""
    print("\n🎲 Testing Synthetic Data Generator...")
    
    try:
        from data_generator import SyntheticDataGenerator
        
        generator = SyntheticDataGenerator()
        
        # Generate small dataset
        dataset = generator.generate_dataset(size=100, org_type='startup')
        
        print("✅ Synthetic Data Generator Test Results:")
        print(f"   - Dataset size: {dataset['metadata']['dataset_size']}")
        print(f"   - Organization type: {dataset['metadata']['organization_type']}")
        print(f"   - Users generated: {len(dataset['organizational_structure']['users'])}")
        print(f"   - Roles generated: {len(dataset['organizational_structure']['roles'])}")
        print(f"   - Permissions generated: {len(dataset['organizational_structure']['permissions'])}")
        print(f"   - Resources generated: {len(dataset['organizational_structure']['resources'])}")
        
        return True
        
    except Exception as e:
        print(f"❌ Synthetic Data Generator Test Failed: {str(e)}")
        return False

def test_performance_benchmarks():
    """Test performance benchmarking"""
    print("\n🚀 Testing Performance Benchmarks...")
    
    try:
        from mathematical_engine import MathematicalEngine
        from role_mining_engine import RoleMiningEngine
        from risk_assessment import RiskAssessmentEngine
        
        math_engine = MathematicalEngine()
        mining_engine = RoleMiningEngine()
        risk_engine = RiskAssessmentEngine()
        
        # Test mathematical engine benchmarking
        math_benchmark = math_engine.benchmark_performance(5000)
        print("✅ Mathematical Engine Benchmark:")
        print(f"   - Dataset sizes tested: {math_benchmark['benchmark_metadata']['dataset_sizes_tested']}")
        print(f"   - Complexity verification: {math_benchmark['benchmark_metadata']['complexity_verification']}")
        
        # Test role mining benchmarking
        mining_benchmark = mining_engine.benchmark_performance(1000)
        print("✅ Role Mining Engine Benchmark:")
        print(f"   - Algorithms tested: {mining_benchmark['benchmark_metadata']['algorithms_tested']}")
        print(f"   - Complexity verification: {mining_benchmark['benchmark_metadata']['complexity_verification']}")
        
        # Test risk assessment benchmarking
        risk_benchmark = risk_engine.benchmark_performance(2000)
        print("✅ Risk Assessment Engine Benchmark:")
        print(f"   - Complexity verification: {risk_benchmark['benchmark_metadata']['complexity_verification']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Performance Benchmarking Test Failed: {str(e)}")
        return False

def test_mathematical_validation():
    """Test mathematical model validation"""
    print("\n🔬 Testing Mathematical Model Validation...")
    
    try:
        from mathematical_engine import MathematicalEngine
        
        engine = MathematicalEngine()
        
        # Validate all equations
        validation = engine.validate_all_equations()
        
        print("✅ Mathematical Model Validation Results:")
        summary = validation['validation_summary']
        print(f"   - Total equations: {summary['total_equations']}")
        print(f"   - Passed: {summary['passed']}")
        print(f"   - Failed: {summary['failed']}")
        print(f"   - Errors: {summary['errors']}")
        print(f"   - Overall status: {validation['validation_metadata']['overall_status']}")
        
        return summary['passed'] == summary['total_equations']
        
    except Exception as e:
        print(f"❌ Mathematical Model Validation Test Failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🧠 Intelligent Role Engine MVP - System Test Suite")
    print("=" * 60)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    test_results = []
    
    # Run all tests
    test_results.append(("Mathematical Engine", test_mathematical_engine()))
    test_results.append(("Risk Assessment", test_risk_assessment()))
    test_results.append(("Role Mining", test_role_mining()))
    test_results.append(("Synthetic Data Generator", test_synthetic_data_generator()))
    test_results.append(("Performance Benchmarks", test_performance_benchmarks()))
    test_results.append(("Mathematical Validation", test_mathematical_validation()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
