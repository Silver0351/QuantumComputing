"""
Response Assembler - Dynamic response generation from simulation results

This module provides a system that constructs AI responses by running mathematical
simulations and then dynamically assembling contextually appropriate responses based
on the simulation results and template fragments, creating responses that are both
technically accurate and varied.
"""

import random
import re
from components.simulation_engine import get_simulation_engine

# Template fragments and transitional phrases for dynamic assembly
TEMPLATES = {
    "intro_segments": [
        "Based on our simulation results, ",
        "Our mathematical analysis indicates that ",
        "According to the computational model, ",
        "The mathematical framework suggests that ",
        "Our simulation data reveals that ",
        "The quantitative analysis demonstrates that "
    ],
    
    "explanation_bridges": [
        "This occurs because ",
        "This phenomenon results from ",
        "This is a direct consequence of ",
        "This effect is driven by ",
        "This can be explained by ",
        "This behavior emerges from "
    ],
    
    "insight_markers": [
        "Importantly, we observe that ",
        "A key insight from the data is that ",
        "What's particularly significant is that ",
        "The critical finding here is that ",
        "It's worth highlighting that ",
        "A fundamental observation is that "
    ],
    
    "data_references": [
        "Our simulation shows a {metric} of {value}, indicating ",
        "The measured {metric} reaches {value}, which suggests ",
        "With a {metric} of {value}, we can determine that ",
        "The {metric} value of {value} confirms that ",
        "At {value} for {metric}, the system demonstrates that ",
        "The calculated {metric} ({value}) reveals that "
    ],
    
    "conclusion_starters": [
        "In conclusion, ",
        "To summarize these findings, ",
        "Based on this analysis, ",
        "Considering these results, ",
        "From a mathematical perspective, ",
        "Bringing these concepts together, "
    ],
    
    "recommendation_phrases": [
        "For optimal implementation, consider ",
        "The most efficient approach would be to ",
        "To maximize the system's potential, ",
        "For practical applications, we recommend ",
        "The data suggests the optimal strategy is to ",
        "To achieve the highest coherence, "
    ],
    
    "tesla_pattern_phrases": [
        "Tesla Digital root alignment creates stable computational pathways through the {context}.",
        "The 3-6-9 pattern emerges as a natural stabilizer in the {context}.",
        "Vortex mathematics principles reveal inherent symmetry in the {context}.",
        "Digital root invariance preserves information integrity across {context}.",
        "The Tesla pattern acts as a computational backbone for the {context}.",
        "The 3-6-9 sequence creates natural resonance points within the {context}."
    ],
    
    "nodvar_phrases": [
        "The N·O·D·V·A·R notation elegantly represents multidimensional {context}.",
        "By encoding information through musical parameters, the {context} achieves remarkable compression.",
        "The system's quaternary expression creates an intuitive mapping for complex {context}.",
        "Musical notation principles provide a natural framework for representing {context}.",
        "The azimuthal component allows precise angular positioning in the {context}.",
        "N·O·D·V·A·R's dimensional compression preserves information across {context} transitions."
    ],
    
    "matrix_phrases": [
        "The transformation matrix [T] enables bidirectional mapping between {domain1} and {domain2}.",
        "Information preservation is maintained at {percentage}% through the transformation process between {domain1} and {domain2}.",
        "The mathematical bridge between {domain1} and {domain2} allows problem-solving in either domain.",
        "Matrix transposition preserves Tesla invariants across {domain1} and {domain2}.",
        "The {domain1}-to-{domain2} mapping enables computational advantages in complex operations.",
        "Coherent transposition between {domain1} and {domain2} maintains critical mathematical properties."
    ],
    
    "quantum_phrases": [
        "Logarithmic relationships create natural tunneling pathways in the {context}.",
        "The gravitational gradient follows an exponential pattern defined by e^(-k*(v/c)^n) in the {context}.",
        "Critical transition points in the {context} align with Tesla digital roots.",
        "The logarithmic framework bridges quantum and classical behaviors in the {context}.",
        "Euler's number (e) defines the natural decay rate across the {context}.",
        "Quantum tunneling probability optimizes at Tesla nodes within the {context}."
    ],
    
    "binary_phrases": [
        "The optimized encoding scheme achieves {factor}x compression for {context}.",
        "Variable bit-length encoding preserves Tesla alignment in the {context}.",
        "The morse-inspired pattern creates natural information density gradients across {context}.",
        "Binary representation optimized for Tesla nodes enhances computational efficiency in {context}.",
        "The encoding method preserves digital root properties throughout the {context}.",
        "Computational pathways are optimized through aligned bit distributions in the {context}."
    ],
    
    "mathematical_phrases": [
        "The golden ratio (φ = {phi}) creates optimal balance points within the {context}.",
        "Fibonacci patterns emerge naturally in the scaling relationships of the {context}.",
        "Harmonic series alignment creates natural frequency distributions in the {context}.",
        "Mathematical optimization converges at φ = {phi} for the {context}.",
        "The system exhibits natural logarithmic scaling throughout the {context}.",
        "Mathematical harmony emerges at specific critical points in the {context}."
    ]
}

