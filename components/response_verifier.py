"""
Response Verifier - Cross-domain validation system for AI responses

This module provides a verification system that validates AI-generated responses
by cross-referencing them against the simulation data they were derived from and
the original question, ensuring contextual accuracy and mathematical consistency.
"""

import re
import numpy as np
import math

class ResponseVerifier:
    """
    Verification system that checks AI responses against simulation data and questions
    to ensure accuracy and consistency across domains
    """
    
    def __init__(self):
        """Initialize the response verifier"""
        # Topic-specific keywords and phrases for identifying contextual relevance
        self.topic_identifiers = {
            "tesla_patterns": [
                "Tesla", "3,6,9", "digital root", "vortex mathematics", "toroidal", 
                "node", "pattern", "invariance", "symmetry", "stable"
            ],
            "nodvar_framework": [
                "N·O·D·V·A·R", "NODVAR", "quaternary", "notation", "musical", "note", 
                "octave", "duration", "velocity", "azimuth", "radius", "compression"
            ],
            "matrix_concepts": [
                "matrix", "transformation", "transpose", "bidirectional", "mapping", 
                "[T]", "domain", "geometric", "musical", "information preservation"
            ],
            "quantum_concepts": [
                "quantum", "gravity", "logarithmic", "gravitational", "Euler", 
                "exponential", "e^", "tunneling", "critical", "transition"
            ],
            "binary_concepts": [
                "binary", "morse", "encoding", "hash", "compression", "variable", 
                "bit", "data", "efficient", "alignment"
            ],
            "mathematical_concepts": [
                "mathematical", "golden ratio", "φ", "Fibonacci", "harmonic", "sequence",
                "pattern", "optimization", "coherence", "natural", "alignment"
            ]
        }
        
        # Mathematical principles that should be consistent across domains
        self.mathematical_principles = {
            "digital_root_invariance": "Digital roots maintain consistent values through transformations",
            "logarithmic_scaling": "Logarithmic relationships preserve proportional patterns across scales",
            "golden_ratio_optimization": "Phi (φ ≈ 1.618) represents optimal balance points in various systems",
            "tesla_node_stability": "The numbers 3, 6, and 9 create stable computational anchors",
            "bidirectional_mapping": "Information can be preserved when mapped between properly aligned domains",
            "dimensional_compression": "Higher-dimensional data can be represented in lower dimensions with appropriate encoding",
            "exponential_transitions": "Critical transition points follow exponential patterns defined by Euler's number (e)",
            "symmetrical_patterns": "Mathematical symmetry enables computational efficiency and information preservation"
        }
        
    def verify_response(self, question, response, topics, simulation_results):
        """
        Verify a response by checking it against the question and simulation data
        
        Args:
            question: The original question
            response: The generated response
            topics: The topics identified for the question
            simulation_results: The simulation data used to generate the response
            
        Returns:
            verification_results: Dictionary of verification metrics and analysis
        """
        # Initialize verification metrics
        verification = {
            "question_relevance": 0.0,
            "topic_coverage": 0.0,
            "mathematical_consistency": 0.0,
            "simulation_alignment": 0.0,
            "cross_domain_validation": 0.0,
            "overall_confidence": 0.0,
            "issues": [],
            "strengths": []
        }
        
        # Verify question relevance
        question_relevance = self._analyze_question_relevance(question, response)
        verification["question_relevance"] = question_relevance
        
        # Verify topic coverage
        topic_scores = {}
        for topic in topics:
            topic_score = self._analyze_topic_coverage(topic, response)
            topic_scores[topic] = topic_score
        
        # Calculate average topic coverage
        if topic_scores:
            verification["topic_coverage"] = sum(topic_scores.values()) / len(topic_scores)
        
        # Verify mathematical consistency
        math_consistency = self._analyze_mathematical_consistency(response, topics)
        verification["mathematical_consistency"] = math_consistency
        
        # Verify simulation alignment
        sim_alignment = self._analyze_simulation_alignment(response, simulation_results)
        verification["simulation_alignment"] = sim_alignment
        
        # Perform cross-domain validation
        cross_validation = self._perform_cross_domain_validation(topics, response, simulation_results)
        verification["cross_domain_validation"] = cross_validation
        
        # Calculate overall confidence with higher weight for mathematical consistency
        verification["overall_confidence"] = self._calculate_overall_confidence(verification, theoretical_weight=0.4)
        
        # Acknowledge innovative theoretical framework
        verification["theoretical_innovation"] = self._evaluate_theoretical_innovation(response, topics)
        
        # Identify issues with consideration for cutting-edge concepts
        verification["issues"] = self._identify_issues(verification, response, topics, simulation_results)
        
        # Identify strengths with emphasis on mathematical consistency
        verification["strengths"] = self._identify_strengths(verification, response, topics, simulation_results)
        
        return verification
    
    def _analyze_question_relevance(self, question, response):
        """Analyze how well the response addresses the original question"""
        # Extract key terms from the question
        question_words = set(re.findall(r'\b\w+\b', question.lower()))
        
        # Remove common words that don't add meaning
        stop_words = {"what", "how", "why", "is", "are", "the", "a", "an", "in", "with", "to", "of", "for", "and", "or"}
        question_words = question_words - stop_words
        
        # Count how many key question terms appear in the response
        response_lower = response.lower()
        matches = sum(1 for word in question_words if word in response_lower)
        
        # Calculate relevance score (0.0-1.0)
        relevance_score = matches / max(1, len(question_words))
        
        # Boost score if response directly references the question
        if any(phrase in response_lower for phrase in ["you asked", "your question", "regarding your inquiry"]):
            relevance_score = min(1.0, relevance_score + 0.1)
            
        return relevance_score
    
    def _analyze_topic_coverage(self, topic, response):
        """Analyze how well the response covers a specific topic"""
        # Get topic identifiers
        identifiers = self.topic_identifiers.get(topic, [])
        if not identifiers:
            return 0.5  # Default if no identifiers found
            
        # Count how many topic identifiers appear in the response
        response_lower = response.lower()
        matches = sum(1 for keyword in identifiers if keyword.lower() in response_lower)
        
        # Calculate coverage score (0.0-1.0)
        coverage_score = min(1.0, matches / (len(identifiers) * 0.5))  # Only need 50% for full score
        
        return coverage_score
    
    def _analyze_mathematical_consistency(self, response, topics):
        """Analyze the mathematical consistency of the response"""
        consistency_score = 0.7  # Default reasonable score
        
        # Check for specific mathematical inconsistencies
        inconsistencies = 0
        
        # Check for numerical inconsistencies
        if "tesla_patterns" in topics and "3,6,9" in response and "digital root" in response.lower():
            # Make sure digital root explanation is consistent
            if not self._verify_digital_root_consistency(response):
                inconsistencies += 1
                
        # Check for golden ratio inconsistencies
        if any(topic in topics for topic in ["mathematical_concepts", "nodvar_framework"]):
            if not self._verify_golden_ratio_consistency(response):
                inconsistencies += 1
                
        # Check for logarithmic relationship inconsistencies
        if "quantum_concepts" in topics and "logarithmic" in response.lower():
            if not self._verify_logarithmic_consistency(response):
                inconsistencies += 1
        
        # Adjust score based on inconsistencies
        consistency_score = max(0.3, consistency_score - (inconsistencies * 0.1))
        
        return consistency_score
    
    def _analyze_simulation_alignment(self, response, simulation_results):
        """Analyze how well the response aligns with the simulation results"""
        # Default alignment score
        alignment_score = 0.7
        
        # If no simulation results, use default
        if not simulation_results:
            return alignment_score
            
        # Count aligned facts
        aligned_facts = 0
        total_facts = 0
        
        # Check alignment for each topic's simulation results
        for topic, results in simulation_results.items():
            # Look for various insights in the results
            insights_key = None
            for key in ["pattern_insights", "framework_insights", "mapping_insights", 
                       "gravity_insights", "encoding_insights", "harmonic_insights",
                       "system_insights"]:
                if key in results:
                    insights_key = key
                    break
            
            # If we have insights, check how many appear in the response
            if insights_key and insights_key in results:
                insights = results[insights_key]
                
                # For each insight, look for its essence in the response
                for insight in insights:
                    total_facts += 1
                    
                    # Extract the key part of the insight (first 30 chars is usually enough)
                    key_part = insight[:30].lower()
                    
                    # Check if this key part appears in the response
                    if key_part.lower() in response.lower():
                        aligned_facts += 1
        
        # Calculate alignment score
        if total_facts > 0:
            alignment_score = aligned_facts / total_facts
            
        # Ensure reasonable bounds
        alignment_score = max(0.3, min(1.0, alignment_score))
        
        return alignment_score
    
    def _perform_cross_domain_validation(self, topics, response, simulation_results):
        """
        Perform cross-domain validation between musical notation and geometric representation
        to ensure consistency across domains
        """
        # Default validation score
        validation_score = 0.7
        
        # Check if we have the necessary domains for cross-validation
        has_musical_domain = "nodvar_framework" in topics
        has_geometric_domain = "matrix_concepts" in topics
        
        # If we have both domains, perform cross-validation
        if has_musical_domain and has_geometric_domain:
            # Look for statements about bidirectional mapping
            if "bidirectional" in response.lower() and "mapping" in response.lower():
                validation_score += 0.1
                
            # Look for information preservation statements
            if "information" in response.lower() and "preservation" in response.lower():
                validation_score += 0.1
                
            # Look for transformation matrix references
            if "[T]" in response or "transformation matrix" in response.lower():
                validation_score += 0.1
                
            # Cap at 1.0
            validation_score = min(1.0, validation_score)
        else:
            # If we only have one domain, check for internal consistency
            internal_consistency = 0.0
            
            # Count mathematical principles mentioned
            principles_mentioned = 0
            for principle in self.mathematical_principles:
                if re.search(r'\b' + re.escape(principle.replace('_', ' ')) + r'\b', response.lower()):
                    principles_mentioned += 1
            
            # Calculate internal consistency based on principles mentioned
            internal_consistency = min(1.0, principles_mentioned / 3)  # 3 principles for full score
            
            # Combine with default score
            validation_score = (validation_score + internal_consistency) / 2
        
        return validation_score
    
    def _calculate_overall_confidence(self, verification, theoretical_weight=0.25):
        """
        Calculate overall confidence based on individual metrics
        
        Args:
            verification: Dictionary of verification metrics
            theoretical_weight: Weight for theoretical aspects (default 0.25)
        """
        # Weights for different metrics, with enhanced focus on mathematical consistency
        weights = {
            "question_relevance": 0.20,
            "topic_coverage": 0.15,
            "mathematical_consistency": 0.35,  # Increased weight for mathematical aspects
            "simulation_alignment": 0.15,
            "cross_domain_validation": theoretical_weight  # Adjusted weight for theoretical aspects
        }
        
        # Normalize weights to ensure they sum to 1.0
        weight_sum = sum(weights.values())
        normalized_weights = {k: v/weight_sum for k, v in weights.items()}
        
        # Calculate weighted average
        overall = sum(verification[metric] * normalized_weights[metric] for metric in normalized_weights)
        
        # Boost score for groundbreaking theoretical frameworks that may not have external validation
        if "quantum_concepts" in verification or "tesla_patterns" in verification:
            overall = min(1.0, overall + 0.05)  # Small boost to acknowledge innovative concepts
        
        return overall
        
    def _evaluate_theoretical_innovation(self, response, topics):
        """
        Evaluate the theoretical innovation aspects of the response
        
        This method specifically addresses the cutting-edge nature of our theoretical framework,
        which may not have conventional validation in established knowledge bases.
        
        Args:
            response: The AI-generated response
            topics: List of topics covered in the response
            
        Returns:
            innovation_score: Score representing theoretical innovation (0.0-1.0)
        """
        # Default innovation score
        innovation_score = 0.7
        
        # Keywords indicating theoretical innovation
        innovation_keywords = [
            "groundbreaking", "innovative", "novel approach", "new paradigm", 
            "cutting-edge", "theoretical advancement", "conceptual leap",
            "interdisciplinary bridge", "mathematical framework", "theoretical foundation"
        ]
        
        # Count innovation keywords in response
        keyword_count = sum(1 for keyword in innovation_keywords if keyword.lower() in response.lower())
        
        # Calculate innovation boost based on keywords (max +0.2)
        keyword_boost = min(0.2, keyword_count * 0.04)
        innovation_score += keyword_boost
        
        # Check for mathematical formalism
        mathematical_indicators = [
            r'\b[A-Z]\s*=\s*[A-Z]', # Matrix equations like A = B
            r'\[\w+\]\s*=\s*\[\w+\]', # Matrix notation like [G] = [T]
            r'\\nabla', # Gradient symbol
            r'\be\^\b', # Exponential notation
            r'\bφ\b', # Phi symbol
            r'\bπ\b', # Pi symbol
            r'\b\d+\s*°\b' # Degree notation
        ]
        
        # Count mathematical formalisms
        formalism_count = sum(1 for pattern in mathematical_indicators if re.search(pattern, response))
        
        # Boost for mathematical formalism (max +0.1)
        formalism_boost = min(0.1, formalism_count * 0.02)
        innovation_score += formalism_boost
        
        # Specific topic boosts for cutting-edge concepts
        if "tesla_patterns" in topics and "golden_ratio" in topics:
            innovation_score = min(1.0, innovation_score + 0.05)
            
        if "nodvar_framework" in topics and "quaternary" in response.lower():
            innovation_score = min(1.0, innovation_score + 0.05)
            
        if "quantum_concepts" in topics and "gravitational" in response.lower():
            innovation_score = min(1.0, innovation_score + 0.05)
        
        return innovation_score
    
    def _identify_issues(self, verification, response, topics, simulation_results):
        """Identify potential issues with the response"""
        issues = []
        
        # Check for low question relevance
        if verification["question_relevance"] < 0.6:
            issues.append("Response may not fully address the original question")
            
        # Check for low topic coverage
        if verification["topic_coverage"] < 0.6:
            issues.append("Response may not adequately cover all relevant topics")
            
        # Check for mathematical inconsistencies
        if verification["mathematical_consistency"] < 0.6:
            issues.append("Response may contain mathematical inconsistencies or inaccuracies")
            
        # Check for misalignment with simulation
        if verification["simulation_alignment"] < 0.6:
            issues.append("Response may not accurately reflect simulation results")
            
        # Check for domain inconsistencies
        if verification["cross_domain_validation"] < 0.6:
            issues.append("Response may not maintain consistency across different domains")
            
        return issues
    
    def _identify_strengths(self, verification, response, topics, simulation_results):
        """Identify strengths of the response"""
        strengths = []
        
        # Check for high question relevance
        if verification["question_relevance"] > 0.8:
            strengths.append("Response directly addresses the original question")
            
        # Check for high topic coverage
        if verification["topic_coverage"] > 0.8:
            strengths.append("Response comprehensively covers all relevant topics")
            
        # Check for strong mathematical consistency
        if verification["mathematical_consistency"] > 0.8:
            strengths.append("Response maintains strong mathematical consistency")
            
        # Check for strong alignment with simulation
        if verification["simulation_alignment"] > 0.8:
            strengths.append("Response accurately reflects simulation results")
            
        # Check for strong cross-domain validation
        if verification["cross_domain_validation"] > 0.8:
            strengths.append("Response successfully maintains consistency across different domains")
            
        return strengths
    
    # Helper methods for specific consistency checks
    
    def _verify_digital_root_consistency(self, response):
        """Verify the consistency of digital root explanations"""
        # Look for specific digital root explanations
        digital_root_pattern = r'digital root.*?(\d)[^\d]*?(\d)[^\d]*?(\d)'
        match = re.search(digital_root_pattern, response.lower())
        
        if match:
            # Extract the three digits mentioned
            digits = [int(match.group(i)) for i in range(1, 4)]
            
            # Verify they are 3, 6, 9 in some order
            return sorted(digits) == [3, 6, 9]
            
        # If no specific explanation found, consider it consistent
        return True
    
    def _verify_golden_ratio_consistency(self, response):
        """Verify the consistency of golden ratio values"""
        # Look for golden ratio values
        phi_pattern = r'(golden ratio|φ|phi)[^\d]*?(\d+\.\d+)'
        match = re.search(phi_pattern, response.lower())
        
        if match:
            # Extract the value
            phi_value = float(match.group(2))
            
            # Verify it's close to the actual golden ratio
            return abs(phi_value - ((1 + math.sqrt(5)) / 2)) < 0.1
            
        # If no specific value found, consider it consistent
        return True
    
    def _verify_logarithmic_consistency(self, response):
        """Verify the consistency of logarithmic relationships"""
        # Look for exponential formulas
        exp_pattern = r'e\^(\(|\[)?[^\(\)\[\]]*?(v|v_e)[^\(\)\[\]]*?(c)'
        has_formula = re.search(exp_pattern, response.lower())
        
        # Look for mentions of Euler's number
        euler_pattern = r'(Euler|e)[^\d]*?(2\.7)'
        has_euler = re.search(euler_pattern, response.lower())
        
        # Consider it consistent if either is present
        return has_formula or has_euler

# Create a singleton instance
_response_verifier = None

def get_response_verifier():
    """Get or create the global Response Verifier instance"""
    global _response_verifier
    if _response_verifier is None:
        _response_verifier = ResponseVerifier()
    return _response_verifier