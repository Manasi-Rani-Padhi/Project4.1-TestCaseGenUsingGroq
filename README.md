# GROQ Test Case Generator

A Python-based test case generator that uses the GROQ API to automatically generate comprehensive test cases based on user requirements.

## Features

- 🤖 AI-powered test case generation using GROQ API
- 🌐 Modern web-based user interface
- 📝 Structured JSON output with detailed test cases
- 🎯 Support for different test types (Functional, Integration, Performance, Security, UI)
- 📊 Automatic categorization by priority and test type
- 💾 Save test cases to JSON files
- 🖥️ Interactive command-line interface
- 📱 Responsive design for mobile devices

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**:
   - Add your GROQ API key to the `.env` file:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

## Usage

### Web UI (Recommended)
Start the web application:
```bash
python app.py
```

Then open http://localhost:5000 in your browser.

### Command Line Interface
```bash
python test_case_generator.py
```

### Programmatic Usage
```python
from test_case_generator import GroqTestCaseGenerator

generator = GroqTestCaseGenerator()
test_cases = generator.generate_test_cases("User login functionality")
generator.save_test_cases(test_cases, "login_tests.json")
```

### Testing
```bash
# Test the core functionality
python test_runner.py

# Test the web UI (requires server running)
python test_web_ui.py
```

## Output Format

The generator produces structured JSON with the following format:

```json
{
  "test_cases": [
    {
      "id": "TC001",
      "title": "Test case title",
      "description": "Detailed description",
      "preconditions": ["List of preconditions"],
      "test_steps": [
        {
          "step": 1,
          "action": "Action to perform",
          "expected_result": "Expected outcome"
        }
      ],
      "priority": "High|Medium|Low",
      "test_type": "Functional|Integration|Performance|Security|UI",
      "expected_result": "Overall expected result"
    }
  ],
  "summary": {
    "total_test_cases": 10,
    "by_priority": {"High": 4, "Medium": 4, "Low": 2},
    "by_type": {"Functional": 7, "Integration": 0, "Performance": 0, "Security": 3, "UI": 0}
  }
}
```

## Files

- `test_case_generator.py` - Main generator class and CLI
- `test_runner.py` - Test script for validation
- `requirements.txt` - Python dependencies
- `.env` - Environment configuration (contains API key)

## Example

Input: "User login functionality with email and password"

Output: 10 test cases covering:
- Valid login scenarios
- Invalid credentials
- Edge cases (empty fields, special characters)
- Security considerations (brute force, SQL injection)
- UI validation