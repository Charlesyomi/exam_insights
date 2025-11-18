import pdfplumber
import re
from collections import Counter
import numpy as np

class DataProcessor:
    """Handles extraction of topics and questions from PDFs"""
    
    def __init__(self):
        # Common engineering course keywords to identify topics
        self.topic_indicators = [
            'chapter', 'section', 'lecture', 'topic', 'unit',
            'equation', 'law', 'theorem', 'principle', 'method'
        ]
        
        # Question type keywords
        self.question_types = {
            'mcq': ['choose', 'select', 'which of the following', 'multiple choice', 'a)', 'b)', 'c)', 'd)'],
            'numerical': ['calculate', 'compute', 'determine', 'find the value', 'solve for'],
            'derivation': ['derive', 'prove', 'show that', 'obtain the expression'],
            'essay': ['explain', 'discuss', 'describe', 'compare', 'analyze', 'evaluate']
        }
    
    def extract_topics_from_slides(self, pdf_path):
        """
        Extract main topics from lecture slides
        Returns: List of topic strings
        """
        topics = []
        topic_counts = Counter()
        
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if not text:
                        continue
                    
                    # Extract lines
                    lines = text.split('\n')
                    
                    for line in lines:
                        line = line.strip()
                        
                        # Skip empty or very short lines
                        if len(line) < 5:
                            continue
                        
                        # Look for topic indicators or headers (usually in caps or title case)
                        if self._is_likely_topic(line):
                            cleaned_topic = self._clean_topic(line)
                            if cleaned_topic:
                                topic_counts[cleaned_topic] += 1
                
                # Get topics that appear multiple times (likely real topics, not noise)
                topics = [topic for topic, count in topic_counts.items() if count >= 1]
                
                # If no topics found with frequency filter, take top 15 by original count
                if len(topics) < 5:
                    topics = [topic for topic, _ in topic_counts.most_common(15)]
                
        except Exception as e:
            print(f"Error extracting topics from slides: {e}")
            return []
        
        return topics[:20]  # Limit to top 20 topics
    
    def _is_likely_topic(self, line):
        """Determine if a line is likely a topic heading"""
        # Check if line is in title case or all caps
        if line.isupper() or line.istitle():
            return True
        
        # Check for topic indicator keywords
        line_lower = line.lower()
        for indicator in self.topic_indicators:
            if indicator in line_lower:
                return True
        
        # Check if line contains common topic patterns
        if re.match(r'^\d+[\.\)]\s+[A-Z]', line):  # "1. Topic" or "1) Topic"
            return True
        
        # Check if line is short enough to be a heading (not a paragraph)
        if len(line.split()) <= 8 and len(line) < 100:
            return True
        
        return False
    
    def _clean_topic(self, topic):
        """Clean and normalize topic text"""
        # Remove numbers, bullets, special chars at start
        topic = re.sub(r'^[\d\.\)\-\•\*\s]+', '', topic)
        
        # Remove common prefixes
        topic = re.sub(r'^(chapter|section|lecture|topic|unit)\s*\d*[:\-\s]*', '', topic, flags=re.IGNORECASE)
        
        # Remove trailing punctuation
        topic = topic.rstrip('.:;,')
        
        # Normalize whitespace
        topic = ' '.join(topic.split())
        
        # Skip if too short or too long
        if len(topic) < 3 or len(topic) > 100:
            return None
        
        return topic
    
    def extract_questions_from_exams(self, pdf_paths):
        """
        Extract questions from past exam papers
        Returns: List of dicts with question metadata
        """
        all_questions = []
        
        for pdf_path in pdf_paths:
            year = self._extract_year_from_filename(pdf_path)
            
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    full_text = ""
                    for page in pdf.pages:
                        text = page.extract_text()
                        if text:
                            full_text += text + "\n"
                    
                    # Split into questions
                    questions = self._split_questions(full_text)
                    
                    for q_text in questions:
                        question_data = {
                            'year': year,
                            'text': q_text,
                            'type': self._classify_question_type(q_text),
                            'marks': self._extract_marks(q_text),
                            'topics': []  # Will be populated later by matching
                        }
                        all_questions.append(question_data)
            
            except Exception as e:
                print(f"Error processing exam {pdf_path}: {e}")
                continue
        
        return all_questions
    
    def _extract_year_from_filename(self, filename):
        """Extract year from filename (e.g., 'exam_2020.pdf' -> 2020)"""
        match = re.search(r'20\d{2}', filename)
        if match:
            return int(match.group())
        return 2020  # Default if not found
    
    def _split_questions(self, text):
        """Split exam text into individual questions"""
        # Look for question numbers like "1.", "Q1)", "Question 1:", etc.
        questions = re.split(r'\n\s*(?:Q(?:uestion)?\s*\d+|(?:^|\n)\d+[\.\)])', text, flags=re.MULTILINE)
        
        # Clean and filter
        questions = [q.strip() for q in questions if len(q.strip()) > 20]
        
        return questions
    
    def _classify_question_type(self, question_text):
        """Classify question type based on keywords"""
        text_lower = question_text.lower()
        
        scores = {}
        for q_type, keywords in self.question_types.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[q_type] = score
        
        # Return type with highest score
        if max(scores.values()) > 0:
            return max(scores, key=scores.get)
        
        return 'essay'  # Default
    
    def _extract_marks(self, question_text):
        """Extract marks allocated to question"""
        # Look for patterns like "[20 marks]", "(15)", "20pts"
        patterns = [
            r'\[(\d+)\s*marks?\]',
            r'\((\d+)\s*marks?\)',
            r'(\d+)\s*marks?',
            r'\[(\d+)\s*pts?\]',
            r'\((\d+)\)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, question_text, re.IGNORECASE)
            if match:
                return int(match.group(1))
        
        return 10  # Default marks
    
    def match_questions_to_topics(self, questions, topics):
        """Match extracted questions to identified topics"""
        for question in questions:
            question['topics'] = []
            q_text_lower = question['text'].lower()
            
            for topic in topics:
                # Check if topic or key words from topic appear in question
                topic_words = set(topic.lower().split())
                
                # Simple keyword matching
                if any(word in q_text_lower for word in topic_words if len(word) > 3):
                    question['topics'].append(topic)
        
        return questions
    
    def get_topic_statistics(self, questions, topics):
        """
        Calculate statistics for each topic based on past questions
        Returns: Dict of topic -> statistics
        """
        from collections import defaultdict
        
        stats = {}
        
        for topic in topics:
            topic_questions = [q for q in questions if topic in q['topics']]
            
            if not topic_questions:
                stats[topic] = {
                    'frequency': 0,
                    'recency_score': 0,
                    'avg_marks': 10,
                    'question_types': {},
                    'years_appeared': []
                }
                continue
            
            # Calculate statistics
            years = [q['year'] for q in topic_questions]
            types = [q['type'] for q in topic_questions]
            marks = [q['marks'] for q in topic_questions]
            
            # Recency score: weighted by how recent the questions are
            current_year = 2024  # Update this
            recency = sum((year - (current_year - 5)) / 5 for year in years) / max(len(years), 1)
            
            stats[topic] = {
                'frequency': len(topic_questions),
                'recency_score': max(0, min(1, recency)),  # Normalize 0-1
                'avg_marks': np.mean(marks) if marks else 10,
                'question_types': dict(Counter(types)),
                'years_appeared': sorted(set(years))
            }
        
        return stats