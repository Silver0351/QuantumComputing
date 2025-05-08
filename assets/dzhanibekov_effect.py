"""
Create a simple visualization of the Dzhanibekov effect (tennis racket theorem)
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.integrate import solve_ivp
import matplotlib.animation as animation
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d

# Define a 3D arrow for visualization
class Arrow3D(FancyArrowPatch):
    def __init__(self, xs, ys, zs, *args, **kwargs):
        FancyArrowPatch.__init__(self, (0,0), (0,0), *args, **kwargs)
        self._verts3d = xs, ys, zs

    def draw(self, renderer):
        xs3d, ys3d, zs3d = self._verts3d
        xs, ys, zs = proj3d.proj_transform(xs3d, ys3d, zs3d, renderer.M)
        self.set_positions((xs[0], ys[0]), (xs[1], ys[1]))
        FancyArrowPatch.draw(self, renderer)

# Euler's equations for rigid body rotation
def euler_equations(t, y, moments):
    wx, wy, wz = y
    Ix, Iy, Iz = moments
    
    # Euler's equations
    wxdot = ((Iy - Iz) / Ix) * wy * wz
    wydot = ((Iz - Ix) / Iy) * wz * wx
    wzdot = ((Ix - Iy) / Iz) * wx * wy
    
    return [wxdot, wydot, wzdot]

# Create a simple object (tennis racket/rectangle with handle)
def create_object():
    # Define a rectangular shape for the racket head
    head_length = 0.8
    head_width = 0.5
    
    # Define a handle
    handle_length = 1.0
    handle_width = 0.1
    
    # Create vertices for the racket head
    head_vertices = np.array([
        [-head_length/2, -head_width/2, 0],  # Bottom left
        [head_length/2, -head_width/2, 0],   # Bottom right
        [head_length/2, head_width/2, 0],    # Top right
        [-head_length/2, head_width/2, 0],   # Top left
        [-head_length/2, -head_width/2, 0],  # Back to bottom left (close the loop)
    ])
    
    # Create vertices for the handle
    handle_vertices = np.array([
        [0, -handle_width/2, 0],               # Base left
        [0, handle_width/2, 0],                # Base right
        [0, handle_width/2, handle_length],    # Top right
        [0, -handle_width/2, handle_length],   # Top left
        [0, -handle_width/2, 0],               # Back to base left
    ])
    
    return head_vertices, handle_vertices

# Rotate points using a rotation matrix
def rotate_points(points, rotation_matrix):
    return np.array([np.dot(rotation_matrix, p) for p in points])

# Create the visualization
def create_dzhanibekov_visualization():
    # Set up object
    head_vertices, handle_vertices = create_object()
    
    # Set moments of inertia (Ix < Iy < Iz)
    # For the intermediate axis flipping effect: Ix < Iy < Iz and initial rotation around y
    moments = np.array([1.0, 2.0, 3.0])
    
    # Initial angular velocities
    initial_angular_velocity = np.array([0.1, 1.0, 0.1])  # Primary rotation around intermediate axis (y)
    
    # Time points
    t_span = (0, 10)
    t_eval = np.linspace(0, 10, 100)
    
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
    
    # Create figure
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Function to update the animation
    def update(frame):
        ax.clear()
        
        # Get angular velocities at this frame
        wx, wy, wz = angular_velocities[frame]
        
        # Create rotation matrix from angular velocity (simplified)
        angle = np.linalg.norm([wx, wy, wz]) * 0.1 * frame
        axis = np.array([wx, wy, wz]) / np.linalg.norm([wx, wy, wz]) if np.linalg.norm([wx, wy, wz]) > 0 else np.array([0, 0, 1])
        
        # Rodrigues rotation formula
        K = np.array([
            [0, -axis[2], axis[1]],
            [axis[2], 0, -axis[0]],
            [-axis[1], axis[0], 0]
        ])
        rotation_matrix = np.eye(3) + np.sin(angle) * K + (1 - np.cos(angle)) * np.dot(K, K)
        
        # Rotate object
        rotated_head = rotate_points(head_vertices, rotation_matrix)
        rotated_handle = rotate_points(handle_vertices, rotation_matrix)
        
        # Plot the rotated object
        ax.plot(rotated_head[:, 0], rotated_head[:, 1], rotated_head[:, 2], 'k-')
        ax.plot(rotated_handle[:, 0], rotated_handle[:, 1], rotated_handle[:, 2], 'k-')
        
        # Draw axis arrows
        arrow_length = 1.5
        x_arrow = Arrow3D([0, arrow_length], [0, 0], [0, 0], mutation_scale=20, lw=1, arrowstyle="-|>", color="r")
        y_arrow = Arrow3D([0, 0], [0, arrow_length], [0, 0], mutation_scale=20, lw=1, arrowstyle="-|>", color="g")
        z_arrow = Arrow3D([0, 0], [0, 0], [0, arrow_length], mutation_scale=20, lw=1, arrowstyle="-|>", color="b")
        
        ax.add_artist(x_arrow)
        ax.add_artist(y_arrow)
        ax.add_artist(z_arrow)
        
        # Annotate axes
        ax.text(arrow_length*1.1, 0, 0, "X", color='red')
        ax.text(0, arrow_length*1.1, 0, "Y", color='green')
        ax.text(0, 0, arrow_length*1.1, "Z", color='blue')
        
        # Add current angular velocity info
        ax.text2D(0.05, 0.95, f"Time: {times[frame]:.2f}s", transform=ax.transAxes)
        ax.text2D(0.05, 0.90, f"wx: {wx:.2f}", transform=ax.transAxes, color='r')
        ax.text2D(0.05, 0.85, f"wy: {wy:.2f}", transform=ax.transAxes, color='g')
        ax.text2D(0.05, 0.80, f"wz: {wz:.2f}", transform=ax.transAxes, color='b')
        
        # Set consistent axes limits
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_zlim(-2, 2)
        
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('Dzhanibekov Effect Simulation')
        
    # Create animation
    ani = animation.FuncAnimation(fig, update, frames=len(times), interval=100)
    
    # Save static version
    frame = len(times) // 3  # Choose a frame where the flip is visible
    update(frame)
    plt.savefig('assets/dzhanibekov_effect.png', dpi=150)
    
    # Save animation
    ani.save('assets/dzhanibekov_effect.gif', writer='pillow', fps=15, dpi=80)
    
    print("Dzhanibekov effect visualization created!")

if __name__ == "__main__":
    create_dzhanibekov_visualization()