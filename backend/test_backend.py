"""
Complete Test Suite for ExamSense Backend
Tests all endpoints with generated mock PDFs
"""

import requests
import json
import os
import time

BASE_URL = "http://localhost:5000"

def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def print_success(message):
    """Print success message"""
    print(f"✅ {message}")

def print_error(message):
    """Print error message"""
    print(f"❌ {message}")

def print_info(message):
    """Print info message"""
    print(f"ℹ️  {message}")

def test_health():
    """Test 1: Health Check"""
    print_section("TEST 1: Health Check")
    
    try:
        response = requests.get(f"{BASE_URL}/health")
        
        if response.status_code == 200:
            print_success("Backend is running!")
            print(f"Response: {response.json()}")
            return True
        else:
            print_error(f"Health check failed with status {response.status_code}")
            return False
    
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to backend!")
        print_info("Make sure Flask server is running: python app.py")
        return False
    
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return False

def test_upload_slides():
    """Test 2: Upload Lecture Slides"""
    print_section("TEST 2: Upload Lecture Slides")
    
    slides_path = "test_data/reservoir_engineering_slides.pdf"
    
    if not os.path.exists(slides_path):
        print_error(f"Slides file not found: {slides_path}")
        print_info("Run: python generate_mock_slides.py")
        return False, []
    
    try:
        with open(slides_path, 'rb') as f:
            files = {'file': ('slides.pdf', f, 'application/pdf')}
            response = requests.post(f"{BASE_URL}/upload/slides", files=files)
        
        if response.status_code == 200:
            data = response.json()
            topics = data.get('topics', [])
            
            print_success(f"Extracted {len(topics)} topics from slides")
            print("\nExtracted Topics:")
            for i, topic in enumerate(topics[:10], 1):  # Show first 10
                print(f"  {i}. {topic}")
            
            if len(topics) > 10:
                print(f"  ... and {len(topics) - 10} more")
            
            return True, topics
        
        else:
            print_error(f"Upload failed: {response.json()}")
            return False, []
    
    except Exception as e:
        print_error(f"Error: {str(e)}")
        return False, []

