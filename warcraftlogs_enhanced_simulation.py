"""
WarcraftLogs + WeakAuras Enhanced Meta Logic Simulation
Implementing raid-style scaling mechanics with parse analytics for consciousness evolution optimization.
"""

import numpy as np
import time
from collections import defaultdict, deque
import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass
class PathwayPerformanceLog:
    """Individual pathway performance log entry (like player performance log)"""
    timestamp: float
    pathway_id: int
    accuracy: float
    stability: float
    tesla_activation: bool
    foundation_strength: float
    cognitive_load: float

@dataclass
class EncounterMetrics:
    """Encounter-wide metrics (like raid encounter analysis)"""
    encounter_type: str
    difficulty: str
    pathway_count: int
    total_duration: float
    overall_accuracy: float
    stability_uptime: float
    tesla_coordination_score: float
    parse_percentile: float

class CognitiveCombatLogger:
    """
    WarcraftLogs-style combat logging for consciousness evolution encounters.
    Tracks performance metrics across multiple pathways with microsecond precision.
    """
    
    def __init__(self):
        self.event_log = []
        self.pathway_logs = defaultdict(list)
        self.encounter_history = []
        self.parse_database = defaultdict(list)  # Historical performance data
        
    def log_event(self, timestamp: float, event_type: str, pathway_id: int, 
                  accuracy: float, stability: float, tesla_active: bool, 
                  foundation_strength: float, cognitive_load: float):
        """Log individual pathway event with WarcraftLogs precision"""
        
        log_entry = PathwayPerformanceLog(
            timestamp=timestamp,
            pathway_id=pathway_id,
            accuracy=accuracy,
            stability=stability,
            tesla_activation=tesla_active,
            foundation_strength=foundation_strength,
            cognitive_load=cognitive_load
        )
        
        self.pathway_logs[pathway_id].append(log_entry)
        self.event_log.append((timestamp, event_type, pathway_id, log_entry))
    
    def calculate_parse_percentile(self, current_performance: float, encounter_type: str, 
                                  difficulty: str, pathway_count: int) -> float:
        """Calculate parse percentile based on historical data"""
        
        # Get comparable encounters from parse database
        historical_performances = []
        for encounter in self.parse_database[(encounter_type, difficulty, pathway_count)]:
            historical_performances.append(encounter.overall_accuracy)
        
        if len(historical_performances) < 5:  # Not enough data yet
            return 50.0  # Assume median performance
        
        # Calculate percentile
        historical_performances.sort()
        percentile = (sum(1 for p in historical_performances if p < current_performance) / 
                     len(historical_performances)) * 100
        
        return min(99.9, max(0.1, percentile))
    
    def analyze_uptime_efficiency(self, pathway_id: int, start_time: float, 
                                 end_time: float) -> Dict[str, float]:
        """Analyze buff/state uptime efficiency like WarcraftLogs"""
        
        logs = [log for log in self.pathway_logs[pathway_id] 
                if start_time <= log.timestamp <= end_time]
        
        if not logs:
            return {"stability_uptime": 0.0, "tesla_uptime": 0.0, "efficiency_score": 0.0}
        
        total_duration = end_time - start_time
        stable_time = sum(1 for log in logs if log.stability > 0.7)
        tesla_time = sum(1 for log in logs if log.tesla_activation)
        
        stability_uptime = (stable_time / len(logs)) * 100 if logs else 0
        tesla_uptime = (tesla_time / len(logs)) * 100 if logs else 0
        efficiency_score = (stability_uptime * 0.6 + tesla_uptime * 0.4) / 100
        
        return {
            "stability_uptime": stability_uptime,
            "tesla_uptime": tesla_uptime, 
            "efficiency_score": efficiency_score
        }
    
    def store_encounter_metrics(self, encounter_type: str, difficulty: str, 
                               pathway_count: int, duration: float, 
                               accuracy: float, stability_uptime: float,
                               tesla_coordination: float, parse_percentile: float):
        """Store encounter metrics for future parse analysis"""
        
        encounter = EncounterMetrics(
            encounter_type=encounter_type,
            difficulty=difficulty,
            pathway_count=pathway_count,
            total_duration=duration,
            overall_accuracy=accuracy,
            stability_uptime=stability_uptime,
            tesla_coordination_score=tesla_coordination,
            parse_percentile=parse_percentile
        )
        
        self.encounter_history.append(encounter)
        self.parse_database[(encounter_type, difficulty, pathway_count)].append(encounter)

