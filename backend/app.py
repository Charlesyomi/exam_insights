from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from data_processor import DataProcessor
from ml_model import ExamPredictor
import traceback

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize processors
data_processor = DataProcessor()
exam_predictor = ExamPredictor()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'ExamSense API is running'
    })

@app.route('/upload/slides', methods=['POST'])
def upload_slides():
    """
    Upload lecture slides and extract topics
    
    Returns:
        JSON with extracted topics list
    """
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract topics
        topics = data_processor.extract_topics_from_slides(filepath)
        
        # Clean up file (optional - comment out if you want to keep files)
        # os.remove(filepath)
        
        if not topics:
            return jsonify({
                'warning': 'No topics extracted. File might be empty or improperly formatted.',
                'topics': []
            }), 200
        
        return jsonify({
            'success': True,
            'topics': topics,
            'count': len(topics),
            'message': f'Successfully extracted {len(topics)} topics'
        })
    
    except Exception as e:
        print(f"Error in upload_slides: {str(e)}")
        traceback.print_exc()
        return jsonify({
            'error': 'Failed to process slides',
            'details': str(e)
        }), 500

@app.route('/upload/exams', methods=['POST'])
def upload_exams():
    """
    Upload past exam papers and extract questions
    
    Returns:
        JSON with extracted questions and metadata
    """
    try:
        # Check if files are present
        if 'files' not in request.files:
            return jsonify({'error': 'No files provided'}), 400
        
        files = request.files.getlist('files')
        
        if not files or len(files) == 0:
            return jsonify({'error': 'No files selected'}), 400
        
        # Save files and collect paths
        file_paths = []
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                file_paths.append(filepath)
        
        if not file_paths:
            return jsonify({'error': 'No valid PDF files uploaded'}), 400
        
        # Extract questions from all exams
        questions = data_processor.extract_questions_from_exams(file_paths)
        
        # Clean up files (optional)
        # for filepath in file_paths:
        #     os.remove(filepath)
        
        if not questions:
            return jsonify({
                'warning': 'No questions extracted from exam papers.',
                'questions': []
            }), 200
        
        return jsonify({
            'success': True,
            'questions': questions,
            'count': len(questions),
            'files_processed': len(file_paths),
            'message': f'Successfully extracted {len(questions)} questions from {len(file_paths)} exam papers'
        })
    
    except Exception as e:
        print(f"Error in upload_exams: {str(e)}")
        traceback.print_exc()
        return jsonify({
            'error': 'Failed to process exam papers',
            'details': str(e)
        }), 500

@app.route('/predict', methods=['POST'])
def predict_priorities():
    """
    Generate priority study plan
    
    Expected JSON body:
    {
        "topics": ["Topic 1", "Topic 2", ...],
        "confidence": {"Topic 1": 3, "Topic 2": 5, ...},
        "questions": [{year, text, type, marks, topics}, ...],
        "total_hours": 20  // optional
    }
    
    Returns:
        JSON with prioritized study plan
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        topics = data.get('topics', [])
        confidence = data.get('confidence', {})
        questions = data.get('questions', [])
        total_hours = data.get('total_hours')
        
        if not topics:
            return jsonify({'error': 'No topics provided'}), 400
        
        # Match questions to topics
        questions = data_processor.match_questions_to_topics(questions, topics)
        
        # Get topic statistics from past questions
        topic_stats = data_processor.get_topic_statistics(questions, topics)
        
        # Calculate priorities
        priorities = exam_predictor.calculate_priorities(
            topics, 
            topic_stats, 
            confidence
        )
        
        # Generate full study plan
        study_plan = exam_predictor.generate_study_plan(priorities, total_hours)
        
        return jsonify({
            'success': True,
            'study_plan': study_plan,
            'message': 'Study plan generated successfully'
        })
    
    except Exception as e:
        print(f"Error in predict_priorities: {str(e)}")
        traceback.print_exc()
        return jsonify({
            'error': 'Failed to generate predictions',
            'details': str(e)
        }), 500

@app.route('/analyze', methods=['POST'])
def full_analysis():
    """
    Complete analysis endpoint - combines all steps
    
    Expected form data:
    - slides: PDF file
    - exams: Multiple PDF files
    - confidence: JSON string of confidence ratings (optional, will use defaults)
    """
    try:
        # Process slides
        if 'slides' not in request.files:
            return jsonify({'error': 'No slides file provided'}), 400
        
        slides_file = request.files['slides']
        slides_filename = secure_filename(slides_file.filename)
        slides_path = os.path.join(app.config['UPLOAD_FOLDER'], slides_filename)
        slides_file.save(slides_path)
        
        topics = data_processor.extract_topics_from_slides(slides_path)
        
        # Process exams
        if 'exams' not in request.files:
            return jsonify({'error': 'No exam files provided'}), 400
        
        exam_files = request.files.getlist('exams')
        exam_paths = []
        for exam_file in exam_files:
            filename = secure_filename(exam_file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            exam_file.save(filepath)
            exam_paths.append(filepath)
        
        questions = data_processor.extract_questions_from_exams(exam_paths)
        
        # Get confidence ratings (use defaults if not provided)
        import json
        confidence_str = request.form.get('confidence', '{}')
        confidence = json.loads(confidence_str)
        
        # Fill in missing confidence ratings with neutral value (3)
        for topic in topics:
            if topic not in confidence:
                confidence[topic] = 3
        
        # Match questions to topics
        questions = data_processor.match_questions_to_topics(questions, topics)
        
        # Get statistics and predictions
        topic_stats = data_processor.get_topic_statistics(questions, topics)
        priorities = exam_predictor.calculate_priorities(topics, topic_stats, confidence)
        study_plan = exam_predictor.generate_study_plan(priorities)
        
        return jsonify({
            'success': True,
            'topics': topics,
            'questions_count': len(questions),
            'study_plan': study_plan,
            'message': 'Full analysis completed successfully'
        })
    
    except Exception as e:
        print(f"Error in full_analysis: {str(e)}")
        traceback.print_exc()
        return jsonify({
            'error': 'Failed to complete analysis',
            'details': str(e)
        }), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({
        'error': 'File too large',
        'message': 'Maximum file size is 16MB'
    }), 413

@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500

if __name__ == '__main__':
    print("=" * 60)
    print("ExamSense Backend Starting...")
    print("=" * 60)
    print(f"Upload folder: {os.path.abspath(UPLOAD_FOLDER)}")
    print(f"Allowed file types: {ALLOWED_EXTENSIONS}")
    print(f"Max file size: {MAX_FILE_SIZE / (1024*1024)}MB")
    print("=" * 60)
    print("\nAPI Endpoints:")
    print("  GET  /health              - Health check")
    print("  POST /upload/slides       - Upload lecture slides")
    print("  POST /upload/exams        - Upload past exam papers")
    print("  POST /predict             - Generate study priorities")
    print("  POST /analyze             - Full analysis (all-in-one)")
    print("=" * 60)
    print("\nStarting Flask server on http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)