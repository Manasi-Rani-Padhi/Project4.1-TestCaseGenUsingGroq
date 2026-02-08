#!/usr/bin/env python3
"""
Simple test runner for the test case generator
"""

import os
import sys
from test_case_generator import GroqTestCaseGenerator
from dotenv import load_dotenv

def test_generator():
    """Test the test case generator with a sample query"""
    print("🧪 Testing GROQ Test Case Generator")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize the generator
        generator = GroqTestCaseGenerator()
        
        # Test with a sample query
        test_query = "User login functionality with email and password"
        print(f"🔄 Testing with query: {test_query}")
        
        # Generate test cases
        test_cases = generator.generate_test_cases(test_query)
        
        # Display results
        print("\n✅ Test Cases Generated Successfully!")
        print(f"Total Test Cases: {test_cases['summary']['total_test_cases']}")
        
        # Display summary
        summary = test_cases['summary']
        print(f"\n📊 Summary:")
        print(f"  By Priority: {summary['by_priority']}")
        print(f"  By Type: {summary['by_type']}")
        
        # Save test cases
        filename = generator.save_test_cases(test_cases)
        print(f"\n💾 Test cases saved to: {filename}")
        
        # Display first test case
        if test_cases['test_cases']:
            tc = test_cases['test_cases'][0]
            print(f"\n📋 Sample Test Case:")
            print(f"  ID: {tc['id']}")
            print(f"  Title: {tc['title']}")
            print(f"  Priority: {tc['priority']} | Type: {tc['test_type']}")
            print(f"  Description: {tc['description'][:100]}...")
        
        print("\n🎉 Test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = test_generator()
    sys.exit(0 if success else 1)