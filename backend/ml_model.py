import numpy as np
import pandas as pd
from collections import Counter

class ExamPredictor:
    """Predicts exam topics and generates priority study plan"""
    
    def __init__(self):
        # Weights for priority calculation
        self.weights = {
            'frequency': 0.35,
            'recency': 0.25,
            'weakness': 0.30,
            'marks': 0.10
        }
        
        # Question type difficulty multipliers
        self.type_difficulty = {
            'derivation': 2.0,
            'numerical': 1.5,
            'essay': 1.3,
            'mcq': 1.0
        }
        
        # Study time estimates (hours per difficulty point)
        self.study_time_base = {
            'derivation': 2.5,
            'numerical': 2.0,
            'essay': 1.5,
            'mcq': 1.0
        }
    
    def calculate_priorities(self, topics, topic_stats, student_confidence, slide_count=None):
        """
        Calculate priority scores for each topic
        
        Args:
            topics: List of topic names
            topic_stats: Dict of topic statistics from past exams
            student_confidence: Dict of topic -> confidence (1-5)
            slide_count: Optional dict of topic -> number of slides
        
        Returns:
            List of dicts with priority information, sorted by priority
        """
        priorities = []
        
        # Normalize factors for scoring
        max_frequency = max([topic_stats.get(t, {}).get('frequency', 0) for t in topics]) or 1
        max_marks = max([topic_stats.get(t, {}).get('avg_marks', 0) for t in topics]) or 1
        
        for topic in topics:
            stats = topic_stats.get(topic, {
                'frequency': 0,
                'recency_score': 0,
                'avg_marks': 10,
                'question_types': {},
                'years_appeared': []
            })
            
            confidence = student_confidence.get(topic, 3)
            
            # Calculate normalized scores (0-1 range)
            frequency_score = stats['frequency'] / max_frequency
            recency_score = stats['recency_score']
            weakness_score = (6 - confidence) / 5  # Invert confidence to weakness
            marks_score = stats['avg_marks'] / max_marks
            
            # Calculate weighted priority score
            priority_score = (
                self.weights['frequency'] * frequency_score +
                self.weights['recency'] * recency_score +
                self.weights['weakness'] * weakness_score +
                self.weights['marks'] * marks_score
            )
            
            # Predict most likely question type
            predicted_type = self._predict_question_type(stats['question_types'])
            
            # Apply type difficulty multiplier
            priority_score *= self.type_difficulty.get(predicted_type, 1.0)
            
            # Calculate exam appearance probability
            appearance_prob = self._calculate_appearance_probability(
                stats['frequency'],
                stats['recency_score'],
                len(stats['years_appeared'])
            )
            
            # Calculate recommended study time
            study_time = self._calculate_study_time(
                predicted_type,
                confidence,
                stats['avg_marks']
            )
            
            priorities.append({
                'topic': topic,
                'priority_score': round(priority_score, 3),
                'appearance_probability': round(appearance_prob * 100, 1),
                'predicted_question_type': predicted_type,
                'confidence': confidence,
                'study_time_hours': round(study_time, 1),
                'avg_marks': stats['avg_marks'],
                'frequency': stats['frequency'],
                'years_appeared': stats['years_appeared'],
                'weakness_factor': round(weakness_score, 2)
            })
        
        # Sort by priority score (descending)
        priorities.sort(key=lambda x: x['priority_score'], reverse=True)
        
        # Add rank
        for i, item in enumerate(priorities, 1):
            item['rank'] = i
        
        return priorities
    
    def _predict_question_type(self, question_types_dict):
        """Predict most likely question type based on historical data"""
        if not question_types_dict:
            return 'essay'
        
        # Return the most common type
        return max(question_types_dict, key=question_types_dict.get)
    
    def _calculate_appearance_probability(self, frequency, recency_score, num_years):
        """
        Calculate probability of topic appearing on next exam
        
        Simple heuristic:
        - If appeared in 4+ out of 5 years: 85-95%
        - If appeared in 3 years: 70-80%
        - If appeared in 2 years: 50-65%
        - If appeared in 1 year: 30-45%
        - If never appeared: 10-20%
        """
        base_prob = frequency / 5  # Assuming 5 years of data
        
        # Boost for recency
        recency_boost = recency_score * 0.15
        
        # Boost for consistency (appeared in multiple years)
        consistency_boost = (num_years / 5) * 0.10
        
        total_prob = base_prob + recency_boost + consistency_boost
        
        # Clamp between 0.1 and 0.95
        return max(0.1, min(0.95, total_prob))
    
    def _calculate_study_time(self, question_type, confidence, avg_marks):
        """
        Calculate recommended study time in hours
        
        Factors:
        - Question type difficulty
        - Student confidence (lower = more time)
        - Average marks allocated (proxy for topic importance)
        """
        # Base time by question type
        base_time = self.study_time_base.get(question_type, 1.5)
        
        # Confidence multiplier (low confidence = more time)
        confidence_multiplier = (6 - confidence) / 3  # Range: 0.33 to 1.67
        
        # Marks multiplier (capped)
        marks_multiplier = min(avg_marks / 15, 1.5)  # Cap at 1.5x for high marks
        
        total_time = base_time * confidence_multiplier * marks_multiplier
        
        # Reasonable bounds: 0.5 to 4 hours
        return max(0.5, min(4.0, total_time))
    
    def generate_study_plan(self, priorities, total_available_hours=None):
        """
        Generate a structured study plan
        
        Args:
            priorities: Output from calculate_priorities()
            total_available_hours: Optional time constraint
        
        Returns:
            Dict with study plan and recommendations
        """
        # Take top priorities
        high_priority = [p for p in priorities if p['rank'] <= 5]
        medium_priority = [p for p in priorities if 5 < p['rank'] <= 10]
        low_priority = [p for p in priorities if p['rank'] > 10]
        
        total_recommended_hours = sum(p['study_time_hours'] for p in priorities)
        
        # Generate recommendations
        recommendations = []
        
        if high_priority:
            critical_topics = [p['topic'] for p in high_priority if p['appearance_probability'] > 75]
            if critical_topics:
                recommendations.append({
                    'type': 'critical',
                    'message': f"🔥 Focus heavily on: {', '.join(critical_topics[:3])}. These have >75% exam probability.",
                    'topics': critical_topics
                })
        
        weak_important = [p for p in high_priority if p['confidence'] <= 2]
        if weak_important:
            recommendations.append({
                'type': 'weakness',
                'message': f"⚠️ Priority weakness areas: {', '.join([p['topic'] for p in weak_important[:2]])}. Low confidence + high exam probability.",
                'topics': [p['topic'] for p in weak_important]
            })
        
        derivations = [p for p in high_priority if p['predicted_question_type'] == 'derivation']
        if derivations:
            recommendations.append({
                'type': 'derivation',
                'message': f"📐 Expect derivation questions on: {', '.join([p['topic'] for p in derivations])}. Practice step-by-step proofs.",
                'topics': [p['topic'] for p in derivations]
            })
        
        return {
            'priorities': priorities,
            'high_priority': high_priority,
            'medium_priority': medium_priority,
            'low_priority': low_priority,
            'total_topics': len(priorities),
            'total_recommended_hours': round(total_recommended_hours, 1),
            'recommendations': recommendations,
            'summary': {
                'critical_count': len([p for p in priorities if p['appearance_probability'] > 75]),
                'high_priority_count': len(high_priority),
                'avg_confidence': round(np.mean([p['confidence'] for p in priorities]), 1)
            }
        }
    
    def validate_predictions(self, priorities, actual_exam_topics):
        """
        Validate model predictions against actual exam (for testing)
        
        Args:
            priorities: Predicted priorities
            actual_exam_topics: List of topics that actually appeared
        
        Returns:
            Validation metrics
        """
        predicted_top_5 = [p['topic'] for p in priorities[:5]]
        predicted_top_10 = [p['topic'] for p in priorities[:10]]
        
        hits_top_5 = len(set(predicted_top_5) & set(actual_exam_topics))
        hits_top_10 = len(set(predicted_top_10) & set(actual_exam_topics))
        
        precision_5 = hits_top_5 / 5
        precision_10 = hits_top_10 / 10
        
        recall = hits_top_10 / len(actual_exam_topics) if actual_exam_topics else 0
        
        return {
            'precision_at_5': round(precision_5, 2),
            'precision_at_10': round(precision_10, 2),
            'recall': round(recall, 2),
            'hits_in_top_5': hits_top_5,
            'hits_in_top_10': hits_top_10
        }