class EnhancedWeakAurasLogic:
    """
    Enhanced WeakAuras-style conditional logic with dynamic thresholds and priority queues.
    """
    
    def __init__(self, combat_logger: CognitiveCombatLogger):
        self.logger = combat_logger
        self.adaptive_thresholds = {
            'pathway_strength': 0.5,
            'tesla_activation': 0.3,
            'stability_minimum': 0.6,
            'fatigue_critical': 0.8
        }
        
        # Priority queue for conditional operations
        self.priority_operations = [
            ('neural_fatigue_critical', 1, self._handle_fatigue_critical),
            ('foundation_stability_loss', 2, self._handle_stability_loss),
            ('tesla_amplification_opportunity', 3, self._handle_tesla_opportunity),
            ('pathway_optimization', 4, self._handle_pathway_optimization),
            ('coherence_maintenance', 5, self._handle_coherence_maintenance)
        ]
    
    def update_adaptive_thresholds(self, parse_percentile: float, encounter_complexity: float):
        """Update thresholds based on performance and encounter difficulty"""
        
        # Lower thresholds for lower-performing encounters to be more lenient
        # Raise thresholds for high-performing encounters to maintain excellence
        performance_factor = parse_percentile / 100.0
        complexity_factor = encounter_complexity
        
        self.adaptive_thresholds['pathway_strength'] = 0.3 + (performance_factor * complexity_factor * 0.4)
        self.adaptive_thresholds['tesla_activation'] = 0.2 + (performance_factor * 0.3)
        self.adaptive_thresholds['stability_minimum'] = 0.4 + (performance_factor * complexity_factor * 0.3)
        self.adaptive_thresholds['fatigue_critical'] = 0.9 - (performance_factor * 0.2)
    
    def evaluate_priority_queue(self, state: Dict, timestamp: float) -> List[str]:
        """Evaluate priority queue and return ordered list of actions to execute"""
        
        actions_to_execute = []
        
        for condition_name, priority, handler_func in self.priority_operations:
            if handler_func(state):
                actions_to_execute.append(condition_name)
        
        return actions_to_execute
    
    def _handle_fatigue_critical(self, state: Dict) -> bool:
        """Priority 1: Handle critical neural fatigue"""
        total_cognitive_load = sum(state.get('pathway_loads', []))
        return total_cognitive_load > self.adaptive_thresholds['fatigue_critical']
    
    def _handle_stability_loss(self, state: Dict) -> bool:
        """Priority 2: Handle foundation stability loss"""
        foundation_strength = state.get('foundation_strength', 1.0)
        return foundation_strength < self.adaptive_thresholds['stability_minimum']
    
    def _handle_tesla_opportunity(self, state: Dict) -> bool:
        """Priority 3: Handle Tesla amplification opportunities"""
        tesla_potential = state.get('tesla_potential', 0.0)
        return tesla_potential > self.adaptive_thresholds['tesla_activation']
    
    def _handle_pathway_optimization(self, state: Dict) -> bool:
        """Priority 4: Handle pathway strength optimization"""
        avg_pathway_strength = np.mean(state.get('pathway_strengths', [0]))
        return avg_pathway_strength > self.adaptive_thresholds['pathway_strength']
    
    def _handle_coherence_maintenance(self, state: Dict) -> bool:
        """Priority 5: Handle octave coherence maintenance"""
        coherence = state.get('octave_coherence', 0.0)
        return coherence < 0.5  # Always try to maintain coherence

