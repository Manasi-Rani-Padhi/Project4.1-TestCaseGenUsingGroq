#!/usr/bin/env python3
"""
Test Case Generator using GROQ API
"""

import os
import json
import requests
from dotenv import load_dotenv
from typing import Dict, List, Any
import sys


class GroqTestCaseGenerator:
    def __init__(self, api_key: str = ""):
        """
        Initialize the Test Case Generator with GROQ API key
        """
        self.api_key = api_key or os.getenv('GROQ_API_KEY')
        self.base_url = "https://api.groq.com/openai/v1"
        
        if not self.api_key:
            raise ValueError("GROQ API key is required. Please set GROQ_API_KEY environment variable or pass it as parameter.")
    
    def _make_api_request(self, prompt: str, model: str = "llama-3.3-70b-versatile") -> str:
        """
        Make API request to GROQ
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a professional test case generator. Generate comprehensive, well-structured test cases based on the user's requirements. Return only valid JSON format with test cases."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            result = response.json()
            return result['choices'][0]['message']['content']
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"API request failed: {e}")
        except KeyError as e:
            raise Exception(f"Invalid API response format: {e}")
    
    def generate_test_cases(self, query: str, context: str = "") -> Dict[str, Any]:
        """
        Generate test cases based on user query
        """
        prompt = f"""
        Generate comprehensive test cases for the following requirement:
        
        Query: {query}
        
        {f'Additional Context: {context}' if context else ''}
        
        Please provide test cases in the following JSON format:
        {{
            "test_cases": [
                {{
                    "id": "TC001",
                    "title": "Test case title",
                    "description": "Detailed description of what is being tested",
                    "preconditions": ["List of preconditions"],
                    "test_steps": [
                        {{
                            "step": 1,
                            "action": "Action to perform",
                            "expected_result": "Expected outcome"
                        }}
                    ],
                    "priority": "High|Medium|Low",
                    "test_type": "Functional|Integration|Performance|Security|UI",
                    "expected_result": "Overall expected result"
                }}
            ],
            "summary": {{
                "total_test_cases": 1,
                "by_priority": {{"High": 0, "Medium": 0, "Low": 0}},
                "by_type": {{"Functional": 0, "Integration": 0, "Performance": 0, "Security": 0, "UI": 0}}
            }}
        }}
        
        Ensure the test cases are specific, measurable, and actionable.
        """
        
        try:
            response = self._make_api_request(prompt)
            
            # Try to extract JSON from response
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                test_cases = json.loads(json_str)
            else:
                # If no JSON found, wrap in a basic structure
                test_cases = {
                    "test_cases": [
                        {
                            "id": "TC001",
                            "title": "Generated Test Case",
                            "description": response,
                            "preconditions": [],
                            "test_steps": [{"step": 1, "action": "Execute test", "expected_result": response}],
                            "priority": "Medium",
                            "test_type": "Functional",
                            "expected_result": response
                        }
                    ],
                    "summary": {"total_test_cases": 1, "by_priority": {"High": 0, "Medium": 1, "Low": 0}, "by_type": {"Functional": 1, "Integration": 0, "Performance": 0, "Security": 0, "UI": 0}}
                }
            
            return test_cases
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse JSON response: {e}")
    
    def save_test_cases(self, test_cases: Dict[str, Any], filename: str = "") -> str:
        """
        Save test cases to a JSON file
        """
        if not filename:
            filename = f"test_cases_{hash(test_cases.get('query', '')) % 10000}.json" if test_cases.get('query') else "test_cases_generated.json"
        
        with open(filename, 'w') as f:
            json.dump(test_cases, f, indent=2)
        
        return filename


def main():
    """
    Main function to run the test case generator
    """
    print("🧪 GROQ Test Case Generator")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize the generator
        generator = GroqTestCaseGenerator()
        
        # Get user input
        print("\nEnter your test case requirement (or 'quit' to exit):")
        query = input("> ")
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("Goodbye! 👋")
            return
        
        print("\nEnter any additional context (optional, press Enter to skip):")
        context = input("> ") or ""
        
        print(f"\n🔄 Generating test cases for: {query}")
        print("This may take a few moments...")
        
        # Generate test cases
        test_cases = generator.generate_test_cases(query, context)
        test_cases['query'] = query
        
        # Display results
        print("\n✅ Test Cases Generated Successfully!")
        print(f"Total Test Cases: {test_cases['summary']['total_test_cases']}")
        
        # Display summary
        summary = test_cases['summary']
        print(f"\n📊 Summary:")
        print(f"  By Priority: {summary['by_priority']}")
        print(f"  By Type: {summary['by_type']}")
        
        # Ask if user wants to save
        save_choice = input("\n💾 Save test cases to file? (y/n): ").lower()
        if save_choice in ['y', 'yes']:
            filename = input("Enter filename (press Enter for default): ") or ""
            saved_file = generator.save_test_cases(test_cases, filename)
            print(f"📁 Test cases saved to: {saved_file}")
        
        # Display first few test cases
        print(f"\n📋 First 3 Test Cases:")
        for i, tc in enumerate(test_cases['test_cases'][:3], 1):
            print(f"\n{i}. {tc['id']}: {tc['title']}")
            print(f"   Priority: {tc['priority']} | Type: {tc['test_type']}")
            print(f"   Description: {tc['description'][:100]}...")
        
        if len(test_cases['test_cases']) > 3:
            print(f"\n... and {len(test_cases['test_cases']) - 3} more test cases")
    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()