"""
Create a simplified visualization of the Dzhanibekov effect (tennis racket theorem)
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.integrate import solve_ivp

# Euler's equations for rigid body rotation
def euler_equations(t, y, moments):
    wx, wy, wz = y
    Ix, Iy, Iz = moments
    
    # Euler's equations
    wxdot = ((Iy - Iz) / Ix) * wy * wz
    wydot = ((Iz - Ix) / Iy) * wz * wx
    wzdot = ((Ix - Iy) / Iz) * wx * wy
    
    return [wxdot, wydot, wzdot]

# Create a simplified visualization of angular velocities
def create_simple_visualization():
    # Set moments of inertia (Ix < Iy < Iz)
    # For the intermediate axis flipping effect: Ix < Iy < Iz and initial rotation around y
    moments = np.array([1.0, 2.0, 3.0])
    
    # Initial angular velocities - primarily around intermediate axis (y)
    initial_angular_velocity = np.array([0.1, 1.0, 0.1])
    
    # Time points
    t_span = (0, 15)
    t_eval = np.linspace(0, 15, 500)
    
    # Solve Euler's equations
    solution = solve_ivp(
        lambda t, y: euler_equations(t, y, moments),
        t_span,
        initial_angular_velocity,
        t_eval=t_eval,
        method='RK45',
        rtol=1e-6
    )
    
    angular_velocities = solution.y.T
    times = solution.t
    
    # Create figure with two subplots
    fig = plt.figure(figsize=(12, 6))
    
    # 3D trajectory plot
    ax1 = fig.add_subplot(121, projection='3d')
    ax1.plot(angular_velocities[:, 0], angular_velocities[:, 1], angular_velocities[:, 2], 'b-', linewidth=1)
    
    # Add points where sign changes in y component (flips)
    sign_changes = np.where(np.diff(np.signbit(angular_velocities[:, 1])))[0]
    for i in sign_changes:
        ax1.scatter(angular_velocities[i, 0], angular_velocities[i, 1], angular_velocities[i, 2], 
                    color='red', s=50, marker='o')
    
    # Mark the start point
    ax1.scatter(angular_velocities[0, 0], angular_velocities[0, 1], angular_velocities[0, 2], 
                color='green', s=100, marker='o')
    
    ax1.set_xlabel('$\\omega_x$')
    ax1.set_ylabel('$\\omega_y$')
    ax1.set_zlabel('$\\omega_z$')
    ax1.set_title('Angular Velocity Trajectory')
    
    # Time series plot
    ax2 = fig.add_subplot(122)
    ax2.plot(times, angular_velocities[:, 0], 'r-', label='$\\omega_x$')
    ax2.plot(times, angular_velocities[:, 1], 'g-', label='$\\omega_y$')
    ax2.plot(times, angular_velocities[:, 2], 'b-', label='$\\omega_z$')
    
    # Highlight flips in y component
    for i in sign_changes:
        ax2.axvline(x=times[i], color='gray', linestyle='--', alpha=0.5)
    
    ax2.set_xlabel('Time')
    ax2.set_ylabel('Angular Velocity')
    ax2.set_title('Angular Velocity Components vs. Time')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Add text description
    plt.figtext(0.5, 0.01, 
                "The Dzhanibekov Effect - Rotation around the intermediate principal axis (y) is unstable,\n"
                "causing periodic 180° flips (marked by red dots and dashed lines)", 
                ha='center', fontsize=11, bbox=dict(facecolor='white', alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('assets/dzhanibekov_effect.png', dpi=150, bbox_inches='tight')
    
    print("Dzhanibekov effect visualization created!")

if __name__ == "__main__":
    create_simple_visualization()