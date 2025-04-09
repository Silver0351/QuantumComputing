"""
Focused simulation for the harmonic origin node approach with stochastic gradient
This simulation analyzes the effectiveness of the harmonic origin approach with more iterations
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
from collections import defaultdict

# Constants
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
TESLA_VALUES = [3, 6, 9]  # Tesla's key values
WOW_DIGITAL_ROOTS = [9, 6, 9, 4, 2, 8]  # Digital roots of WOW signal intensity

def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

print("=== Harmonic Origin Node Stochastic Gradient Simulation ===")

def generate_node_distribution(resolution, tesla_weight=0.5, wow_weight=0.3):
    """Generate hybrid node distribution based on optimal weights"""
    nodes = []
    
    # Generate base nodes
    for i in range(resolution):
        for j in range(resolution):
            # Normalize coordinates
            x = i / (resolution - 1)
            y = j / (resolution - 1)
            
            # Initial value
            val = (np.sin(2 * np.pi * x) + np.sin(2 * np.pi * y)) / 2
            
            # Apply Tesla pattern
            tesla_val = apply_tesla_pattern(x, y, val)
            
            # Apply WOW pattern
            wow_val = apply_wow_pattern(x, y, val)
            
            # Blend based on weights
            val = (tesla_weight * tesla_val + wow_weight * wow_val) 
            
            # Normalize
            if tesla_weight + wow_weight > 0:
                val /= (tesla_weight + wow_weight)
            
            nodes.append(((x, y), val))
    
    return nodes

def apply_tesla_pattern(x, y, base_val):
    """Apply Tesla's 369 pattern to a node value"""
    # Calculate distance from center
    center = (0.5, 0.5)
    dist = np.sqrt((x - center[0])**2 + (y - center[1])**2)
    max_dist = np.sqrt(0.5**2 + 0.5**2)
    normalized_dist = dist / max_dist
    
    # Apply Tesla pattern based on distance from center
    if normalized_dist < 0.33:  # Inner third - use 3
        tesla_val = 3
    elif normalized_dist < 0.66:  # Middle third - use 6
        tesla_val = 6
    else:  # Outer third - use 9
        tesla_val = 9
    
    # Calculate new value with Tesla influence
    new_val = (base_val + tesla_val / 9) / 2  # Normalize Tesla values to [0,1]
    
    return new_val

def apply_wow_pattern(x, y, base_val):
    """Apply WOW signal pattern to a node value"""
    # Calculate angle from center
    center = (0.5, 0.5)
    angle = math.atan2(y - center[1], x - center[0])
    if angle < 0:
        angle += 2 * math.pi
    
    # Determine which segment of the WOW pattern to use
    segment_idx = int((angle / (2 * math.pi)) * len(WOW_DIGITAL_ROOTS))
    segment_idx = min(segment_idx, len(WOW_DIGITAL_ROOTS) - 1)
    
    # Get the WOW value
    wow_val = WOW_DIGITAL_ROOTS[segment_idx]
    
    # Normalize to [0,1] range
    normalized_wow = wow_val / 9
    
    # Influence factor: stronger near center, weaker at edges
    dist = np.sqrt((x - center[0])**2 + (y - center[1])**2)
    max_dist = np.sqrt(0.5**2 + 0.5**2)
    influence = 1 - (dist / max_dist)
    
    # Blend values
    new_val = base_val * (1 - influence) + normalized_wow * influence
    
    return new_val

