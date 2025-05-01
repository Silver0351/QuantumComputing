"""
Simple visualization of energy velocity threshold concept
"""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Create output directory
output_dir = Path("velocity_threshold_results")
output_dir.mkdir(exist_ok=True)

# Define constants
PI = np.pi
max_energy = 5.0
velocity_threshold = max_energy * 0.7
acceleration_factor = 5.0

# Time parameters
time_points = 50
duration = 10.0
t = np.linspace(0, duration, time_points)

# Generate synthetic data to illustrate the concept
max_energy_over_time = np.zeros(time_points)
for i in range(time_points):
    if i < time_points // 3:
        # Energy slowly increasing
        max_energy_over_time[i] = max_energy * (0.5 + 0.5 * i / (time_points // 3))
    elif i < 2 * (time_points // 3):
        # Energy exceeds threshold, starts accelerating
        threshold_point = time_points // 3
        max_energy_over_time[i] = max_energy * (1.0 + 0.5 * (i - threshold_point) / (time_points // 3))
    else:
        # Energy concentrates further due to high velocity
        max_energy_over_time[i] = max_energy * 1.5 + 0.5 * np.sin(3 * PI * i / time_points)

# Generate trajectory data
center_x, center_y = 0, 0  # Es position
ge_x, ge_y = 5, 5  # Ge position

center_of_mass_x = np.zeros(time_points)
center_of_mass_y = np.zeros(time_points)

for i in range(time_points):
    if i < time_points // 3:
        # Center of mass slowly moves toward Ge
        center_of_mass_x[i] = center_x + (ge_x - center_x) * (i / (time_points // 3)) * 0.2
        center_of_mass_y[i] = center_y + (ge_y - center_y) * (i / (time_points // 3)) * 0.2
    elif i < 2 * (time_points // 3):
        # Movement accelerates after threshold
        threshold_point = time_points // 3
        progress = (i - threshold_point) / (time_points // 3)
        center_of_mass_x[i] = center_x + (ge_x - center_x) * (0.2 + progress * 0.6)
        center_of_mass_y[i] = center_y + (ge_y - center_y) * (0.2 + progress * 0.6)
    else:
        # Moves beyond Ge position after acceleration
        late_point = 2 * (time_points // 3)
        progress = (i - late_point) / (time_points // 3)
        
        # Movement becomes more complex/orbital after acceleration
        center_of_mass_x[i] = ge_x + 3 * np.cos(progress * 2 * np.pi + np.pi/4)
        center_of_mass_y[i] = ge_y + 3 * np.sin(progress * 2 * np.pi + np.pi/4)

# Calculate velocity
com_velocity = np.zeros(time_points)
for i in range(1, time_points):
    dx = center_of_mass_x[i] - center_of_mass_x[i-1]
    dy = center_of_mass_y[i] - center_of_mass_y[i-1]
    dt = duration / time_points
    com_velocity[i] = np.sqrt(dx**2 + dy**2) / dt

# Plot 1: Energy vs Time with Threshold
plt.figure(figsize=(10, 6))
plt.plot(t, max_energy_over_time, 'b-', linewidth=2)
plt.axhline(y=velocity_threshold, color='r', linestyle='--', label='Velocity Threshold')

# Mark threshold crossing
threshold_idx = next(i for i, e in enumerate(max_energy_over_time) if e >= velocity_threshold)
plt.plot(t[threshold_idx], max_energy_over_time[threshold_idx], 'ro', markersize=8)
plt.annotate('Threshold Crossed', 
            (t[threshold_idx], max_energy_over_time[threshold_idx]),
            xytext=(10, -20), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

plt.title('Energy Concentration Over Time')
plt.xlabel('Time')
plt.ylabel('Maximum Energy')
plt.grid(True, alpha=0.3)
plt.legend()
plt.savefig(output_dir / 'energy_vs_time.png')
plt.close()

# Plot 2: Velocity vs Time
plt.figure(figsize=(10, 6))
plt.plot(t, com_velocity, 'g-', linewidth=2)

# Mark velocity jumps
threshold_idx = next(i for i, e in enumerate(max_energy_over_time) if e >= velocity_threshold)
plt.plot(t[threshold_idx], com_velocity[threshold_idx], 'ro', markersize=8)
plt.annotate('Velocity Increase Begins', 
            (t[threshold_idx], com_velocity[threshold_idx]),
            xytext=(10, 20), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

plt.title('Energy Center Velocity Over Time')
plt.xlabel('Time')
plt.ylabel('Velocity')
plt.grid(True, alpha=0.3)
plt.savefig(output_dir / 'velocity_vs_time.png')
plt.close()

# Plot 3: Energy-Velocity Relationship
plt.figure(figsize=(10, 6))
plt.scatter(max_energy_over_time, com_velocity, c=range(len(t)), cmap='viridis')
plt.colorbar(label='Time')

plt.axvline(x=velocity_threshold, color='r', linestyle='--', label='Energy Threshold')

# Add annotations for key phases
plt.annotate('Pre-Threshold\n(Slow Movement)', 
            (max_energy_over_time[time_points//6], com_velocity[time_points//6]),
            xytext=(-40, 30), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

middle_idx = time_points//3 + time_points//6
plt.annotate('Acceleration Phase', 
            (max_energy_over_time[middle_idx], com_velocity[middle_idx]),
            xytext=(30, 20), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

late_idx = 2*(time_points//3) + time_points//6
plt.annotate('High-Velocity Phase\n(Complex Movement)', 
            (max_energy_over_time[late_idx], com_velocity[late_idx]),
            xytext=(-50, -30), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

plt.title('Energy-Velocity Relationship')
plt.xlabel('Energy Concentration')
plt.ylabel('Velocity')
plt.grid(True, alpha=0.3)
plt.legend()
plt.savefig(output_dir / 'energy_velocity_relationship.png')
plt.close()

# Plot 4: Trajectory Visualization
plt.figure(figsize=(10, 8))
plt.plot(center_of_mass_x, center_of_mass_y, 'b-', alpha=0.5, label='Energy Center Path')

# Color points based on velocity
for i in range(1, time_points):
    # Normalize velocity for coloring
    norm_velocity = (com_velocity[i] - min(com_velocity)) / (max(com_velocity) - min(com_velocity))
    color = plt.cm.plasma(norm_velocity)
    plt.plot([center_of_mass_x[i-1], center_of_mass_x[i]], 
             [center_of_mass_y[i-1], center_of_mass_y[i]], 
             '-', color=color, linewidth=2)

# Mark key points
plt.plot(center_of_mass_x[0], center_of_mass_y[0], 'bo', markersize=8, label='Start')
plt.plot(center_of_mass_x[-1], center_of_mass_y[-1], 'ro', markersize=8, label='End')
plt.plot(center_x, center_y, 'ko', markersize=10, label='Es (Center)')
plt.plot(ge_x, ge_y, 'go', markersize=10, label='Ge')

# Mark threshold crossing
threshold_idx = next(i for i, e in enumerate(max_energy_over_time) if e >= velocity_threshold)
plt.plot(center_of_mass_x[threshold_idx], center_of_mass_y[threshold_idx], 'mo', markersize=10)
plt.annotate('Threshold Crossed', 
            (center_of_mass_x[threshold_idx], center_of_mass_y[threshold_idx]),
            xytext=(30, 30), textcoords='offset points',
            arrowprops=dict(arrowstyle='->'))

# Add velocity vectors at key points
for idx in [time_points//4, time_points//2, 3*time_points//4]:
    vel_scale = 1.0  # Scale factor for visibility
    if idx > 0:
        dx = center_of_mass_x[idx] - center_of_mass_x[idx-1]
        dy = center_of_mass_y[idx] - center_of_mass_y[idx-1]
        magnitude = np.sqrt(dx**2 + dy**2)
        
        if magnitude > 0:
            dx, dy = dx/magnitude, dy/magnitude
            plt.arrow(center_of_mass_x[idx], center_of_mass_y[idx], 
                     vel_scale*com_velocity[idx]*dx, vel_scale*com_velocity[idx]*dy, 
                     head_width=0.3, head_length=0.5, fc='black', ec='black')

plt.title('Energy Center Trajectory')
plt.xlabel('x-coordinate')
plt.ylabel('y-coordinate')
plt.grid(True, alpha=0.3)
plt.legend(loc='upper left')
plt.axis('equal')  # Equal scaling for x and y
plt.savefig(output_dir / 'energy_trajectory.png')
plt.close()

# Print summary
print("Velocity Threshold Analysis Complete")
print(f"Generated visualizations in: {output_dir}/")
print("\nKey findings:")
print(f"1. Velocity threshold set at: {velocity_threshold:.2f}")
print(f"2. Threshold crossed at time t={t[threshold_idx]:.2f}")
print(f"3. Maximum velocity reached: {max(com_velocity):.2f}")
print(f"4. Velocity increase factor: {max(com_velocity)/com_velocity[threshold_idx]:.2f}x")

print("\nThis visualization demonstrates how the energy center's velocity increases")
print("dramatically after crossing the energy threshold, leading to more complex")
print("orbital motion patterns that could represent a DR=10 emergence phenomenon.")