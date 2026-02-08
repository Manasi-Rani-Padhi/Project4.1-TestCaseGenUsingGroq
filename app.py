#!/usr/bin/env python3
"""
Simple Flask Web UI for GROQ Test Case Generator
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os
import sys
import traceback
from datetime import datetime

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from test_case_generator import GroqTestCaseGenerator
    from dotenv import load_dotenv
    load_dotenv()
except ImportError as e:
    print(f"Import error: {e}")
    print("Make sure all dependencies are installed: pip install -r requirements.txt")

app = Flask(__name__)

# Initialize the test case generator
generator = None
API_AVAILABLE = False

try:
    generator = GroqTestCaseGenerator()
    API_AVAILABLE = True
    print("✅ GROQ API initialized successfully")
except Exception as e:
    print(f"⚠️ Could not initialize GROQ API: {e}")
    print("The app will run but test case generation may not work")

@app.route('/')
def index():
    """Render the main page"""
    try:
        return render_template('index.html')
    except Exception as e:
        return f"Template error: {e}"

@app.route('/generate', methods=['POST'])
def generate_test_cases():
    """Generate test cases API endpoint"""
    try:
        if not API_AVAILABLE or generator is None:
            return jsonify({
                'error': 'GROQ API not available. Please check your API key configuration.'
            }), 500
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data received'}), 400
            
        query = data.get('query', '').strip()
        context = data.get('context', '').strip()
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        print(f"Generating test cases for: {query[:50]}...")
        
        # Generate test cases
        test_cases = generator.generate_test_cases(query, context)
        test_cases['query'] = query
        test_cases['generated_at'] = datetime.now().isoformat()
        
        # Save to file
        filename = f"test_cases_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(test_cases, f, indent=2)
        
        print(f"Generated {len(test_cases['test_cases'])} test cases")
        
        return jsonify({
            'success': True,
            'test_cases': test_cases,
            'filename': filename
        })
        
    except Exception as e:
        print(f"Error generating test cases: {e}")
        print(traceback.format_exc())
        return jsonify({'error': f'Generation failed: {str(e)}'}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download generated test case file"""
    try:
        return send_from_directory('.', filename, as_attachment=True)
    except Exception as e:
        return jsonify({'error': f'Download failed: {str(e)}'}), 404

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'api_available': API_AVAILABLE,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/test')
def test_page():
    """Simple test page"""
    return """
    <h1>Flask App is Running!</h1>
    <p>✅ Basic functionality works</p>
    <p>🔗 Try the <a href="/">main page</a></p>
    <p>🏥 Check <a href="/health">health endpoint</a></p>
    """

if __name__ == '__main__':
    print("🚀 Starting Flask Web UI for Test Case Generator")
    print(f"📊 GROQ API Status: {'Available' if API_AVAILABLE else 'Not Available'}")
    print("🌐 Server will be available at: http://localhost:5000")
    print("🧪 Test page available at: http://localhost:5000/test")
    print("🏥 Health check at: http://localhost:5000/health")
    print("\n💡 If connection issues persist:")
    print("   - Try: http://127.0.0.1:5000")
    print("   - Check firewall settings")
    print("   - Ensure port 5000 is not blocked")
    
    try:
        app.run(debug=False, host='127.0.0.1', port=5000, threaded=True)
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        print("Trying alternative port 5001...")
        try:
            app.run(debug=False, host='127.0.0.1', port=5001, threaded=True)
        except Exception as e2:
            print(f"❌ Failed to start server on port 5001: {e2}")