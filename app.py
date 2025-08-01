#!/usr/bin/env python3
"""
Flask web application for ReplitProjectCreator
Provides a beautiful web interface to generate comprehensive project plans
"""

from flask import Flask, render_template, request, jsonify, send_file
import os
import json
from replit_creator import ReplitProjectCreator
import glob

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Initialize the project creator
creator = ReplitProjectCreator()

@app.route('/')
def index():
    """Main page with the project creation form"""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_project():
    """Generate a comprehensive project plan"""
    try:
        data = request.get_json()
        
        project_name = data.get('project_name', '').strip()
        language = data.get('language', '').strip()
        project_type = data.get('project_type', 'web_app').strip()
        description = data.get('description', '').strip()
        
        # Validation
        if not project_name:
            return jsonify({'error': 'Project name is required'}), 400
        if not language:
            return jsonify({'error': 'Programming language is required'}), 400
        
        # Generate the comprehensive prompt
        prompt = creator.generate_comprehensive_prompt(
            project_name, 
            language, 
            project_type, 
            description
        )
        
        # Get the filename that was created
        prompt_filename = f"prompts/{project_name}_{project_type}_{language}_planning_prompt.txt"
        
        return jsonify({
            'success': True,
            'message': f'Comprehensive planning prompt generated successfully!',
            'filename': prompt_filename,
            'prompt_preview': prompt[:500] + '...' if len(prompt) > 500 else prompt,
            'prompt_length': len(prompt)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download a generated prompt file"""
    try:
        file_path = os.path.join('prompts', filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/files')
def list_files():
    """List all generated prompt files"""
    try:
        os.makedirs('prompts', exist_ok=True)
        files = glob.glob('prompts/*.txt')
        file_list = []
        
        for file_path in files:
            filename = os.path.basename(file_path)
            file_size = os.path.getsize(file_path)
            file_list.append({
                'name': filename,
                'size': file_size,
                'path': file_path
            })
        
        return jsonify({'files': file_list})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/view/<filename>')
def view_file(filename):
    """View the contents of a generated prompt file"""
    try:
        file_path = os.path.join('prompts', filename)
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return jsonify({'content': content})
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('prompts', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    print("🚀 Starting ReplitProjectCreator Web Interface...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("✨ The web interface will help you generate comprehensive project plans!")
    
    app.run(debug=True, host='0.0.0.0', port=5000) 