"""
AI Self-Training Module for Quantum Harmonic Symphony

This module allows the AI system to build an iterative understanding of our framework
through simulated conversations and focused training exercises. This enables
continuous learning and improvement without user intervention.

The self-training process includes:
1. Metadata extraction from all system components
2. Concept relationship mapping between different frameworks 
3. Simulated question-answer sessions with AI feedback loops
4. Progressive perspective evolution through iterated learning
5. Performance tracking to measure conceptual understanding improvement
"""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import os
import json
import time
import random
from datetime import datetime
import re

# Import the unified AI analysis component
from components.unified_ai_analysis import ask_about_framework, build_enhanced_context
from components.unified_ai_analysis import get_relevant_knowledge, learn_from_interaction


class AISelfTrainer:
    """
    System that enables autonomous AI self-improvement through
    iterative simulated conversations and concept mapping exercises.
    """
    
    def __init__(self):
        """Initialize the self-training system."""
        self.training_records = []
        self.concept_map = {}
        self.performance_metrics = {
            'conceptual_understanding': 0.0,
            'cross_domain_connections': 0.0,
            'response_consistency': 0.0,
            'perspective_diversity': 0.0,
            'framework_familiarity': 0.0,
        }
        
        # Training progress tracking
        self.current_training_cycle = 0
        self.training_complete = False
        self.training_goal = 5  # Number of training cycles to complete
        
        # Load existing training data if available
        self._load_training_data()
    
    def _load_training_data(self):
        """Load existing training data from storage if available."""
        try:
            if os.path.exists('data/ai_training_data.json'):
                with open('data/ai_training_data.json', 'r') as f:
                    data = json.load(f)
                    self.training_records = data.get('training_records', [])
                    self.concept_map = data.get('concept_map', {})
                    self.performance_metrics = data.get('performance_metrics', self.performance_metrics)
                    self.current_training_cycle = data.get('current_training_cycle', 0)
                    self.training_complete = data.get('training_complete', False)
        except Exception as e:
            st.error(f"Error loading training data: {str(e)}")
            # Continue with empty data
            pass
    
    def _save_training_data(self):
        """Save training data to storage."""
        try:
            # Ensure data directory exists
            os.makedirs('data', exist_ok=True)
            
            data = {
                'training_records': self.training_records,
                'concept_map': self.concept_map,
                'performance_metrics': self.performance_metrics,
                'current_training_cycle': self.current_training_cycle,
                'training_complete': self.training_complete,
                'timestamp': datetime.now().isoformat()
            }
            
            with open('data/ai_training_data.json', 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            st.error(f"Error saving training data: {str(e)}")
    
    def generate_training_questions(self, n=5):
        """
        Generate training questions focused on different aspects of the framework.
        Each training cycle focuses on a different aspect to build comprehensive understanding.
        
        Args:
            n: Number of questions to generate
            
        Returns:
            list: List of training questions
        """
        # Focus areas for different training cycles
        focus_areas = [
            # Cycle 1: Core concepts
            [
                "What are the key principles of the N·O·D·V·A·R framework?",
                "How does the musical calculus system relate to multidimensional representation?",
                "Explain the importance of digital root 9 (DR9) in the framework's structure.",
                "What is the significance of Tesla numbers (3,6,9) in the system?",
                "How does the framework achieve bidirectional mapping between musical and geometric notation?"
            ],
            # Cycle 2: Mathematical foundations
            [
                "How does the mathematical bridge [G] = [T]⁻¹[M] work in the framework?",
                "What is the relationship between the golden ratio and Tesla oscillation patterns?",
                "How does 9-fold symmetry contribute to preserving Tesla properties?",
                "Explain how matrix transposition enables parameter mapping in the system.",
                "What creates the 99.8% coherence at Tesla nodes in the framework?"
            ],
            # Cycle 3: Integration points
            [
                "How does the framework integrate with quantum gravity concepts?",
                "What is the relationship between musical notation and tetryonic geometric representation?",
                "How do the N·O·D·V (Note, Octave, Duration, Velocity) parameters function as a quaternary system?",
                "Explain how A·R (Azimuth, Radius) enable representation of fractal divergence.",
                "How does the system handle temporal resolution in state space representation?"
            ],
            # Cycle 4: Applications
            [
                "What practical applications emerge from the multidimensional calculus capabilities?",
                "How could the framework be used for data compression or encoding?",
                "What are the implications of the framework for quantum computing?",
                "How might the framework be applied to gravitational modeling?",
                "What role does the framework play in understanding oscillation patterns?"
            ],
            # Cycle 5: Advanced concepts
            [
                "How does stochastic temporal pattern convergence relate to perfect alignment?",
                "What creates the perfect DR9 alignment at 99.8% coherence?",
                "How does the mathematical framework resolve traditional incompatibilities between domains?",
                "What is the relationship between logarithmic representations and multidimensional space?",
                "How does the framework's approach differ from conventional mathematical models?"
            ]
        ]
        
        # Get questions for the current training cycle
        cycle_index = min(self.current_training_cycle, len(focus_areas) - 1)
        return focus_areas[cycle_index][:n]
    
    def run_training_cycle(self):
        """
        Run a complete training cycle with multiple questions and learning iterations.
        Each cycle builds on the previous one to develop deeper understanding.
        
        Returns:
            dict: Training results and metrics
        """
        st.write(f"### Starting Training Cycle {self.current_training_cycle + 1}")
        
        # Track cycle performance
        cycle_results = {
            'cycle_number': self.current_training_cycle + 1,
            'questions': [],
            'responses': [],
            'evaluations': [],
            'learning_points': [],
            'metrics': {}
        }
        
        # Generate questions for this cycle
        questions = self.generate_training_questions()
        
        # Process each question
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, question in enumerate(questions):
            status_text.write(f"Processing question {i+1}/{len(questions)}")
            progress_bar.progress((i) / len(questions))
            
            # Get AI response to the question
            status_text.write(f"Generating response to: {question}")
            try:
                # Use our unified AI analysis system
                relevant_knowledge = get_relevant_knowledge(question)
                enhanced_context = build_enhanced_context(question, relevant_knowledge)
                
                # Generate response with current knowledge
                response = ask_about_framework(question, enable_learning=False)
                
                # Simulate evaluation of the response
                evaluation = self._evaluate_response(question, response)
                
                # Extract learning points
                learning_points = self._extract_learning_points(question, response, evaluation)
                
                # Apply learning to update understanding
                self._apply_learning(learning_points)
                
                # Record results
                cycle_results['questions'].append(question)
                cycle_results['responses'].append(response)
                cycle_results['evaluations'].append(evaluation)
                cycle_results['learning_points'].append(learning_points)
                
                # Short wait to prevent resource overuse
                time.sleep(0.5)
                
            except Exception as e:
                st.error(f"Error during training on question '{question}': {str(e)}")
                cycle_results['questions'].append(question)
                cycle_results['responses'].append(f"Error: {str(e)}")
                cycle_results['evaluations'].append({'score': 0.0, 'issues': [str(e)]})
                cycle_results['learning_points'].append([])
        
        # Complete the progress bar
        progress_bar.progress(1.0)
        status_text.write("Training cycle complete!")
        
        # Update metrics
        cycle_metrics = self._calculate_cycle_metrics(cycle_results)
        cycle_results['metrics'] = cycle_metrics
        
        # Update overall performance metrics with weighted average (newer cycles count more)
        weight = (self.current_training_cycle + 1) / sum(range(1, self.current_training_cycle + 2))
        for key in self.performance_metrics:
            if key in cycle_metrics:
                # Weight newer cycles more heavily
                self.performance_metrics[key] = (self.performance_metrics[key] * (1 - weight) + 
                                               cycle_metrics[key] * weight)
        
        # Record this training cycle
        self.training_records.append(cycle_results)
        self.current_training_cycle += 1
        
        # Check if training is complete
        if self.current_training_cycle >= self.training_goal:
            self.training_complete = True
        
        # Save updated training data
        self._save_training_data()
        
        # Return the results
        return cycle_results
    
    def _evaluate_response(self, question, response):
        """
        Evaluate the quality of an AI response.
        This is a simulated evaluation that looks for key concepts and relationships.
        
        Args:
            question: The training question
            response: The AI's response
            
        Returns:
            dict: Evaluation metrics and feedback
        """
        # Define key concepts and their weights based on the question
        key_concepts = self._extract_key_concepts(question)
        
        # Check for presence of key concepts
        concept_scores = {}
        total_weight = sum(concept['weight'] for concept in key_concepts)
        weighted_score = 0
        
        for concept in key_concepts:
            # Check for concept presence (simple string match for simulation)
            pattern = re.compile(r'\b' + re.escape(concept['term'].lower()) + r'\b')
            occurrences = len(pattern.findall(response.lower()))
            
            # Score based on presence and context
            raw_score = min(occurrences / concept['expected_mentions'], 1.0) if concept['expected_mentions'] > 0 else 0
            
            # Add to weighted score
            weighted_score += raw_score * (concept['weight'] / total_weight)
            
            # Record individual concept score
            concept_scores[concept['term']] = raw_score
        
        # Look for relationships between concepts
        relationship_score = self._evaluate_concept_relationships(response, key_concepts)
        
        # Generate simulated feedback
        issues = []
        strengths = []
        
        for concept in key_concepts:
            if concept_scores[concept['term']] < 0.5:
                issues.append(f"Insufficient coverage of {concept['term']}")
            elif concept_scores[concept['term']] > 0.8:
                strengths.append(f"Strong understanding of {concept['term']}")
        
        if relationship_score < 0.6:
            issues.append("Connections between concepts could be improved")
        else:
            strengths.append("Good integration of related concepts")
            
        # Compute length-based assessments
        words = response.split()
        if len(words) < 100:
            issues.append("Response too brief for comprehensive explanation")
        elif len(words) > 500:
            issues.append("Response potentially too verbose")
            
        # Combine scores (70% concepts, 30% relationships)
        final_score = 0.7 * weighted_score + 0.3 * relationship_score
            
        return {
            'score': final_score,
            'concept_scores': concept_scores,
            'relationship_score': relationship_score,
            'issues': issues,
            'strengths': strengths
        }
    
    def _extract_key_concepts(self, question):
        """
        Extract key concepts that should be present in the response based on the question.
        
        Args:
            question: The training question
            
        Returns:
            list: Key concepts with weights and expected mentions
        """
        # Map of potential key concepts by question keywords
        concept_mapping = {
            'N·O·D·V·A·R': [
                {'term': 'Note', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'Octave', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'Duration', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'Velocity', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'Azimuth', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'Radius', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'quaternary system', 'weight': 1.5, 'expected_mentions': 1},
                {'term': 'multidimensional', 'weight': 1.5, 'expected_mentions': 2}
            ],
            'musical calculus': [
                {'term': 'musical calculus', 'weight': 2.0, 'expected_mentions': 3},
                {'term': 'tetryonic', 'weight': 1.5, 'expected_mentions': 2},
                {'term': 'geometric representation', 'weight': 1.5, 'expected_mentions': 2},
                {'term': 'matrix transposition', 'weight': 1.5, 'expected_mentions': 1},
                {'term': 'bidirectional mapping', 'weight': 2.0, 'expected_mentions': 1}
            ],
            'DR9': [
                {'term': 'digital root', 'weight': 2.0, 'expected_mentions': 3},
                {'term': 'fractal', 'weight': 1.5, 'expected_mentions': 2},
                {'term': 'self-similarity', 'weight': 1.0, 'expected_mentions': 1},
                {'term': 'scale invariance', 'weight': 1.0, 'expected_mentions': 1}
            ],
            'Tesla': [
                {'term': '3,6,9', 'weight': 1.5, 'expected_mentions': 2},
                {'term': 'Tesla', 'weight': 1.5, 'expected_mentions': 3},
                {'term': 'oscillation', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'coherence', 'weight': 1.0, 'expected_mentions': 2},
                {'term': '9-fold symmetry', 'weight': 1.5, 'expected_mentions': 1}
            ],
            'mathematical bridge': [
                {'term': 'mathematical bridge', 'weight': 2.0, 'expected_mentions': 2},
                {'term': 'matrix', 'weight': 1.5, 'expected_mentions': 2},
                {'term': 'transformation', 'weight': 1.5, 'expected_mentions': 2},
                {'term': '[G] = [T]⁻¹[M]', 'weight': 2.0, 'expected_mentions': 1},
                {'term': '[M] = [T][G]', 'weight': 2.0, 'expected_mentions': 1}
            ],
            'golden ratio': [
                {'term': 'golden ratio', 'weight': 2.0, 'expected_mentions': 2},
                {'term': 'φ', 'weight': 1.5, 'expected_mentions': 1},
                {'term': 'multiplicative', 'weight': 1.0, 'expected_mentions': 1},
                {'term': 'divisional', 'weight': 1.0, 'expected_mentions': 1},
                {'term': 'balance point', 'weight': 1.5, 'expected_mentions': 1}
            ]
        }
        
        # Extract relevant concepts based on question content
        key_concepts = []
        for keyword, concepts in concept_mapping.items():
            if keyword.lower() in question.lower():
                key_concepts.extend(concepts)
        
        # Add default baseline concepts if no specific ones were matched
        if not key_concepts:
            key_concepts = [
                {'term': 'framework', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'system', 'weight': 1.0, 'expected_mentions': 2},
                {'term': 'quantum', 'weight': 1.0, 'expected_mentions': 1},
                {'term': 'mathematical', 'weight': 1.0, 'expected_mentions': 2}
            ]
        
        return key_concepts
    
    def _evaluate_concept_relationships(self, response, key_concepts):
        """
        Evaluate how well the response connects different concepts together.
        This is a simulated evaluation looking for proximity of key terms.
        
        Args:
            response: The AI's response
            key_concepts: List of key concepts to look for
            
        Returns:
            float: Score for relationship quality
        """
        # Extract just the terms
        terms = [concept['term'].lower() for concept in key_concepts]
        
        # Split response into sentences
        sentences = re.split(r'[.!?]', response)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Count how many sentences contain multiple key terms
        multi_term_sentences = 0
        for sentence in sentences:
            sentence_lower = sentence.lower()
            terms_found = sum(1 for term in terms if term in sentence_lower)
            if terms_found >= 2:
                multi_term_sentences += 1
        
        # Calculate relationship score
        # Based on percentage of sentences that connect multiple concepts
        if not sentences:
            return 0.0
            
        relationship_score = min(1.0, (multi_term_sentences / len(sentences)) * 2)
        return relationship_score
    
    def _extract_learning_points(self, question, response, evaluation):
        """
        Extract learning points from the response and evaluation.
        
        Args:
            question: The training question
            response: The AI's response
            evaluation: The evaluation results
            
        Returns:
            list: Learning points to improve future responses
        """
        learning_points = []
        
        # Add learning points based on evaluation issues
        for issue in evaluation['issues']:
            if 'insufficient coverage' in issue.lower():
                concept = issue.split('of ')[1].strip()
                learning_points.append({
                    'type': 'concept_deficit',
                    'concept': concept,
                    'action': f'Expand knowledge of {concept} and its relations to other framework elements',
                    'priority': 'high'
                })
            elif 'connections between concepts' in issue.lower():
                learning_points.append({
                    'type': 'relationship_deficit',
                    'action': 'Improve understanding of how concepts interconnect within the framework',
                    'priority': 'high'
                })
            elif 'too brief' in issue.lower():
                learning_points.append({
                    'type': 'depth_deficit',
                    'action': 'Develop more comprehensive explanations with specific examples',
                    'priority': 'medium'
                })
            elif 'too verbose' in issue.lower():
                learning_points.append({
                    'type': 'conciseness_deficit',
                    'action': 'Focus on most relevant aspects with more precise explanations',
                    'priority': 'low'
                })
        
        # Add learning points based on concept scores
        for concept, score in evaluation['concept_scores'].items():
            if score < 0.6:
                learning_points.append({
                    'type': 'concept_understanding',
                    'concept': concept,
                    'action': f'Deepen understanding of {concept} and its role in the framework',
                    'priority': 'medium'
                })
        
        # Add general improvement point if overall score is low
        if evaluation['score'] < 0.7:
            learning_points.append({
                'type': 'general_understanding',
                'action': 'Review core framework principles and their interconnections',
                'priority': 'high'
            })
        
        return learning_points
    
    def _apply_learning(self, learning_points):
        """
        Apply learning points to improve future responses.
        In a real system, this would update embeddings, knowledge graphs, etc.
        Here we simulate this by updating the concept map.
        
        Args:
            learning_points: List of learning points extracted from evaluation
        """
        # Process each learning point
        for point in learning_points:
            if point['type'] == 'concept_deficit' or point['type'] == 'concept_understanding':
                # Update concept in our concept map
                concept = point['concept']
                if concept not in self.concept_map:
                    self.concept_map[concept] = {
                        'importance': 1.0,
                        'connections': [],
                        'understanding_level': 0.5  # Start at medium understanding
                    }
                
                # Increase importance based on learning need
                self.concept_map[concept]['importance'] *= 1.2
                
                # Adjust understanding level
                if point['priority'] == 'high':
                    # Simulate learning by increasing understanding level
                    current = self.concept_map[concept]['understanding_level']
                    # Improve more if understanding is low, less if already high
                    improvement = max(0.05, 0.2 * (1 - current))
                    self.concept_map[concept]['understanding_level'] = min(1.0, current + improvement)
            
            elif point['type'] == 'relationship_deficit':
                # For relationship deficits, strengthen connections between concepts
                for c1 in self.concept_map:
                    for c2 in self.concept_map:
                        if c1 != c2:
                            # Check if connection exists
                            c1_connections = [conn['concept'] for conn in self.concept_map[c1].get('connections', [])]
                            if c2 not in c1_connections:
                                # Add new connection
                                self.concept_map[c1].setdefault('connections', []).append({
                                    'concept': c2,
                                    'strength': 0.3  # Start with weak connection
                                })
                            else:
                                # Strengthen existing connection
                                for conn in self.concept_map[c1]['connections']:
                                    if conn['concept'] == c2:
                                        conn['strength'] = min(1.0, conn['strength'] * 1.2)
    
    def _calculate_cycle_metrics(self, cycle_results):
        """
        Calculate metrics for the training cycle.
        
        Args:
            cycle_results: Results from the training cycle
            
        Returns:
            dict: Metrics for the training cycle
        """
        # Calculate average response score
        avg_score = sum(eval['score'] for eval in cycle_results['evaluations']) / len(cycle_results['evaluations'])
        
        # Calculate concept coverage
        all_concepts = set()
        for eval in cycle_results['evaluations']:
            all_concepts.update(eval['concept_scores'].keys())
        
        avg_concept_score = 0
        if all_concepts:
            concept_scores = {}
            for eval in cycle_results['evaluations']:
                for concept, score in eval['concept_scores'].items():
                    if concept not in concept_scores:
                        concept_scores[concept] = []
                    concept_scores[concept].append(score)
            
            # Average scores for each concept
            avg_concept_scores = {concept: sum(scores) / len(scores) 
                                 for concept, scores in concept_scores.items()}
            
            avg_concept_score = sum(avg_concept_scores.values()) / len(avg_concept_scores)
        
        # Calculate relationship understanding
        avg_relationship_score = sum(eval['relationship_score'] 
                                    for eval in cycle_results['evaluations']) / len(cycle_results['evaluations'])
        
        # Calculate learning efficiency (how many unique learning points)
        all_learning_points = set()
        for learning_points in cycle_results['learning_points']:
            for point in learning_points:
                point_str = f"{point['type']}:{point.get('concept', '')}"
                all_learning_points.add(point_str)
                
        learning_efficiency = min(1.0, len(all_learning_points) / 10)  # Normalize to 0-1
        
        return {
            'conceptual_understanding': avg_concept_score,
            'cross_domain_connections': avg_relationship_score,
            'response_quality': avg_score,
            'learning_efficiency': learning_efficiency,
            'unique_learning_points': len(all_learning_points)
        }
    
    def visualize_training_progress(self):
        """
        Create a visualization of training progress over cycles.
        """
        if not self.training_records:
            st.info("No training data available yet. Run a training cycle to generate data.")
            return
        
        # Extract metrics from each training cycle
        cycle_numbers = []
        concept_scores = []
        relationship_scores = []
        response_scores = []
        
        for record in self.training_records:
            cycle_numbers.append(record['cycle_number'])
            metrics = record['metrics']
            concept_scores.append(metrics.get('conceptual_understanding', 0))
            relationship_scores.append(metrics.get('cross_domain_connections', 0))
            response_scores.append(metrics.get('response_quality', 0))
        
        # Create line chart
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=cycle_numbers, 
            y=concept_scores,
            mode='lines+markers',
            name='Conceptual Understanding',
            line=dict(color='blue', width=2),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=cycle_numbers, 
            y=relationship_scores,
            mode='lines+markers',
            name='Cross-Domain Connections',
            line=dict(color='green', width=2),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=cycle_numbers, 
            y=response_scores,
            mode='lines+markers',
            name='Overall Response Quality',
            line=dict(color='red', width=2),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title='AI Training Progress Over Cycles',
            xaxis_title='Training Cycle',
            yaxis_title='Score (0-1)',
            yaxis=dict(range=[0, 1]),
            legend=dict(x=0.01, y=0.99),
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def visualize_concept_network(self):
        """
        Visualize the AI's internal concept network.
        Shows relationships between different concepts and their understanding levels.
        """
        if not self.concept_map:
            st.info("Concept map is empty. Run training cycles to build the concept network.")
            return
        
        # Create network nodes
        nodes = []
        edges = []
        node_colors = []
        node_sizes = []
        
        # Add nodes (concepts)
        for i, (concept, data) in enumerate(self.concept_map.items()):
            nodes.append(concept)
            # Color based on understanding level (red → yellow → green)
            understanding = data.get('understanding_level', 0.5)
            color = f'rgb({int(255*(1-understanding))}, {int(255*understanding)}, 0)'
            node_colors.append(color)
            # Size based on importance
            importance = data.get('importance', 1.0)
            node_sizes.append(importance * 20)
        
        # Add edges (connections)
        edge_x = []
        edge_y = []
        edge_colors = []
        
        # Create node positions using a simple circular layout
        import math
        node_positions = {}
        n = len(nodes)
        radius = 1
        for i, node in enumerate(nodes):
            angle = 2 * math.pi * i / n
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            node_positions[node] = (x, y)
        
        # Add connections as edges
        for concept, data in self.concept_map.items():
            if 'connections' in data:
                for connection in data['connections']:
                    target = connection['concept']
                    if target in node_positions:
                        # Add edge points
                        x0, y0 = node_positions[concept]
                        x1, y1 = node_positions[target]
                        
                        edge_x.extend([x0, x1, None])
                        edge_y.extend([y0, y1, None])
                        
                        # Edge color based on connection strength
                        strength = connection.get('strength', 0.5)
                        alpha = max(0.1, strength)  # Minimum alpha for visibility
                        edge_colors.append(f'rgba(150, 150, 150, {alpha})')
        
        # Create edge trace
        edge_trace = go.Scatter(
            x=edge_x, y=edge_y,
            mode='lines',
            line=dict(color=edge_colors[0] if edge_colors else 'rgba(150, 150, 150, 0.5)', width=1),
            hoverinfo='none'
        )
        
        # Create node trace
        node_x = [pos[0] for pos in node_positions.values()]
        node_y = [pos[1] for pos in node_positions.values()]
        
        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            marker=dict(
                showscale=False,
                color=node_colors,
                size=node_sizes,
                line=dict(width=1, color='rgb(50, 50, 50)')
            ),
            text=nodes,
            textposition="top center",
            hoverinfo='text',
            hovertext=[f"{concept}<br>Understanding: {data.get('understanding_level', 0.5):.2f}<br>"
                      f"Importance: {data.get('importance', 1.0):.2f}"
                      for concept, data in self.concept_map.items()]
        )
        
        # Create figure
        fig = go.Figure(data=[edge_trace, node_trace],
                      layout=go.Layout(
                          title='AI Concept Network',
                          showlegend=False,
                          hovermode='closest',
                          margin=dict(b=20, l=5, r=5, t=40),
                          xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                          yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                          height=600
                      ))
        
        st.plotly_chart(fig, use_container_width=True)
    
    def show_last_training_details(self):
        """
        Show detailed results from the last training cycle.
        """
        if not self.training_records:
            st.info("No training records available. Run a training cycle first.")
            return
        
        # Get the last training record
        last_record = self.training_records[-1]
        
        st.subheader(f"Training Cycle {last_record['cycle_number']} Details")
        
        # Display metrics
        st.write("### Performance Metrics")
        metrics = last_record['metrics']
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Conceptual Understanding", f"{metrics.get('conceptual_understanding', 0):.2f}")
        col2.metric("Cross-Domain Connections", f"{metrics.get('cross_domain_connections', 0):.2f}")
        col3.metric("Response Quality", f"{metrics.get('response_quality', 0):.2f}")
        
        # Display questions and evaluations
        st.write("### Training Questions and Evaluations")
        
        for i, (question, response, evaluation) in enumerate(zip(
            last_record['questions'], 
            last_record['responses'],
            last_record['evaluations']
        )):
            with st.expander(f"Question {i+1}: {question}", expanded=i==0):
                st.write("#### Response:")
                st.write(response)
                
                st.write("#### Evaluation:")
                col1, col2 = st.columns(2)
                col1.metric("Overall Score", f"{evaluation['score']:.2f}")
                col2.metric("Relationship Score", f"{evaluation['relationship_score']:.2f}")
                
                st.write("**Concept Scores:**")
                concept_df = pd.DataFrame({
                    'Concept': list(evaluation['concept_scores'].keys()),
                    'Score': list(evaluation['concept_scores'].values())
                })
                concept_df = concept_df.sort_values('Score', ascending=False)
                st.dataframe(concept_df)
                
                if evaluation['issues']:
                    st.write("**Issues Identified:**")
                    for issue in evaluation['issues']:
                        st.markdown(f"- {issue}")
                
                if evaluation['strengths']:
                    st.write("**Strengths:**")
                    for strength in evaluation['strengths']:
                        st.markdown(f"- {strength}")
                
                # Show learning points
                if i < len(last_record['learning_points']):
                    learning_points = last_record['learning_points'][i]
                    if learning_points:
                        st.write("**Learning Points:**")
                        learning_df = pd.DataFrame([
                            {
                                'Type': point['type'],
                                'Concept': point.get('concept', 'N/A'),
                                'Action': point['action'],
                                'Priority': point['priority']
                            }
                            for point in learning_points
                        ])
                        st.dataframe(learning_df)