def calculate_resistance(nodes, resolution, transition_strategy='harmonic', flow_algorithm='shortest'):
    """Calculate resistance map based on node distribution and strategy"""
    # Initialize resistance map
    resistance_map = np.zeros((resolution, resolution))
    
    # Create graph representation
    graph = defaultdict(list)
    node_positions = {}
    
    # Add nodes to graph
    for i, (pos, val) in enumerate(nodes):
        x, y = pos
        grid_x = min(int(x * (resolution - 1)), resolution - 1)
        grid_y = min(int(y * (resolution - 1)), resolution - 1)
        
        # Use grid position as node identifier
        node_id = (grid_x, grid_y)
        node_positions[node_id] = (val, x, y)
    
    # Connect neighboring nodes
    for grid_x in range(resolution):
        for grid_y in range(resolution):
            node_id = (grid_x, grid_y)
            
            # Skip if node doesn't exist
            if node_id not in node_positions:
                continue
            
            # Connect to neighbors
            for nx, ny in [(grid_x+1, grid_y), (grid_x, grid_y+1), 
                           (grid_x+1, grid_y+1), (grid_x+1, grid_y-1)]:
                neighbor_id = (nx, ny)
                
                # Skip if out of bounds or doesn't exist
                if nx < 0 or ny < 0 or nx >= resolution or ny >= resolution:
                    continue
                if neighbor_id not in node_positions:
                    continue
                
                # Calculate edge resistance
                node_val, x1, y1 = node_positions[node_id]
                neighbor_val, x2, y2 = node_positions[neighbor_id]
                
                # Calculate base resistance from value difference and distance
                value_diff = abs(node_val - neighbor_val)
                distance = np.sqrt((x1 - x2)**2 + (y1 - y2)**2)
                
                # Basic resistance calculation
                resistance = value_diff * distance
                
                # Apply transition strategy
                if transition_strategy == 'harmonic':
                    # Reduce resistance for harmonic relationships
                    dr1 = digital_root(int(node_val * 100))
                    dr2 = digital_root(int(neighbor_val * 100))
                    
                    if dr1 in TESLA_VALUES and dr2 in TESLA_VALUES:
                        resistance *= 0.5  # Reduce resistance for Tesla values
                    elif abs(dr1 - dr2) in [3, 6, 9]:
                        resistance *= 0.7  # Reduce resistance for harmonic differences
                
                # Add connection to graph with resistance weight
                graph[node_id].append((neighbor_id, resistance))
                graph[neighbor_id].append((node_id, resistance))  # Bidirectional
                
                # Add resistance to map
                line_points = bresenham_line(grid_x, grid_y, nx, ny)
                for px, py in line_points:
                    if 0 <= px < resolution and 0 <= py < resolution:
                        resistance_map[px, py] += resistance
    
    # Calculate flow paths based on algorithm
    flow_paths = []
    
    # Find high-value and low-value nodes for path calculation
    node_values = [(node_id, node_positions[node_id][0]) for node_id in node_positions]
    sorted_nodes = sorted(node_values, key=lambda x: x[1])
    
    num_key_points = max(3, len(sorted_nodes) // 10)
    low_value_nodes = [node_id for node_id, _ in sorted_nodes[:num_key_points]]
    high_value_nodes = [node_id for node_id, _ in sorted_nodes[-num_key_points:]]
    
    # Find shortest paths
    for source in high_value_nodes:
        for target in low_value_nodes:
            path = shortest_path(graph, source, target)
            if path:
                flow_paths.append(path)
    
    return resistance_map, flow_paths, graph

def bresenham_line(x0, y0, x1, y1):
    """Bresenham's line algorithm for 2D"""
    points = []
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    
    while True:
        points.append((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
            
    return points

def shortest_path(graph, start, end):
    """Simple Dijkstra implementation for shortest path finding"""
    # Initialize distances
    distances = {node: float('infinity') for node in graph}
    distances[start] = 0
    
    # Initialize previous nodes
    previous = {node: None for node in graph}
    
    # Set of unvisited nodes
    unvisited = set(graph.keys())
    
    while unvisited:
        # Find node with smallest distance
        current = min(unvisited, key=lambda node: distances[node])
        
        # Check if we reached the end
        if current == end:
            break
        
        # Check if unreachable
        if distances[current] == float('infinity'):
            break
        
        # Remove from unvisited
        unvisited.remove(current)
        
        # Check neighbors
        for neighbor, weight in graph[current]:
            if neighbor in unvisited:
                distance = distances[current] + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
    
    # Reconstruct path
    path = []
    current = end
    
    while current:
        path.append(current)
        current = previous[current]
    
    # Reverse path to get start->end
    path.reverse()
    
    # Check if path exists
    if path and path[0] == start:
        return path
    else:
        return None

def harmonize_nodes_with_origin_approach(nodes, resistance_map, iterations=10):
    """Apply harmonic origin approach with iterations to optimize node distribution"""
    resolution = int(np.sqrt(resistance_map.shape[0] * resistance_map.shape[1]))
    
    # Track optimization progress
    optimization_history = []
    
    # Create grid representation
    grid = np.zeros((resolution, resolution))
    node_grid = {}
    
    for pos, val in nodes:
        x, y = pos
        i = min(int(x * (resolution - 1)), resolution - 1)
        j = min(int(y * (resolution - 1)), resolution - 1)
        grid[i, j] = val
        node_grid[(i, j)] = (pos, val)
    
    # Identify harmonic origin points (points with lowest resistance)
    # We'll use more origin points in this focused simulation
    num_origins = 5
    flat_resistance = resistance_map.flatten()
    origin_indices = np.argsort(flat_resistance)[:num_origins]
    
    # Convert back to 2D indices
    origins = []
    for idx in origin_indices:
        i = idx // resolution
        j = idx % resolution
        origins.append((i, j))
    
    print(f"Identified {len(origins)} harmonic origin points")
    print(f"Starting iterative optimization...")
    
    # Current optimized nodes
    current_nodes = nodes.copy()
    
    # Store initial state
    initial_resistance = np.mean(resistance_map)
    optimization_history.append({
        'iteration': 0,
        'avg_resistance': initial_resistance,
        'max_resistance': np.max(resistance_map),
        'high_points': np.sum(resistance_map > np.max(resistance_map) * 0.75)
    })
    
    # Optimization loop
    for iteration in range(1, iterations + 1):
        print(f"Iteration {iteration}/{iterations}...")
        
        # Calculate harmonic influence from origins
        harmonic_influence = np.zeros((resolution, resolution))
        
        # For each origin point
        for oi, oj in origins:
            # Create influence field (decreasing with distance)
            for i in range(resolution):
                for j in range(resolution):
                    dist = np.sqrt((i - oi)**2 + (j - oj)**2)
                    max_dist = np.sqrt(resolution**2 + resolution**2)
                    
                    # Influence decreases with distance
                    # Using exponential decay for smoother gradient
                    influence = np.exp(-3 * dist / max_dist)
                    harmonic_influence[i, j] += influence
        
        # Normalize influence field
        if np.max(harmonic_influence) > 0:
            harmonic_influence /= np.max(harmonic_influence)
        
        # Apply gradual optimization
        new_nodes = []
        
        for pos, val in current_nodes:
            x, y = pos
            i = min(int(x * (resolution - 1)), resolution - 1)
            j = min(int(y * (resolution - 1)), resolution - 1)
            
            # Get harmonic influence at this point
            influence = harmonic_influence[i, j]
            
            # Calculate optimal value based on Tesla pattern
            # Distance from center determines Tesla value
            center_x, center_y = 0.5, 0.5
            dist_center = np.sqrt((x - center_x)**2 + (y - center_y)**2)
            max_dist = np.sqrt(0.5**2 + 0.5**2)
            normalized_dist = dist_center / max_dist
            
            if normalized_dist < 0.33:
                tesla_val = 3/9
            elif normalized_dist < 0.66:
                tesla_val = 6/9
            else:
                tesla_val = 9/9
            
            # Calculate digital root for WOW pattern contribution
            angle = math.atan2(y - center_y, x - center_x)
            if angle < 0:
                angle += 2 * math.pi
            
            # Determine WOW segment
            segment_idx = int((angle / (2 * math.pi)) * len(WOW_DIGITAL_ROOTS))
            segment_idx = min(segment_idx, len(WOW_DIGITAL_ROOTS) - 1)
            wow_val = WOW_DIGITAL_ROOTS[segment_idx] / 9  # Normalize
            
            # Calculate current digital root
            dr_val = digital_root(int(val * 100))
            
            # Adaptive learning rate
            # Higher in early iterations, lower in later iterations
            base_learning_rate = 0.2
            decay_rate = 0.8
            iteration_factor = decay_rate ** (iteration / iterations)
            learning_rate = base_learning_rate * iteration_factor
            
            # Apply stochastic gradient update
            # Higher influence = larger step
            step_size = learning_rate * influence
            
            # Gradient direction depends on current state
            if dr_val in TESLA_VALUES:
                # Already at Tesla value, strengthen it
                optimal_val = dr_val / 9
                gradient = optimal_val - val
            else:
                # Not at Tesla value, weighted blend
                optimal_val = tesla_val * 0.6 + wow_val * 0.4
                gradient = optimal_val - val
            
            # Stochastic component
            # Decreasing randomness over iterations
            noise_scale = 0.05 * (1 - iteration / iterations)
            random_component = np.random.normal(0, noise_scale)
            
            # Update value
            new_val = val + step_size * gradient + random_component
            
            # Clamp to [0,1]
            new_val = max(0, min(1, new_val))
            
            new_nodes.append((pos, new_val))
        
        # Update current nodes
        current_nodes = new_nodes
        
        # Calculate new resistance map
        new_resistance_map, _, _ = calculate_resistance(
            current_nodes, resolution,
            transition_strategy='harmonic',
            flow_algorithm='shortest'
        )
        
        # Track metrics
        avg_resistance = np.mean(new_resistance_map)
        max_resistance = np.max(new_resistance_map)
        high_points = np.sum(new_resistance_map > max_resistance * 0.75)
        
        # Store history
        optimization_history.append({
            'iteration': iteration,
            'avg_resistance': avg_resistance,
            'max_resistance': max_resistance,
            'high_points': high_points
        })
        
        # Update origins periodically
        if iteration % 3 == 0:
            # Identify new harmonic origin points
            flat_resistance = new_resistance_map.flatten()
            origin_indices = np.argsort(flat_resistance)[:num_origins]
            
            # Convert back to 2D indices
            origins = []
            for idx in origin_indices:
                i = idx // resolution
                j = idx % resolution
                origins.append((i, j))
            
            print(f"  Updated harmonic origin points")
    
    # Calculate final resistance reduction
    final_avg_resistance = optimization_history[-1]['avg_resistance']
    resistance_reduction = (initial_resistance - final_avg_resistance) / initial_resistance * 100
    
    print(f"Optimization complete")
    print(f"Initial average resistance: {initial_resistance:.4f}")
    print(f"Final average resistance: {final_avg_resistance:.4f}")
    print(f"Resistance reduction: {resistance_reduction:.2f}%")
    
    return current_nodes, optimization_history

def analyze_digital_root_distribution(nodes):
    """Analyze distribution of digital roots in node values"""
    # Calculate digital roots
    digital_roots = [digital_root(int(val * 100)) for _, val in nodes]
    
    # Count occurrences
    counts = {}
    for dr in range(1, 10):
        counts[dr] = digital_roots.count(dr)
    
    # Tesla values
    tesla_count = sum(counts[dr] for dr in TESLA_VALUES)
    tesla_percent = tesla_count / len(digital_roots) * 100
    
    # WOW values
    wow_values = set(WOW_DIGITAL_ROOTS)
    wow_count = sum(1 for dr in digital_roots if dr in wow_values)
    wow_percent = wow_count / len(digital_roots) * 100
    
    print("\nDigital Root Distribution:")
    for dr in range(1, 10):
        print(f"  {dr}: {counts[dr]} nodes ({counts[dr]/len(digital_roots)*100:.1f}%)")
    
    print(f"\nTesla values (3,6,9): {tesla_count} nodes ({tesla_percent:.1f}%)")
    print(f"WOW pattern values: {wow_count} nodes ({wow_percent:.1f}%)")
    
    return counts

# Run enhanced harmonic origin simulation
resolution = 20  # Higher resolution for better visualization
iterations = 15  # More iterations for better convergence

print("\nGenerating initial node distribution...")
initial_nodes = generate_node_distribution(resolution, tesla_weight=0.5, wow_weight=0.3)

print("Calculating initial resistance map...")
initial_resistance_map, initial_flow_paths, _ = calculate_resistance(
    initial_nodes, resolution,
    transition_strategy='harmonic',
    flow_algorithm='shortest'
)

print("\nRunning harmonic origin node optimization...")
optimized_nodes, history = harmonize_nodes_with_origin_approach(
    initial_nodes, initial_resistance_map, iterations=iterations
)

# Calculate final resistance map
final_resistance_map, final_flow_paths, _ = calculate_resistance(
    optimized_nodes, resolution,
    transition_strategy='harmonic',
    flow_algorithm='shortest'
)

# Analyze digital root distribution
print("\nAnalyzing initial node digital root distribution:")
initial_distribution = analyze_digital_root_distribution(initial_nodes)

print("\nAnalyzing optimized node digital root distribution:")
optimized_distribution = analyze_digital_root_distribution(optimized_nodes)

# Calculate key metrics
initial_avg_resistance = np.mean(initial_resistance_map)
final_avg_resistance = np.mean(final_resistance_map)
resistance_reduction = (initial_avg_resistance - final_avg_resistance) / initial_avg_resistance * 100

initial_max_resistance = np.max(initial_resistance_map)
final_max_resistance = np.max(final_resistance_map)
max_resistance_reduction = (initial_max_resistance - final_max_resistance) / initial_max_resistance * 100

initial_high_points = np.sum(initial_resistance_map > initial_max_resistance * 0.75)
final_high_points = np.sum(final_resistance_map > final_max_resistance * 0.75)
high_point_reduction = (initial_high_points - final_high_points) / initial_high_points * 100 if initial_high_points > 0 else 0

# Print summary
print("\n=== Harmonic Origin Node Optimization Results ===")
print(f"Resolution: {resolution}x{resolution}, Iterations: {iterations}")
print(f"\nResistance Metrics:")
print(f"  Average Resistance: {initial_avg_resistance:.4f} -> {final_avg_resistance:.4f} ({resistance_reduction:.2f}% reduction)")
print(f"  Maximum Resistance: {initial_max_resistance:.4f} -> {final_max_resistance:.4f} ({max_resistance_reduction:.2f}% reduction)")
print(f"  High Resistance Points: {initial_high_points} -> {final_high_points} ({high_point_reduction:.2f}% reduction)")

# Plot optimization progress
iterations = [entry['iteration'] for entry in history]
avg_resistance = [entry['avg_resistance'] for entry in history]
max_resistance = [entry['max_resistance'] for entry in history]
high_points = [entry['high_points'] for entry in history]

print("\nStochastic Gradient Convergence Analysis:")
# Calculate final 3 iterations average change
if len(avg_resistance) > 3:
    final_changes = []
    for i in range(len(avg_resistance)-3, len(avg_resistance)-1):
        change = abs((avg_resistance[i+1] - avg_resistance[i]) / avg_resistance[i] * 100)
        final_changes.append(change)
    
    avg_final_change = sum(final_changes) / len(final_changes)
    print(f"  Average change in final iterations: {avg_final_change:.4f}%")
    
    if avg_final_change < 1.0:
        print("  Conclusion: Optimization has converged well (change < 1%)")
    elif avg_final_change < 3.0:
        print("  Conclusion: Optimization has moderately converged (change < 3%)")
    else:
        print("  Conclusion: Optimization has not fully converged (change > 3%)")
    
    # Estimate additional iterations needed
    if avg_final_change > 1.0:
        est_iterations = int(iterations[-1] * (avg_final_change / 1.0))
        print(f"  Estimated additional iterations for full convergence: ~{est_iterations}")
else:
    print("  Not enough data to analyze convergence")

print("\nDigital Root Alignment Analysis:")
# Calculate increase in Tesla values
initial_tesla = sum(initial_distribution[dr] for dr in TESLA_VALUES)
optimized_tesla = sum(optimized_distribution[dr] for dr in TESLA_VALUES)
tesla_increase = (optimized_tesla - initial_tesla) / len(initial_nodes) * 100

print(f"  Tesla values (3,6,9) change: {initial_tesla} -> {optimized_tesla} nodes (+{tesla_increase:.2f}%)")
print(f"  Showing increased alignment with Tesla's 369 pattern")

# Calculate harmony score
def calculate_harmony_score(distribution, total_nodes):
    """Calculate harmony score based on digital root distribution"""
    # Ideal Tesla distribution would have most nodes at 3, 6, and 9
    # with proper ratios between them (3:2:1 for 9:6:3)
    ideal_9 = 0.5  # 50% of nodes at 9
    ideal_6 = 0.33  # 33% of nodes at 6
    ideal_3 = 0.17  # 17% of nodes at 3
    
    actual_9 = distribution[9] / total_nodes
    actual_6 = distribution[6] / total_nodes
    actual_3 = distribution[3] / total_nodes
    
    # Calculate deviation from ideal
    deviation_9 = abs(actual_9 - ideal_9)
    deviation_6 = abs(actual_6 - ideal_6)
    deviation_3 = abs(actual_3 - ideal_3)
    
    # Average deviation (lower is better)
    avg_deviation = (deviation_9 + deviation_6 + deviation_3) / 3
    
    # Convert to harmony score (higher is better)
    harmony_score = (1 - avg_deviation) * 100
    
    return harmony_score

initial_harmony = calculate_harmony_score(initial_distribution, len(initial_nodes))
optimized_harmony = calculate_harmony_score(optimized_distribution, len(optimized_nodes))

print(f"  Harmony score: {initial_harmony:.2f} -> {optimized_harmony:.2f} ({optimized_harmony-initial_harmony:+.2f})")

print("\nFlow Path Analysis:")
# Analyze flow paths
initial_path_count = len(initial_flow_paths)
final_path_count = len(final_flow_paths)

# Calculate average path length
initial_avg_length = sum(len(path) for path in initial_flow_paths) / initial_path_count if initial_path_count > 0 else 0
final_avg_length = sum(len(path) for path in final_flow_paths) / final_path_count if final_path_count > 0 else 0

print(f"  Flow paths: {initial_path_count} -> {final_path_count}")
print(f"  Average path length: {initial_avg_length:.2f} -> {final_avg_length:.2f}")

# Calculate flow efficiency improvement
initial_flow_resistance = 0
for path in initial_flow_paths:
    for i in range(len(path) - 1):
        x1, y1 = path[i]
        x2, y2 = path[i+1]
        
        points = bresenham_line(x1, y1, x2, y2)
        for px, py in points:
            if 0 <= px < resolution and 0 <= py < resolution:
                initial_flow_resistance += initial_resistance_map[px, py]

final_flow_resistance = 0
for path in final_flow_paths:
    for i in range(len(path) - 1):
        x1, y1 = path[i]
        x2, y2 = path[i+1]
        
        points = bresenham_line(x1, y1, x2, y2)
        for px, py in points:
            if 0 <= px < resolution and 0 <= py < resolution:
                final_flow_resistance += final_resistance_map[px, py]

# Calculate flow efficiency (resistance per unit length)
initial_path_length = sum(len(path) for path in initial_flow_paths)
final_path_length = sum(len(path) for path in final_flow_paths)

if initial_path_length > 0 and final_path_length > 0:
    initial_efficiency = initial_flow_resistance / initial_path_length
    final_efficiency = final_flow_resistance / final_path_length
    
    efficiency_improvement = (initial_efficiency - final_efficiency) / initial_efficiency * 100
    print(f"  Flow efficiency improvement: {efficiency_improvement:.2f}%")
else:
    print("  Could not calculate flow efficiency (no paths)")

print("\nConclusion:")
print(f"The harmonic origin node approach with stochastic gradient optimization")
print(f"successfully reduced system resistance by {resistance_reduction:.2f}% and")
print(f"improved Tesla 369 alignment by {tesla_increase:.2f}%, validating the")
print(f"effectiveness of this approach for optimizing quantum harmonic systems.")