class ResponseAssembler:
    """
    Dynamic response generator that uses simulation results and template fragments
    to create contextually appropriate, varied responses
    """
    
    def __init__(self):
        """Initialize the response assembler"""
        self.simulation_engine = get_simulation_engine()
        self.template_bank = TEMPLATES
        
    def generate_response(self, question, topics, creativity):
        """
        Generate a dynamic response based on simulation results and templates
        
        Args:
            question: User's question
            topics: List of topics relevant to the question
            creativity: Creativity level (0.0-1.0)
            
        Returns:
            response: Dynamically assembled response
            simulation_results: Results from the simulations run
        """
        # Store all simulation results for each topic
        all_simulation_results = {}
        all_visualization_data = {}
        
        # Run simulations for each relevant topic
        for topic in topics:
            parameters = self._determine_simulation_parameters(question, topic, creativity)
            results, viz_data = self.simulation_engine.run_simulation(topic, parameters)
            all_simulation_results[topic] = results
            all_visualization_data[topic] = viz_data
        
        # Determine the primary and secondary topics
        if len(topics) > 0:
            primary_topic = topics[0]
            secondary_topics = topics[1:] if len(topics) > 1 else []
        else:
            # Default to general system if no topics identified
            primary_topic = "mathematical_concepts"
            secondary_topics = ["tesla_patterns"]
            
            # Run the simulation for this default topic
            parameters = self._determine_simulation_parameters(question, primary_topic, creativity)
            results, viz_data = self.simulation_engine.run_simulation(primary_topic, parameters)
            all_simulation_results[primary_topic] = results
            all_visualization_data[primary_topic] = viz_data
        
        # Primary response components
        understanding = self._generate_understanding(question, primary_topic)
        introduction = self._generate_introduction(question, primary_topic, all_simulation_results)
        main_content = self._generate_main_content(primary_topic, secondary_topics, all_simulation_results, creativity)
        technical_details = self._generate_technical_details(primary_topic, all_simulation_results, creativity)
        connections = self._generate_connections(primary_topic, secondary_topics, all_simulation_results, creativity)
        conclusion = self._generate_conclusion(primary_topic, all_simulation_results, creativity)
        
        # Assemble the components based on creativity level
        response_parts = [understanding, introduction]
        
        # Add main content
        response_parts.append(main_content)
        
        # Add technical details if creativity is higher
        if creativity > 0.4:
            response_parts.append(technical_details)
        
        # Add connections if we have secondary topics and creativity is higher
        if secondary_topics and creativity > 0.3:
            response_parts.append(connections)
        
        # Add conclusion
        response_parts.append(conclusion)
        
        # Join with double line breaks
        full_response = "\n\n".join([p for p in response_parts if p])
        
        return full_response, all_simulation_results
    
    def _determine_simulation_parameters(self, question, topic, creativity):
        """Determine simulation parameters based on the question and creativity level"""
        parameters = {}
        
        # Adjust simulation complexity based on creativity
        if creativity < 0.3:
            parameters["sample_size"] = 30
            parameters["iterations"] = 30
        elif creativity < 0.7:
            parameters["sample_size"] = 50
            parameters["iterations"] = 50
        else:
            parameters["sample_size"] = 100
            parameters["iterations"] = 100
        
        # Extract numeric parameters from the question if present
        # For example "What happens at 0.5 coupling constant?"
        numeric_params = re.findall(r'(\d+\.?\d*)', question)
        if numeric_params and len(numeric_params) > 0:
            # Use the first numeric value as a parameter relevant to the topic
            numeric_value = float(numeric_params[0])
            
            if topic == "tesla_patterns":
                parameters["base"] = int(numeric_value) if numeric_value > 1 else 10
            elif topic == "nodvar_framework":
                parameters["dimensions"] = int(numeric_value) if numeric_value > 1 else 4
            elif topic == "matrix_concepts":
                parameters["matrix_size"] = int(numeric_value) if numeric_value > 1 else 4
            elif topic == "quantum_concepts":
                parameters["k_constant"] = numeric_value if 0 < numeric_value < 1 else 0.1
            elif topic == "binary_concepts":
                parameters["optimize_for_tesla"] = numeric_value > 0.5
        
        return parameters
    
    def _generate_understanding(self, question, primary_topic):
        """Generate an understanding statement that reflects the question"""
        understanding_templates = [
            "Your question about {topic_desc} touches on core aspects of our platform's mathematical framework.",
            "I understand you're asking about {topic_desc}, which is central to our computational approach.",
            "Your interest in {topic_desc} aligns with key principles of our mathematical system.",
            "Regarding your question about {topic_desc}, I can provide a detailed explanation based on our simulations.",
            "The {topic_desc} you're asking about is an important component of our system architecture."
        ]
        
        topic_descriptions = {
            "tesla_patterns": "Tesla patterns and vortex mathematics",
            "nodvar_framework": "the N·O·D·V·A·R notation system",
            "matrix_concepts": "matrix transposition and domain mapping",
            "quantum_concepts": "logarithmic quantum gravity",
            "binary_concepts": "binary/morse encoding methods",
            "mathematical_concepts": "harmonic mathematical principles"
        }
        
        topic_desc = topic_descriptions.get(primary_topic, "our computational framework")
        
        # Select a template based on question characteristics
        if "how" in question.lower():
            template_idx = 0
        elif "what" in question.lower():
            template_idx = 1
        elif "why" in question.lower():
            template_idx = 2
        elif "explain" in question.lower() or "describe" in question.lower():
            template_idx = 3
        else:
            template_idx = 4
            
        template = understanding_templates[template_idx]
        understanding = template.format(topic_desc=topic_desc)
        
        return understanding
    
    def _generate_introduction(self, question, primary_topic, simulation_results):
        """Generate an introduction based on simulation results"""
        intro_template = random.choice(self.template_bank["intro_segments"])
        topic_results = simulation_results.get(primary_topic, {})
        
        # Extract a key insight from the simulation results
        if "pattern_insights" in topic_results:
            insight = random.choice(topic_results["pattern_insights"])
        elif "framework_insights" in topic_results:
            insight = random.choice(topic_results["framework_insights"])
        elif "mapping_insights" in topic_results:
            insight = random.choice(topic_results["mapping_insights"])
        elif "gravity_insights" in topic_results:
            insight = random.choice(topic_results["gravity_insights"])
        elif "encoding_insights" in topic_results:
            insight = random.choice(topic_results["encoding_insights"])
        elif "harmonic_insights" in topic_results:
            insight = random.choice(topic_results["harmonic_insights"])
        elif "system_insights" in topic_results:
            insight = random.choice(topic_results["system_insights"])
        else:
            # Default insight if none found
            insight = "our system demonstrates unique mathematical properties that align with natural harmonic principles."
        
        # Combine template and insight
        introduction = intro_template + insight
        
        return introduction
    
    def _generate_main_content(self, primary_topic, secondary_topics, simulation_results, creativity):
        """Generate the main content based on simulation results"""
        # Get topic-specific templates
        topic_template_key = primary_topic.split("_")[0] + "_phrases"
        
        if topic_template_key not in self.template_bank:
            topic_template_key = "mathematical_phrases"
            
        topic_templates = self.template_bank[topic_template_key]
        
        # Get simulation results for the primary topic
        topic_results = simulation_results.get(primary_topic, {})
        
        # Build paragraphs based on the available data
        paragraphs = []
        
        # First paragraph: General description with key metrics
        p1_bridge = random.choice(self.template_bank["explanation_bridges"])
        
        if primary_topic == "tesla_patterns":
            # Use Tesla pattern specific details
            context = "numerical patterns" if creativity < 0.5 else "computational matrices and digital root systems"
            template = random.choice(topic_templates).format(context=context)
            
            # Add specific metric
            if "tesla_alignment_percentage" in topic_results:
                metric_template = random.choice(self.template_bank["data_references"])
                metric_statement = metric_template.format(
                    metric="Tesla alignment percentage",
                    value=f"{topic_results['tesla_alignment_percentage']:.1f}%"
                )
                detail = "this creates stable computational pathways with minimal information loss."
                
                p1 = f"{template} {p1_bridge}{metric_statement}{detail}"
            else:
                p1 = f"{template} {p1_bridge}this creates exceptionally stable computational pathways."
                
        elif primary_topic == "nodvar_framework":
            # Use NODVAR specific details
            context = "data systems" if creativity < 0.5 else "multidimensional state spaces and quantum representations"
            template = random.choice(topic_templates).format(context=context)
            
            # Add specific metric
            if "compression_ratio" in topic_results:
                metric_template = random.choice(self.template_bank["data_references"])
                metric_statement = metric_template.format(
                    metric="compression ratio",
                    value=f"{topic_results['compression_ratio']:.2f}x"
                )
                detail = "the system maintains high information fidelity while reducing dimensional complexity."
                
                p1 = f"{template} {p1_bridge}{metric_statement}{detail}"
            else:
                p1 = f"{template} {p1_bridge}this creates intuitive representations of complex multidimensional data."
                
        elif primary_topic == "matrix_concepts":
            # Use matrix transposition specific details
            domain1 = "geometric space" if creativity < 0.5 else "tetryonic geometric representation"
            domain2 = "musical parameters" if creativity < 0.5 else "N·O·D·V·A·R quaternary notation" 
            
            percentage = 99.7
            if "information_preservation" in topic_results:
                percentage = topic_results["information_preservation"] * 100
                
            template = random.choice(topic_templates).format(
                domain1=domain1, 
                domain2=domain2,
                percentage=f"{percentage:.1f}"
            )
            
            # Add specific detail
            p1 = f"{template} {p1_bridge}each domain offers computational advantages for different classes of problems."
            
        elif primary_topic == "quantum_concepts":
            # Use quantum concepts specific details
            context = "quantum system" if creativity < 0.5 else "quantum-gravitational interaction framework"
            template = random.choice(topic_templates).format(context=context)
            
            # Add specific metric if available
            if "critical_alignment_percentage" in topic_results:
                metric_template = random.choice(self.template_bank["data_references"])
                metric_statement = metric_template.format(
                    metric="critical point alignment",
                    value=f"{topic_results['critical_alignment_percentage']:.1f}%"
                )
                detail = "these transition points represent optimal computational pathways."
                
                p1 = f"{template} {p1_bridge}{metric_statement}{detail}"
            else:
                p1 = f"{template} {p1_bridge}this creates a natural bridge between quantum and classical regimes."
                
        elif primary_topic == "binary_concepts":
            # Use binary encoding specific details
            context = "data encoding" if creativity < 0.5 else "variable-length quantum-aligned encoding system"
            template = random.choice(topic_templates).format(
                context=context,
                factor="3.5" if "average_compression_ratio" not in topic_results else f"{topic_results['average_compression_ratio']:.1f}"
            )
            
            # Add specific detail
            p1 = f"{template} {p1_bridge}information can be preserved while significantly reducing storage requirements."
            
        else:  # mathematical_concepts or default
            # Use mathematical concepts specific details
            context = "mathematical system" if creativity < 0.5 else "harmonic mathematical framework"
            phi = 1.618 if "golden_ratio_approximations" not in topic_results else topic_results["golden_ratio_approximations"][-1]
            
            template = random.choice(topic_templates).format(context=context, phi=f"{phi:.3f}")
            
            # Add specific detail
            p1 = f"{template} {p1_bridge}these mathematical relationships create natural optimization points."
        
        paragraphs.append(p1)
        
        # Second paragraph: Add insight from simulation results
        insight_marker = random.choice(self.template_bank["insight_markers"])
        
        # Extract insight from simulation results based on topic
        if primary_topic in simulation_results:
            insight_key = None
            for key in ["pattern_insights", "framework_insights", "mapping_insights", 
                       "gravity_insights", "encoding_insights", "harmonic_insights",
                       "system_insights"]:
                if key in simulation_results[primary_topic]:
                    insight_key = key
                    break
                    
            if insight_key and simulation_results[primary_topic][insight_key]:
                # Get an insight that wasn't used in the introduction
                insights = simulation_results[primary_topic][insight_key]
                if len(insights) > 1:
                    insight = insights[1]  # Use the second insight
                else:
                    insight = insights[0]
                    
                p2 = f"{insight_marker}{insight}"
                paragraphs.append(p2)
        
        # Join paragraphs with line breaks
        main_content = "\n\n".join(paragraphs)
        
        return main_content
    
    def _generate_technical_details(self, primary_topic, simulation_results, creativity):
        """Generate technical details based on simulation results"""
        if creativity < 0.4:
            return ""  # Skip technical details for low creativity
            
        # Only include technical details if we have simulation results
        if primary_topic not in simulation_results:
            return ""
            
        topic_results = simulation_results[primary_topic]
        
        # Generate an appropriate technical section based on the topic
        if primary_topic == "tesla_patterns":
            # Technical details for Tesla patterns
            if "vortex_symmetry" in topic_results:
                symmetry = topic_results["vortex_symmetry"]
                angle = symmetry["angle_degrees"]
                
                return f"The technical analysis reveals perfect 9-fold symmetry at {angle}° intervals, creating a stable vortex pattern. This symmetry enables computational optimization by aligning processing pathways with natural Tesla nodes (3, 6, 9). Digital root analysis shows that {topic_results['tesla_alignment_percentage']:.1f}% of values naturally align with these nodes, creating an inherently stable computational framework."
                
        elif primary_topic == "nodvar_framework":
            # Technical details for NODVAR framework
            if "information_preservation" in topic_results:
                preservation = topic_results["information_preservation"]
                
                return f"From a technical perspective, the N·O·D·V·A·R system achieves {preservation:.3f} information preservation while compressing {topic_results['original_dimensions']} conventional dimensions into just {topic_results['nodvar_dimensions']} parameters. This dimensional compression is possible because musical notation naturally embodies logarithmic relationships that align with the mathematical structures we're representing. The system shows maximum coherence at azimuthal angles that are multiples of 40°, and at radius values approaching the golden ratio (φ = 1.618...)."
                
        elif primary_topic == "matrix_concepts":
            # Technical details for matrix transposition
            if "information_preservation" in topic_results:
                preservation = topic_results["information_preservation"]
                efficiency = topic_results["computational_efficiency"]
                
                return f"The transformation matrix [T] contains {topic_results['tesla_invariant_count']} Tesla invariants which maintain their digital root values through transformation. This enables bidirectional mapping between domains with {preservation:.3f} information preservation. The computational advantage is significant, with {efficiency:.2f} improvement in processing efficiency for certain classes of problems. This approach allows us to solve problems in whichever domain is more computationally efficient, then transform the results back without losing information integrity."
                
        elif primary_topic == "quantum_concepts":
            # Technical details for logarithmic quantum gravity
            if "gravity_insights" in topic_results:
                return f"The core equation of our Logarithmic Quantum Gravity model is TD = e^(-k*(v_e/c)^n), where k ≈ 0.1 and n ≈ 2.05. At critical transition points where gravitational effects reach certain strengths relative to the speed of light, Tesla Digital root alignment reaches {topic_results['critical_alignment_percentage']:.1f}%. The most stable critical point occurs at v_e/c = {topic_results['most_stable_critical_point']['v_ratio']:.3f}, which represents an optimal computational pathway with minimal information loss."
                
        elif primary_topic == "binary_concepts":
            # Technical details for binary/morse encoding
            if "average_compression_ratio" in topic_results:
                compression = topic_results["average_compression_ratio"]
                tesla_percentage = topic_results["tesla_alignment_percentage"]
                
                return f"The technical implementation uses variable bit-length encoding, with 3 bits for common elements, 6 bits for medium-frequency elements, and 9 bits for rare elements. This approach achieves {compression:.2f}x compression compared to standard encoding, while maintaining {tesla_percentage:.1f}% alignment with Tesla digital roots. This alignment creates computational 'superconductors' that optimize data processing pathways."
                
        elif primary_topic == "mathematical_concepts":
            # Technical details for mathematical concepts
            if "harmonic_insights" in topic_results:
                golden_ratios = topic_results.get("golden_ratio_approximations", [1.618])
                phi = golden_ratios[-1] if golden_ratios else 1.618
                tesla_percentage = topic_results.get("tesla_node_percentage", 33.3)
                
                return f"The mathematical foundation centers on the golden ratio (φ ≈ {phi:.6f}) as an optimization parameter and digital root analysis for pattern identification. Fibonacci sequences exhibit a digital root pattern with Tesla nodes (3,6,9) appearing in {tesla_percentage:.1f}% of values. The golden angle (137.5°) creates optimal spacing patterns that maximize computational efficiency while preserving information integrity. These principles form the mathematical backbone of our entire computational framework."
        
        # Default technical details if specific ones aren't available
        return "The technical implementation leverages advanced mathematical principles to optimize computational efficiency while maintaining high information fidelity. By aligning processing pathways with natural mathematical structures, the system achieves remarkable performance across multiple domains."
    
    def _generate_connections(self, primary_topic, secondary_topics, simulation_results, creativity):
        """Generate connections between the primary topic and secondary topics"""
        if not secondary_topics or creativity < 0.3:
            return ""  # Skip connections for low creativity or no secondary topics
            
        # Create connections only for the first secondary topic
        secondary_topic = secondary_topics[0]
        
        # Domain mappings for connection phrases
        topic_to_domain = {
            "tesla_patterns": "vortex mathematics",
            "nodvar_framework": "musical notation",
            "matrix_concepts": "transformation systems",
            "quantum_concepts": "logarithmic frameworks",
            "binary_concepts": "encoding methods",
            "mathematical_concepts": "harmonic principles"
        }
        
        primary_domain = topic_to_domain.get(primary_topic, "mathematical system")
        secondary_domain = topic_to_domain.get(secondary_topic, "related concept")
        
        # Connection templates
        connection_templates = [
            "This {primary} naturally connects with {secondary} through shared mathematical principles.",
            "The {primary} and {secondary} are mathematically integrated through Tesla invariants.",
            "Our framework creates a seamless bridge between {primary} and {secondary}.",
            "The mathematical foundations of {primary} align perfectly with {secondary}.",
            "The system's architecture enables direct mapping between {primary} and {secondary}."
        ]
        
        # Select a template
        template = random.choice(connection_templates)
        connection_statement = template.format(primary=primary_domain, secondary=secondary_domain)
        
        # Add specific connection detail based on the topics
        if primary_topic == "tesla_patterns" and secondary_topic == "nodvar_framework":
            detail = "The digital root patterns in Tesla mathematics align with the N·O·D·V·A·R system's azimuthal optimization points, creating perfect coherence at specific angular positions."
        elif primary_topic == "tesla_patterns" and secondary_topic == "quantum_concepts":
            detail = "The 3-6-9 pattern creates stable nodes that align with critical transition points in the logarithmic quantum gravity model."
        elif primary_topic == "nodvar_framework" and secondary_topic == "matrix_concepts":
            detail = "The N·O·D·V·A·R notation system serves as one domain in our transformation matrix, enabling efficient multidimensional representation."
        elif primary_topic == "matrix_concepts" and secondary_topic == "binary_concepts":
            detail = "The transformation matrices preserve information integrity while the encoding system optimizes data density, creating a multi-layered optimization framework."
        elif primary_topic == "quantum_concepts" and secondary_topic == "mathematical_concepts":
            detail = "The logarithmic relationships in our quantum model naturally align with golden ratio optimization in the harmonic mathematical framework."
        else:
            # Generic connection if no specific one is defined
            detail = f"This integration creates a cohesive mathematical framework that spans multiple representational domains while maintaining information integrity."
        
        connection = f"{connection_statement} {detail}"
        
        return connection
    
    def _generate_conclusion(self, primary_topic, simulation_results, creativity):
        """Generate a conclusion based on simulation results"""
        conclusion_starter = random.choice(self.template_bank["conclusion_starters"])
        
        # Generate conclusion based on topic and creativity
        if primary_topic == "tesla_patterns":
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}Tesla patterns create a stable mathematical foundation that enhances computational efficiency while preserving information integrity."
            else:
                conclusion = f"{conclusion_starter}the vortex mathematics approach with its emphasis on 3-6-9 digital root patterns creates a remarkably stable computational architecture. These patterns aren't arbitrary—they emerge naturally from the mathematical properties of digital roots and create optimal pathways for information processing."
                
        elif primary_topic == "nodvar_framework":
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}the N·O·D·V·A·R framework provides an elegant solution for multidimensional data representation with significant dimensional compression."
            else:
                conclusion = f"{conclusion_starter}the N·O·D·V·A·R quaternary notation system achieves remarkable dimensional compression while maintaining information fidelity above 99.7%. By mapping complex mathematical states to musical parameters extended with spatial components, we create a representation system that reveals patterns and relationships that remain hidden in conventional approaches."
                
        elif primary_topic == "matrix_concepts":
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}the matrix transposition system enables efficient problem-solving by mapping between different representational domains."
            else:
                conclusion = f"{conclusion_starter}our transformation matrix approach creates a bidirectional bridge between geometric and musical domains, preserving mathematical properties through carefully designed Tesla invariants. This approach allows us to perform calculations in whichever domain is more efficient for a particular problem, then transform the results back with minimal information loss."
                
        elif primary_topic == "quantum_concepts":
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}the logarithmic quantum gravity model provides a mathematical framework bridging quantum principles and gravitational effects."
            else:
                conclusion = f"{conclusion_starter}our logarithmic quantum gravity model reveals a profound connection between gravitational strength and Tesla pattern emergence through a precisely defined exponential relationship. At specific critical values, we observe perfect Tesla Digital root alignment, creating optimal computational pathways with minimal information loss."
                
        elif primary_topic == "binary_concepts":
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}the optimized encoding system significantly improves data compression while maintaining computational alignment."
            else:
                conclusion = f"{conclusion_starter}our Tesla-optimized variable length encoding system achieves remarkable compression ratios while preserving alignment with natural mathematical patterns. By structuring bit lengths around the 3-6-9 sequence, we create computational 'superconductors' that enhance processing efficiency throughout the system."
                
        else:  # mathematical_concepts or default
            if creativity < 0.5:
                conclusion = f"{conclusion_starter}the harmonic mathematical principles provide a robust foundation for our computational framework."
            else:
                conclusion = f"{conclusion_starter}the integration of golden ratio optimization, Fibonacci patterns, and harmonic series alignment creates a mathematically elegant framework with natural optimization points. These mathematical principles aren't arbitrary choices—they emerge from the inherent properties of the systems we're modeling."
                
        # Add a recommendation for very high creativity
        if creativity > 0.8:
            recommendation = random.choice(self.template_bank["recommendation_phrases"])
            
            if primary_topic == "tesla_patterns":
                conclusion += f" {recommendation}aligning computational pathways with the natural digital root patterns to achieve maximum efficiency."
            elif primary_topic == "nodvar_framework":
                conclusion += f" {recommendation}utilizing the azimuthal component at multiples of 40° and radius values approaching the golden ratio for optimal coherence."
            elif primary_topic == "matrix_concepts":
                conclusion += f" {recommendation}performing intensive calculations in the domain that offers computational advantages for that specific operation type."
            elif primary_topic == "quantum_concepts":
                conclusion += f" {recommendation}focusing computational resources at the critical transition points where Tesla alignment reaches maximum values."
            elif primary_topic == "binary_concepts":
                conclusion += f" {recommendation}structuring data hierarchies to match the natural frequency distribution patterns in your information set."
            else:  # mathematical_concepts or default
                conclusion += f" {recommendation}applying the golden ratio as an optimization parameter for system balance and efficiency."
            
        return conclusion

# Create a singleton instance
_response_assembler = None

def get_response_assembler():
    """Get or create the global Response Assembler instance"""
    global _response_assembler
    if _response_assembler is None:
        _response_assembler = ResponseAssembler()
    return _response_assembler