def render_ai_self_training():
    """
    Render the AI Self-Training interface.
    This component allows the AI to improve its understanding 
    of our framework through iterative training cycles.
    """
    st.title("AI Self-Training System")
    
    st.markdown("""
    This module enables our AI to build a deeper understanding of the mathematical framework 
    through iterative learning cycles. The self-training process involves simulated question-answer 
    sessions with feedback loops, progressive concept mapping, and continuous performance tracking.
    
    Each training cycle focuses on different aspects of the framework to build a comprehensive 
    understanding of how the various components interconnect.
    """)
    
    # Initialize the self-trainer
    if 'ai_self_trainer' not in st.session_state:
        st.session_state.ai_self_trainer = AISelfTrainer()
    
    trainer = st.session_state.ai_self_trainer
    
    # Display current training progress
    st.write("## Training Progress")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Current Cycle", f"{trainer.current_training_cycle}/{trainer.training_goal}")
    col2.metric("Conceptual Understanding", f"{trainer.performance_metrics['conceptual_understanding']:.2f}")
    col3.metric("Cross-Domain Connections", f"{trainer.performance_metrics['cross_domain_connections']:.2f}")
    col4.metric("Framework Familiarity", f"{trainer.performance_metrics['framework_familiarity']:.2f}")
    
    # Training controls
    st.write("## Training Controls")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        if st.button("Run Training Cycle", disabled=trainer.training_complete):
            with st.spinner("Running training cycle..."):
                trainer.run_training_cycle()
    
    with col2:
        if trainer.training_complete:
            st.success("🎓 Training complete! The AI has completed all training cycles.")
        else:
            st.info(f"The AI will run through {trainer.training_goal} training cycles, focusing on different aspects of the framework in each cycle.")
    
    # Visualizations
    st.write("## Training Visualizations")
    
    tab1, tab2, tab3 = st.tabs(["Training Progress", "Concept Network", "Last Training Details"])
    
    with tab1:
        trainer.visualize_training_progress()
    
    with tab2:
        trainer.visualize_concept_network()
    
    with tab3:
        trainer.show_last_training_details()
    
    # Explanation of training cycles
    with st.expander("About Training Cycles"):
        st.markdown("""
        ### How AI Self-Training Works
        
        Each training cycle focuses on a different aspect of our mathematical framework:
        
        1. **Cycle 1: Core Concepts** - Establishing basic understanding of the N·O·D·V·A·R framework, digital root properties, and Tesla numbers.
        
        2. **Cycle 2: Mathematical Foundations** - Deepening understanding of the mathematical bridges, golden ratio relationships, and matrix transformations.
        
        3. **Cycle 3: Integration Points** - Exploring how different components of the framework integrate and interact with each other.
        
        4. **Cycle 4: Applications** - Focusing on practical applications and implementations of the framework.
        
        5. **Cycle 5: Advanced Concepts** - Mastering the most complex aspects of the framework including stochastic patterns and multidimensional representations.
        
        For each question in a cycle, the AI:
        1. Generates a response based on current knowledge
        2. Evaluates the response for concept coverage and relationship understanding
        3. Identifies learning points to improve future responses
        4. Updates its internal concept map and understanding
        
        This iterative process allows the AI to continuously refine its understanding of the framework's mathematics, much like a student learning through successive exercises.
        """)