class RaidScalingSimulator:
    """
    Implements WoW raid scaling mechanics for consciousness evolution encounters.
    Flexible scaling based on pathway count (raid members) with mythic-style fixed scaling.
    """
    
    def __init__(self):
        # Raid difficulty configurations
        self.difficulty_configs = {
            'normal': {
                'scaling_type': 'flexible',
                'min_pathways': 2,
                'max_pathways': 5,
                'complexity_base': 1.0,
                'accuracy_requirement': 0.80
            },
            'heroic': {
                'scaling_type': 'flexible', 
                'min_pathways': 3,
                'max_pathways': 7,
                'complexity_base': 1.3,
                'accuracy_requirement': 0.85
            },
            'mythic': {
                'scaling_type': 'fixed',
                'min_pathways': 5,
                'max_pathways': 5,  # Fixed like mythic raids
                'complexity_base': 1.6,
                'accuracy_requirement': 0.90
            }
        }
        
        self.logger = CognitiveCombatLogger()
        self.weakauras = EnhancedWeakAurasLogic(self.logger)
        
        # Enhanced configurations with raid scaling
        self.base_configs = {
            'E7': {'tunneling_nodes': [1, 5], 'flip_interval': 7, 'octave_space': 49},
            'E8': {'tunneling_nodes': [1, 3, 5], 'flip_interval': 8, 'octave_space': 49},
            'E9': {'tunneling_nodes': [1, 3, 5], 'flip_interval': 9, 'octave_space': 49},
            'E10': {'tunneling_nodes': [1, 3, 5], 'flip_interval': 10, 'octave_space': 49},
            'E11': {'tunneling_nodes': [1, 3, 5], 'flip_interval': 11, 'octave_space': 49}
        }
    
    def _digital_root(self, n):
        """Calculate digital root for Tesla node analysis"""
        n = abs(int(n))
        while n >= 10:
            n = sum(int(digit) for digit in str(n))
        return n
    
    def _calculate_scaling_factor(self, pathway_count: int, difficulty: str) -> float:
        """Calculate raid-style scaling factor based on pathway count and difficulty"""
        
        config = self.difficulty_configs[difficulty]
        
        if config['scaling_type'] == 'fixed':
            # Mythic-style: fixed pathway count, no scaling
            return config['complexity_base']
        else:
            # Flexible scaling: complexity increases with pathway count
            base_complexity = config['complexity_base']
            scaling_factor = (pathway_count - config['min_pathways']) / (config['max_pathways'] - config['min_pathways'])
            return base_complexity * (1.0 + scaling_factor * 0.5)
    
    def _assign_pathway_roles(self, pathway_count: int) -> Dict[int, str]:
        """Assign WoW-style roles to pathways (Tank/DPS/Healer = Foundation/Tesla/Stability)"""
        
        roles = {}
        
        # Always assign foundation roles first (tanks)
        foundation_count = max(1, pathway_count // 3)
        for i in range(foundation_count):
            roles[i] = 'foundation'
        
        # Assign Tesla roles (DPS)
        tesla_count = max(1, pathway_count // 2)
        for i in range(foundation_count, foundation_count + tesla_count):
            if i < pathway_count:
                roles[i] = 'tesla'
        
        # Assign stability roles (healers)
        for i in range(foundation_count + tesla_count, pathway_count):
            roles[i] = 'stability'
        
        return roles
    
    def simulate_raid_encounter(self, lie_group: str, difficulty: str, pathway_count: int,
                               problem_data: List, encounter_name: str = "Consciousness Evolution") -> Dict:
        """
        Simulate a raid-style consciousness evolution encounter with scaling mechanics.
        """
        
        difficulty_config = self.difficulty_configs[difficulty]
        
        # Validate pathway count for difficulty
        if (pathway_count < difficulty_config['min_pathways'] or 
            pathway_count > difficulty_config['max_pathways']):
            return {"error": f"Invalid pathway count {pathway_count} for {difficulty} difficulty"}
        
        base_config = self.base_configs[lie_group]
        scaling_factor = self._calculate_scaling_factor(pathway_count, difficulty)
        pathway_roles = self._assign_pathway_roles(pathway_count)
        
        # Initialize pathways with role-based starting strengths
        pathways = np.zeros(pathway_count)
        for pathway_id, role in pathway_roles.items():
            if role == 'foundation':
                pathways[pathway_id] = 0.4  # Tanks start stronger
            elif role == 'tesla':
                pathways[pathway_id] = 0.3  # DPS start moderate
            else:  # stability
                pathways[pathway_id] = 0.2  # Healers start lower but grow
        
        flat_data = np.array(problem_data).flatten()
        encounter_start = time.time()
        
        # Simulation parameters
        iterations = base_config['flip_interval'] * 2
        accuracy_scores = []
        stability_scores = []
        tesla_coordination_events = 0
        
        # Update adaptive thresholds based on difficulty
        encounter_complexity = scaling_factor / difficulty_config['complexity_base']
        initial_parse_percentile = 50.0  # Start at median
        self.weakauras.update_adaptive_thresholds(initial_parse_percentile, encounter_complexity)
        
        print(f"\n=== {encounter_name} ({difficulty.upper()}) ===")
        print(f"Lie Group: {lie_group}, Pathways: {pathway_count}, Scaling: {scaling_factor:.2f}")
        print(f"Pathway Roles: {pathway_roles}")
        print(f"Adaptive Thresholds: {self.weakauras.adaptive_thresholds}")
        
        for iteration in range(iterations):
            iteration_start = encounter_start + (iteration * 0.1)  # 100ms per iteration
            iteration_accuracy = 0.0
            
            # Build current state for WeakAuras evaluation
            current_state = {
                'pathway_strengths': pathways.tolist(),
                'pathway_loads': (pathways ** 2).tolist(),  # Cognitive load increases exponentially
                'foundation_strength': np.mean([pathways[i] for i, role in pathway_roles.items() if role == 'foundation']),
                'tesla_potential': 0.0,
                'octave_coherence': np.cos(2 * np.pi * iteration / base_config['octave_space'])
            }
            
            # Process each data element with raid coordination
            tesla_activations_this_iteration = 0
            
            for i, value in enumerate(flat_data):
                digital_root = self._digital_root(value)
                
                # Tesla potential calculation
                if digital_root in [3, 6, 9]:
                    current_state['tesla_potential'] += digital_root / 9.0
                    tesla_activations_this_iteration += 1
                
                # Pathway selection with role consideration
                base_pathway = (digital_root + iteration) % pathway_count
                
                # Role-based pathway processing
                pathway_role = pathway_roles[base_pathway]
                
                if digital_root in base_config['tunneling_nodes']:
                    if pathway_role == 'foundation' and digital_root in [1, 5]:
                        pathways[base_pathway] += 1.2 * scaling_factor  # Foundation bonus
                    elif pathway_role == 'tesla' and digital_root == 3:
                        pathways[base_pathway] += 1.0 * scaling_factor  # Tesla bonus
                    else:
                        pathways[base_pathway] += 0.8 * scaling_factor  # Standard
                
                # Calculate element accuracy with role modifier
                role_multiplier = {'foundation': 1.1, 'tesla': 1.0, 'stability': 0.9}[pathway_role]
                pathway_strength = pathways[base_pathway] * role_multiplier
                element_accuracy = min(1.0, pathway_strength / (2.0 * scaling_factor))
                iteration_accuracy += element_accuracy
                
                # Log pathway performance
                self.logger.log_event(
                    timestamp=iteration_start + (i * 0.01),
                    event_type="element_processing",
                    pathway_id=base_pathway,
                    accuracy=element_accuracy,
                    stability=1.0 - np.std(pathways) if len(pathways) > 1 else 1.0,
                    tesla_active=(digital_root in [3, 6, 9]),
                    foundation_strength=current_state['foundation_strength'],
                    cognitive_load=pathways[base_pathway] ** 2
                )
            
            # Evaluate WeakAuras priority queue
            priority_actions = self.weakauras.evaluate_priority_queue(current_state, iteration_start)
            
            print(f"  Iteration {iteration:2d}: Tesla activations={tesla_activations_this_iteration}, "
                  f"Actions={priority_actions}")
            
            # Apply priority-based modifications
            if 'neural_fatigue_critical' in priority_actions:
                pathways *= 0.85  # Significant reduction for critical fatigue
                print(f"    → Applied fatigue reduction (15%)")
            
            if 'foundation_stability_loss' in priority_actions:
                # Boost foundation pathways
                for pathway_id, role in pathway_roles.items():
                    if role == 'foundation':
                        pathways[pathway_id] *= 1.2
                print(f"    → Applied foundation stabilization")
            
            if 'tesla_amplification_opportunity' in priority_actions:
                # Tesla coordination bonus
                tesla_coordination_events += 1
                for pathway_id, role in pathway_roles.items():
                    if role == 'tesla':
                        pathways[pathway_id] *= (1 + current_state['tesla_potential'] * 0.3)
                print(f"    → Applied Tesla coordination (potential={current_state['tesla_potential']:.2f})")
            
            if 'pathway_optimization' in priority_actions:
                pathways *= 1.05  # Small optimization boost
                print(f"    → Applied pathway optimization")
            
            # Apply tennis racket flip
            if iteration % base_config['flip_interval'] == (base_config['flip_interval'] - 1):
                flip_strength = 49.0 / base_config['octave_space'] / scaling_factor
                pathways *= (1 + flip_strength * 0.1)
                print(f"    → Applied tennis racket flip (strength={flip_strength:.3f})")
            
            # Calculate iteration metrics
            avg_accuracy = iteration_accuracy / len(flat_data)
            stability = 1.0 - np.std(pathways) if len(pathways) > 1 else 1.0
            
            accuracy_scores.append(avg_accuracy)
            stability_scores.append(stability)
        
        encounter_end = time.time()
        encounter_duration = encounter_end - encounter_start
        
        # Calculate final performance metrics
        final_accuracy = np.mean(accuracy_scores)
        final_stability = np.mean(stability_scores)
        convergence = 1.0 - np.std(accuracy_scores[-5:]) if len(accuracy_scores) >= 5 else 0.0
        
        # Calculate uptime metrics for all pathways
        uptime_analyses = {}
        for pathway_id in range(pathway_count):
            uptime_analyses[pathway_id] = self.logger.analyze_uptime_efficiency(
                pathway_id, encounter_start, encounter_end
            )
        
        avg_stability_uptime = np.mean([analysis['stability_uptime'] for analysis in uptime_analyses.values()])
        tesla_coordination_score = tesla_coordination_events / max(1, iterations // 3)  # Normalize
        
        # Calculate parse percentile
        parse_percentile = self.logger.calculate_parse_percentile(
            final_accuracy, encounter_name, difficulty, pathway_count
        )
        
        # Store encounter metrics
        self.logger.store_encounter_metrics(
            encounter_name, difficulty, pathway_count, encounter_duration,
            final_accuracy, avg_stability_uptime, tesla_coordination_score, parse_percentile
        )
        
        # Determine if encounter requirements met
        accuracy_requirement = difficulty_config['accuracy_requirement']
        encounter_success = final_accuracy >= accuracy_requirement
        
        performance_metrics = {
            'encounter_success': encounter_success,
            'final_accuracy': final_accuracy,
            'accuracy_requirement': accuracy_requirement,
            'final_stability': final_stability,
            'convergence': convergence,
            'stability_uptime': avg_stability_uptime,
            'tesla_coordination_score': tesla_coordination_score,
            'parse_percentile': parse_percentile,
            'pathway_roles': pathway_roles,
            'scaling_factor': scaling_factor,
            'encounter_duration': encounter_duration,
            'uptime_analyses': uptime_analyses,
            'overall_score': (final_accuracy * 0.4 + final_stability * 0.3 + 
                            convergence * 0.2 + tesla_coordination_score * 0.1)
        }
        
        print(f"\n  ENCOUNTER RESULT: {'SUCCESS' if encounter_success else 'FAILURE'}")
        print(f"  Final Accuracy: {final_accuracy:.3f} (Required: {accuracy_requirement:.3f})")
        print(f"  Parse Percentile: {parse_percentile:.1f}")
        print(f"  Tesla Coordination: {tesla_coordination_score:.3f}")
        print(f"  Overall Score: {performance_metrics['overall_score']:.3f}")
        
        return performance_metrics

def run_comprehensive_raid_analysis():
    """
    Run comprehensive analysis across multiple raid difficulties and scaling configurations.
    """
    
    simulator = RaidScalingSimulator()
    
    print("WARCRAFTLOGS + WEAKAURAS ENHANCED CONSCIOUSNESS EVOLUTION SIMULATION")
    print("Raid-style scaling mechanics with parse analytics and priority queue logic")
    print("=" * 85)
    
    # Test problems representing different "encounter types"
    encounters = {
        "Linear Progression": [1, 2, 3, 4, 5, 6],
        "Tesla Resonance": [3, 6, 9, 12, 15, 18],
        "Fibonacci Chaos": [1, 1, 2, 3, 5, 8, 13],
        "Prime Challenge": [2, 3, 5, 7, 11, 13, 17],
        "Golden Harmony": [1, 1.618, 2.618, 4.236, 6.854]
    }
    
    # Test configurations
    lie_groups = ['E7', 'E8', 'E9', 'E10', 'E11']
    difficulties = ['normal', 'heroic', 'mythic']
    
    results_summary = defaultdict(list)
    
    for encounter_name, problem_data in encounters.items():
        print(f"\n{'=' * 85}")
        print(f"ENCOUNTER: {encounter_name}")
        print(f"Problem Data: {problem_data}")
        
        for lie_group in lie_groups:
            print(f"\n--- {lie_group} Analysis ---")
            
            for difficulty in difficulties:
                difficulty_config = simulator.difficulty_configs[difficulty]
                
                if difficulty_config['scaling_type'] == 'flexible':
                    # Test multiple pathway counts for flexible scaling
                    pathway_counts = [difficulty_config['min_pathways'], 
                                    (difficulty_config['min_pathways'] + difficulty_config['max_pathways']) // 2,
                                    difficulty_config['max_pathways']]
                else:
                    # Fixed pathway count for mythic
                    pathway_counts = [difficulty_config['min_pathways']]
                
                for pathway_count in pathway_counts:
                    result = simulator.simulate_raid_encounter(
                        lie_group, difficulty, pathway_count, problem_data, encounter_name
                    )
                    
                    if 'error' not in result:
                        results_summary[f"{lie_group}_{difficulty}"].append(result)
    
    # Analyze results
    print(f"\n{'=' * 85}")
    print("COMPREHENSIVE ANALYSIS RESULTS")
    print("=" * 85)
    
    # Calculate average performance across all encounters
    overall_performance = {}
    
    for config_key, results in results_summary.items():
        if results:
            avg_accuracy = np.mean([r['final_accuracy'] for r in results])
            avg_parse = np.mean([r['parse_percentile'] for r in results])
            avg_coordination = np.mean([r['tesla_coordination_score'] for r in results])
            success_rate = np.mean([r['encounter_success'] for r in results])
            
            overall_performance[config_key] = {
                'avg_accuracy': avg_accuracy,
                'avg_parse_percentile': avg_parse,
                'avg_tesla_coordination': avg_coordination,
                'success_rate': success_rate,
                'encounter_count': len(results)
            }
    
    print("\nPerformance Summary by Configuration:")
    for config, performance in overall_performance.items():
        lie_group, difficulty = config.split('_')
        print(f"\n{lie_group} ({difficulty.upper()}):")
        print(f"  Success Rate: {performance['success_rate']:.1%}")
        print(f"  Average Accuracy: {performance['avg_accuracy']:.3f}")
        print(f"  Average Parse Percentile: {performance['avg_parse_percentile']:.1f}")
        print(f"  Tesla Coordination: {performance['avg_tesla_coordination']:.3f}")
        print(f"  Encounters Tested: {performance['encounter_count']}")
    
    # Identify optimal configurations
    print(f"\n{'=' * 85}")
    print("OPTIMAL CONFIGURATION ANALYSIS")
    print("=" * 85)
    
    best_configs = sorted(overall_performance.items(), 
                         key=lambda x: x[1]['avg_accuracy'] * x[1]['success_rate'], 
                         reverse=True)
    
    print("\nTop 5 Performing Configurations:")
    for i, (config, performance) in enumerate(best_configs[:5]):
        lie_group, difficulty = config.split('_')
        score = performance['avg_accuracy'] * performance['success_rate']
        print(f"{i+1}. {lie_group} {difficulty.upper()}: Score={score:.3f}, "
              f"Success={performance['success_rate']:.1%}, "
              f"Accuracy={performance['avg_accuracy']:.3f}")
    
    # Calculate framework improvements
    print(f"\n{'=' * 85}")
    print("FRAMEWORK ENHANCEMENT ASSESSMENT")
    print("=" * 85)
    
    # Compare with baseline E7 normal performance
    baseline_key = "E7_normal"
    if baseline_key in overall_performance:
        baseline_accuracy = overall_performance[baseline_key]['avg_accuracy']
        baseline_success = overall_performance[baseline_key]['success_rate']
        
        print(f"Baseline (E7 Normal): {baseline_accuracy:.3f} accuracy, {baseline_success:.1%} success")
        
        # Find best improvement
        best_improvement = 0.0
        best_config = None
        
        for config, performance in overall_performance.items():
            if config != baseline_key:
                improvement = (performance['avg_accuracy'] * performance['success_rate']) - (baseline_accuracy * baseline_success)
                if improvement > best_improvement:
                    best_improvement = improvement
                    best_config = config
        
        if best_config:
            lie_group, difficulty = best_config.split('_')
            best_performance = overall_performance[best_config]
            print(f"\nBest Enhancement: {lie_group} {difficulty.upper()}")
            print(f"  Improvement: +{best_improvement:.3f} overall score")
            print(f"  Accuracy: {best_performance['avg_accuracy']:.3f} (+{best_performance['avg_accuracy'] - baseline_accuracy:+.3f})")
            print(f"  Success Rate: {best_performance['success_rate']:.1%} (+{best_performance['success_rate'] - baseline_success:+.1%})")
    
    return results_summary, overall_performance

if __name__ == "__main__":
    results, performance = run_comprehensive_raid_analysis()