def test_upload_exams():
    """Test 3: Upload Past Exam Papers"""
    print_section("TEST 3: Upload Past Exam Papers")
    
    exam_files = [
        "test_data/exam_2020.pdf",
        "test_data/exam_2021.pdf",
        "test_data/exam_2022.pdf",
        "test_data/exam_2023.pdf",
        "test_data/exam_2024.pdf"
    ]
    
    # Check if files exist
    missing = [f for f in exam_files if not os.path.exists(f)]
    if missing:
        print_error(f"Missing exam files: {missing}")
        print_info("Run: python generate_mock_exams.py")
        return False, []
    
    try:
        files = []
        for exam_path in exam_files:
            files.append(
                ('files', (os.path.basename(exam_path), open(exam_path, 'rb'), 'application/pdf'))
            )
        
        response = requests.post(f"{BASE_URL}/upload/exams", files=files)
        
        # Close file handles
        for _, (_, fh, _) in files:
            fh.close()
        
        if response.status_code == 200:
            data = response.json()
            questions = data.get('questions', [])
            
            print_success(f"Extracted {len(questions)} questions from {len(exam_files)} exam papers")
            
            # Show question distribution by year
            year_counts = {}
            type_counts = {}
            
            for q in questions:
                year = q.get('year', 'Unknown')
                qtype = q.get('type', 'Unknown')
                year_counts[year] = year_counts.get(year, 0) + 1
                type_counts[qtype] = type_counts.get(qtype, 0) + 1
            
            print("\nQuestions by Year:")
            for year in sorted(year_counts.keys()):
                print(f"  {year}: {year_counts[year]} questions")
            
            print("\nQuestion Types:")
            for qtype, count in type_counts.items():
                print(f"  {qtype}: {count}")
            
            # Show sample questions
            print("\nSample Questions:")
            for i, q in enumerate(questions[:3], 1):
                print(f"\n  {i}. [{q['year']}] {q['text'][:80]}...")
                print(f"     Type: {q['type']} | Marks: {q['marks']}")
            
            return True, questions
        
        else:
            print_error(f"Upload failed: {response.json()}")
            return False, []
    
    except Exception as e:
        print_error(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False, []

def test_prediction(topics, questions):
    """Test 4: Generate Study Plan"""
    print_section("TEST 4: Generate Priority Study Plan")
    
    if not topics or not questions:
        print_error("Need topics and questions to test prediction")
        return False
    
    # Create mock confidence ratings
    # Simulate a student who is weak in some areas
    confidence = {}
    weak_topics = ["Darcy's Law", "Diffusivity Equation", "Reservoir Simulation"]
    
    for topic in topics:
        if any(weak in topic for weak in weak_topics):
            confidence[topic] = 2  # Low confidence
        else:
            confidence[topic] = 4  # High confidence
    
    print_info(f"Simulating student with {len(confidence)} topic confidence ratings")
    print_info(f"Weak areas: {', '.join(weak_topics)}")
    
    payload = {
        "topics": topics,
        "confidence": confidence,
        "questions": questions,
        "total_hours": 20
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            json=payload,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            result = response.json()
            study_plan = result['study_plan']
            
            print_success("Study plan generated successfully!")
            
            # Display summary
            print("\n" + "-"*70)
            print("STUDY PLAN SUMMARY")
            print("-"*70)
            
            summary = study_plan['summary']
            print(f"\n📊 Overview:")
            print(f"  Total Topics: {study_plan['total_topics']}")
            print(f"  Recommended Study Time: {study_plan['total_recommended_hours']} hours")
            print(f"  High Priority Topics: {summary['high_priority_count']}")
            print(f"  Critical Topics (>75% exam prob): {summary['critical_count']}")
            print(f"  Average Confidence: {summary['avg_confidence']}/5")
            
            # Display top 5 priorities
            print("\n" + "-"*70)
            print("TOP 5 PRIORITY TOPICS")
            print("-"*70)
            
            for priority in study_plan['high_priority'][:5]:
                print(f"\n🎯 #{priority['rank']} - {priority['topic']}")
                print(f"   Exam Probability: {priority['appearance_probability']}%")
                print(f"   Expected Question: {priority['predicted_question_type'].upper()}")
                print(f"   Your Confidence: {priority['confidence']}/5")
                print(f"   Study Time Needed: {priority['study_time_hours']} hours")
                print(f"   Worth: ~{priority['avg_marks']} marks")
                
                if priority['years_appeared']:
                    print(f"   Appeared in: {', '.join(map(str, priority['years_appeared']))}")
            
            # Display recommendations
            if study_plan['recommendations']:
                print("\n" + "-"*70)
                print("SMART RECOMMENDATIONS")
                print("-"*70)
                
                for rec in study_plan['recommendations']:
                    print(f"\n{rec['message']}")
            
            # Show full priority list summary
            print("\n" + "-"*70)
            print("COMPLETE PRIORITY RANKING")
            print("-"*70)
            print(f"\n{'Rank':<6} {'Topic':<35} {'Prob':<8} {'Type':<12} {'Hours':<6}")
            print("-"*70)
            
            for p in study_plan['priorities'][:15]:  # Show top 15
                print(f"{p['rank']:<6} {p['topic'][:34]:<35} {p['appearance_probability']}%{'':<4} {p['predicted_question_type'][:11]:<12} {p['study_time_hours']:<6}")
            
            if len(study_plan['priorities']) > 15:
                print(f"\n... and {len(study_plan['priorities']) - 15} more topics")
            
            return True
        
        else:
            print_error(f"Prediction failed: {response.json()}")
            return False
    
    except Exception as e:
        print_error(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_full_analysis():
    """Test 5: Full Analysis (All-in-One)"""
    print_section("TEST 5: Full Analysis Endpoint")
    
    slides_path = "test_data/reservoir_engineering_slides.pdf"
    exam_files = [
        "test_data/exam_2020.pdf",
        "test_data/exam_2021.pdf",
        "test_data/exam_2022.pdf",
        "test_data/exam_2023.pdf",
        "test_data/exam_2024.pdf"
    ]
    
    # Check files
    if not os.path.exists(slides_path):
        print_error("Slides file not found")
        return False
    
    if not all(os.path.exists(f) for f in exam_files):
        print_error("Some exam files not found")
        return False
    
    print_info("Testing all-in-one analysis endpoint...")
    
    try:
        # Prepare multipart form data
        files = {
            'slides': ('slides.pdf', open(slides_path, 'rb'), 'application/pdf')
        }
        
        exam_handles = []
        for i, exam_path in enumerate(exam_files):
            fh = open(exam_path, 'rb')
            exam_handles.append(fh)
            files[f'exams'] = (os.path.basename(exam_path), fh, 'application/pdf')
        
        # Mock confidence data
        confidence_data = json.dumps({
            "Darcy's Law": 2,
            "Material Balance": 3,
            "Reservoir Simulation": 2
        })
        
        data = {'confidence': confidence_data}
        
        response = requests.post(
            f"{BASE_URL}/analyze",
            files=files,
            data=data
        )
        
        # Close all file handles
        for fh in exam_handles:
            fh.close()
        files['slides'][1].close()
        
        if response.status_code == 200:
            result = response.json()
            print_success("Full analysis completed!")
            print(f"\n  Topics extracted: {len(result.get('topics', []))}")
            print(f"  Questions processed: {result.get('questions_count', 0)}")
            print(f"  Study plan generated: Yes")
            return True
        
        else:
            print_error(f"Analysis failed: {response.json()}")
            return False
    
    except Exception as e:
        print_error(f"Error: {str(e)}")
        return False

def main():
    """Run complete test suite"""
    print("\n" + "="*70)
    print("  EXAMSENSE BACKEND - COMPLETE TEST SUITE")
    print("="*70)
    
    print_info("This will test all backend functionality with mock PDF files")
    print_info("Make sure the Flask server is running: python app.py\n")
    
    input("Press Enter to start tests...")
    
    results = []
    
    # Test 1: Health Check
    result = test_health()
    results.append(("Health Check", result))
    
    if not result:
        print("\n❌ Backend is not running. Cannot proceed with tests.")
        print("   Start the backend: python app.py")
        return
    
    time.sleep(1)
    
    # Test 2: Upload Slides
    result, topics = test_upload_slides()
    results.append(("Upload Slides", result))
    time.sleep(1)
    
    # Test 3: Upload Exams
    result, questions = test_upload_exams()
    results.append(("Upload Exams", result))
    time.sleep(1)
    
    # Test 4: Prediction
    if topics and questions:
        result = test_prediction(topics, questions)
        results.append(("Generate Study Plan", result))
        time.sleep(1)
    
    # Test 5: Full Analysis
    result = test_full_analysis()
    results.append(("Full Analysis", result))
    
    # Final Summary
    print_section("TEST RESULTS SUMMARY")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    print()
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"  {test_name:<25} {status}")
    
    print("\n" + "-"*70)
    print(f"  Total: {passed}/{total} tests passed")
    print("-"*70)
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! backend is ready for production!")
        print("\n📝 Next Steps:")
        print("   1. Time to build my frontend!")
        print("   2. Test with Dr.Akinsete's reservoir simulation slides and PQs")
        print("   3. Fine-tune ML weights if needed")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()