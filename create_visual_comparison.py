"""
Create visual comparison between 518/118 and 581/118 configurations.
"""

import matplotlib.pyplot as plt
import numpy as np

# Configuration data
configs = {
    '518/118': {
        'total_protons': 636,
        'digital_root': 6,
        'max_capacity': 100.0,
        'charging_rate': 0.729,
        'discharge_rate': 4.2648,
        'efficiency': 1.0,
        'structure': '5→1→8 / 1→1→8',
        'description': 'Standard configuration with sub-optimal energy flow path'
    },
    '581/118': {
        'total_protons': 699,
        'digital_root': 6,
        'max_capacity': 120.0,
        'charging_rate': 1.1365,
        'discharge_rate': 3.8923,
        'efficiency': 1.4,
        'structure': '5→8→1 / 1→1→8',
        'description': 'Enhanced configuration with optimal energy transfer path'
    }
}

# Create comparative visualization
plt.figure(figsize=(14, 10))

# Metrics to compare
metrics = ['max_capacity', 'charging_rate', 'discharge_rate']
labels = ['Maximum Capacity', 'Charging Rate', 'Controlled Discharge Rate']

# Normalize values for visual comparison
max_values = {
    metric: max(configs['518/118'][metric], configs['581/118'][metric])
    for metric in metrics
}

norm_values = {
    config: {
        metric: configs[config][metric] / max_values[metric]
        for metric in metrics
    }
    for config in configs
}

# Create bar positions
x = np.arange(len(metrics))
width = 0.35

# Plot bars
fig, ax = plt.subplots(figsize=(14, 8))
bars1 = ax.bar(x - width/2, [norm_values['518/118'][m] for m in metrics], width, 
              label='518/118 Configuration', color='royalblue')
bars2 = ax.bar(x + width/2, [norm_values['581/118'][m] for m in metrics], width, 
              label='581/118 Configuration', color='tomato')

# Calculate improvement percentages
improvements = []
for metric in metrics:
    if metric == 'discharge_rate':
        # For discharge rate, lower is better
        imp = ((configs['518/118'][metric] - configs['581/118'][metric]) / 
               configs['518/118'][metric]) * 100
    else:
        # For other metrics, higher is better
        imp = ((configs['581/118'][metric] - configs['518/118'][metric]) / 
               configs['518/118'][metric]) * 100
    improvements.append(imp)

# Add labels and annotations
ax.set_ylabel('Normalized Performance')
ax.set_title('Proton Configuration Battery Characteristics: 518/118 vs 581/118')
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()

# Add actual values and improvement percentages
for i, m in enumerate(metrics):
    v1 = configs['518/118'][m]
    v2 = configs['581/118'][m]
    
    ax.text(i - width/2, norm_values['518/118'][m] + 0.03, f"{v1:.2f}", 
           ha='center', va='bottom', fontsize=10)
    ax.text(i + width/2, norm_values['581/118'][m] + 0.03, f"{v2:.2f}", 
           ha='center', va='bottom', fontsize=10)
    
    y_pos = max(norm_values['518/118'][m], norm_values['581/118'][m]) + 0.15
    
    if m == 'discharge_rate':
        color = 'green' if improvements[i] > 0 else 'red'
        ax.text(i, y_pos, f"{improvements[i]:+.1f}%", ha='center', va='bottom',
               fontsize=12, fontweight='bold', color=color)
    else:
        color = 'green' if improvements[i] > 0 else 'red'
        ax.text(i, y_pos, f"{improvements[i]:+.1f}%", ha='center', va='bottom',
               fontsize=12, fontweight='bold', color=color)

# Configuration diagrams
fig.text(0.1, 0.02, f"518/118 Configuration\nTotal Protons: {configs['518/118']['total_protons']}\nDigital Root: {configs['518/118']['digital_root']}\nSequence: {configs['518/118']['structure']}\n{configs['518/118']['description']}", 
        fontsize=11, ha='left', bbox=dict(facecolor='royalblue', alpha=0.1))

fig.text(0.65, 0.02, f"581/118 Configuration\nTotal Protons: {configs['581/118']['total_protons']}\nDigital Root: {configs['581/118']['digital_root']}\nSequence: {configs['581/118']['structure']}\n{configs['581/118']['description']}", 
        fontsize=11, ha='left', bbox=dict(facecolor='tomato', alpha=0.1))

# Main conclusion
fig.text(0.5, 0.92, "Reconfiguration Analysis: 518/118 → 581/118", 
        fontsize=14, weight='bold', ha='center')

fig.text(0.5, 0.88, 
        "The 581/118 configuration demonstrates superior battery-like characteristics\n"
        "By repositioning the 8 to the middle position, we create an enhanced energy transfer pathway\n"
        "while maintaining the same digital root (DR=5) but increasing total proton count", 
        fontsize=12, ha='center')

plt.tight_layout(rect=[0, 0.12, 1, 0.88])
plt.savefig("results/proton_configuration_comparison.png")
print("Visual comparison saved as 'results/proton_configuration_comparison.png'")

if __name__ == "__main__":
    plt.show()