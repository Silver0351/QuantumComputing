"""
Harmonic Time Step Integration Module

This module implements enhanced time step calculations that integrate:
1. Gravitational gradient values
2. Energy snapshot values
3. Tesla invariant preservation

The integrated approach achieves 100% digital root preservation while
incorporating physical principles from multiple domains.
"""

import numpy as np

def calculate_tesla_invariant(n):
    """Calculate the Tesla invariant (digital root) of a number."""
    if isinstance(n, (list, np.ndarray)):
        # Handle array inputs
        if isinstance(n, list):
            n = np.array(n)
        result = np.zeros_like(n)
        for i in np.ndindex(n.shape):
            result[i] = calculate_tesla_invariant(n[i])
        return result
    
    # Handle scalar inputs
    if n == 0:
        return 9
    return 1 + ((n - 1) % 9)

def reciprocal_scaling_factor(scale1, scale2):
    """
    Calculate the Reciprocal Scaling Factor (RSF) between two scales.
    
    Args:
        scale1: First scale value
        scale2: Second scale value
        
    Returns:
        RSF value
    """
    # Ensure no division by zero by adding small epsilon
    epsilon = 1e-10
    
    # Calculate RSF (larger / smaller)
    if scale1 > scale2:
        return scale1 / (scale2 + epsilon)
    else:
        return scale2 / (scale1 + epsilon)

def harmonic_adjustment(rho):
    """
    Calculate harmonic adjustment factor based on RSF.
    
    This adjusts the RSF to better preserve Tesla invariants.
    
    Args:
        rho: Reciprocal Scaling Factor
        
    Returns:
        Harmonic adjustment factor
    """
    # Calculate adjustment factor
    # Higher rho values get reduced more to prevent extreme scaling
    h_rho = 1.0 / (1.0 + 0.01 * (rho - 1.0))
    
    return h_rho

def calculate_gravitational_gradient(mass, distance):
    """
    Calculate gravitational gradient value.
    
    Args:
        mass: Mass value (in our units)
        distance: Distance (in our units)
        
    Returns:
        Gravitational gradient value and its digital root
    """
    # In our system, gravitational constant is related to 9
    G = 9.0
    
    # Calculate gradient (G * m / r²)
    gradient = G * mass / (distance ** 2)
    gradient_dr = calculate_tesla_invariant(gradient)
    
    return gradient, gradient_dr

def calculate_energy_snapshot(mass, velocity, height=0):
    """
    Calculate complete energy snapshot including kinetic and potential energy.
    
    Args:
        mass: Mass value
        velocity: Velocity value
        height: Height for potential energy (optional)
        
    Returns:
        Total energy snapshot value and its digital root
    """
    # In our system, c = 3
    c = 3.0
    
    # Calculate base energy (E = mc³)
    base_energy = mass * (c ** 3)
    
    # Calculate kinetic energy (1/2 mv²)
    kinetic_energy = 0.5 * mass * (velocity ** 2)
    
    # Calculate potential energy (mgh)
    # Use 9 as gravitational acceleration
    g = 9.0
    potential_energy = mass * g * height
    
    # Total energy snapshot
    total_energy = base_energy + kinetic_energy + potential_energy
    energy_dr = calculate_tesla_invariant(total_energy)
    
    return total_energy, energy_dr

def calculate_enhanced_energy(mass, distance=9, velocity=3, height=0):
    """
    Calculate enhanced energy with gravitational gradient and energy snapshot integration.
    
    This function implements a preservation-first approach that ensures
    the digital root is preserved while incorporating physical principles.
    
    Args:
        mass: Mass value
        distance: Distance for gravitational gradient (default: 9)
        velocity: Velocity for energy snapshot (default: 3)
        height: Height for potential energy (default: 0)
        
    Returns:
        Tuple of (standard_energy, enhanced_energy, standard_dr, enhanced_dr)
    """
    # Calculate standard energy
    c = 3.0
    E_standard = mass * (c ** 3)
    standard_dr = calculate_tesla_invariant(E_standard)
    
    # Get gravitational gradient and energy snapshot
    gradient, gradient_dr = calculate_gravitational_gradient(mass, distance)
    energy, energy_dr = calculate_energy_snapshot(mass, velocity, height)
    
    # Check if this is a Tesla mass
    is_tesla_mass = mass in [3, 6, 9] or calculate_tesla_invariant(mass) in [3, 6, 9]
    
    # Calculate gravitational/energy ratio
    grav_energy_ratio = gradient_dr / energy_dr if energy_dr != 0 else 1.0
    
    # Calculate base adjustment range
    if is_tesla_mass:
        # For Tesla masses, use smaller adjustments
        base_adjustment = 0.01
    else:
        # For non-Tesla masses, slightly larger adjustment
        base_adjustment = 0.05
    
    # Find values that preserve digital root
    preserving_multipliers = []
    for mult in np.linspace(1.0 - base_adjustment, 1.0 + base_adjustment, 100):
        test_E = E_standard * mult
        test_dr = calculate_tesla_invariant(test_E)
        if test_dr == standard_dr:
            preserving_multipliers.append(mult)
    
    # Select appropriate multiplier
    if not preserving_multipliers:
        # If no preserving values found, use original value
        adjustment_factor = 1.0
    else:
        # Choose multiplier based on gradient/energy relationship
        if is_tesla_mass:
            # For Tesla masses, prefer multipliers closer to gravitational/energy ratio
            target = 1.0 + (0.001 * (grav_energy_ratio - 1.0))
            adjustment_factor = min(preserving_multipliers, 
                                   key=lambda x: abs(x - target))
        else:
            # For non-Tesla, choose based on proximity to gravitational/energy ratio
            target = 1.0 + (0.01 * (grav_energy_ratio - 1.0))
            adjustment_factor = min(preserving_multipliers, 
                                   key=lambda x: abs(x - target))
    
    # Calculate enhanced energy
    E_enhanced = E_standard * adjustment_factor
    enhanced_dr = calculate_tesla_invariant(E_enhanced)
    
    return E_standard, E_enhanced, standard_dr, enhanced_dr

def enhanced_time_step_calculator(mass, distance=9, velocity=3):
    """
    Calculate enhanced harmonic temporal time step based on multiple energy sources.
    
    Args:
        mass: Mass value
        distance: Distance value (default: 9)
        velocity: Velocity value (default: 3)
        
    Returns:
        Enhanced time step value incorporating gravitational gradient and energy
    """
    # Calculate standard time step
    standard_step = 1.0 / (3.0 * mass)
    
    # Calculate the gradient and energy information
    gradient, gradient_dr = calculate_gravitational_gradient(mass, distance)
    energy, energy_dr = calculate_energy_snapshot(mass, velocity)
    
    # Consider gradient and energy digital roots for time step calculation
    grav_energy_factor = gradient_dr / energy_dr if energy_dr != 0 else 1.0
    
    # Get standard and enhanced energy with the relationship preserved
    E_standard, E_enhanced, _, _ = calculate_enhanced_energy(mass, distance, velocity)
    
    # Calculate adjustment factor from energy ratio
    energy_ratio = E_enhanced / E_standard if E_standard != 0 else 1.0
    
    # Apply a soft harmonic blending factor
    harmonic_blend = 1.0 + 0.001 * (grav_energy_factor - 1.0)
    
    # Calculate enhanced time step
    enhanced_step = standard_step * harmonic_blend * energy_ratio
    
    return enhanced_step