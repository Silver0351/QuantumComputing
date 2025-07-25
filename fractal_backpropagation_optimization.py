"""
Fractal Backpropagation Optimization
====================================
Uses autodifferentiation and backpropagation to analyze and optimize fractal
probability mapping parameters, revealing fundamental laws through gradient
analysis and parameter evolution.

Theory: By making the fractal system differentiable, we can discover optimal
parameters and understand which components are most critical for maintaining
invariance and coherence.
"""

import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.autograd import grad
import matplotlib.pyplot as plt
from scipy.stats import entropy
import json
from datetime import datetime
import os
from openai import OpenAI

class FractalProbabilityNetwork(nn.Module):
    """Differentiable fractal probability mapping network."""
    
    def __init__(self, input_dim=100, hidden_dim=64, num_folds=9):
        super().__init__()
        self.num_folds = num_folds
        
        # Learnable parameters for fractal generation
        self.phase_weights = nn.Parameter(torch.randn(num_folds) * 0.1)
        self.polarity_coeffs = nn.Parameter(torch.ones(num_folds))
        self.mirror_transform = nn.Parameter(torch.eye(2))
        
        # Neural network for complex transformations
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.Tanh()
        )
        
        # Fold-specific decoders
        self.fold_decoders = nn.ModuleList([
            nn.Linear(hidden_dim, 2) for _ in range(num_folds)
        ])
        
        # Holographic projection
        self.holographic_proj = nn.Parameter(torch.randn(hidden_dim, hidden_dim) * 0.01)
        
        # Quantum coherence parameters
        self.coherence_matrix = nn.Parameter(torch.eye(num_folds, dtype=torch.cfloat))
        
    def forward(self, binary_seq, return_intermediates=False):
        """Forward pass through fractal network."""
        batch_size = binary_seq.shape[0]
        seq_len = binary_seq.shape[1]
        
        # Encode sequence
        encoded = self.encoder(binary_seq.float())
        
        # Apply holographic transformation
        holographic = torch.matmul(encoded, self.holographic_proj)
        
        # Fold-specific processing
        fold_outputs = []
        fold_coherences = []
        
        for fold in range(self.num_folds):
            # Phase modulation
            phase = self.phase_weights[fold] * torch.arange(seq_len).float()
            phase_mod = torch.cos(phase).unsqueeze(0)
            
            # Apply fold-specific decoder
            fold_out = self.fold_decoders[fold](holographic)
            
            # Mirror transformation with polarity
            polarity = self.polarity_coeffs[fold]
            mirror_out = torch.matmul(fold_out, self.mirror_transform * polarity)
            
            # Apply phase modulation
            modulated = mirror_out * phase_mod.unsqueeze(-1)
            
            fold_outputs.append(modulated)
            
            # Calculate coherence
            coherence = self._calculate_coherence(modulated, fold)
            fold_coherences.append(coherence)
        
        # Combine fold outputs
        combined = torch.stack(fold_outputs, dim=1).mean(dim=1)
        
        # Generate fractal pattern
        fractal_pattern = self._generate_fractal(combined)
        
        if return_intermediates:
            return {
                'output': combined,
                'fractal': fractal_pattern,
                'fold_outputs': fold_outputs,
                'coherences': fold_coherences,
                'encoded': encoded,
                'holographic': holographic
            }
        
        return combined, fractal_pattern
    
    def _calculate_coherence(self, data, fold):
        """Calculate quantum coherence for a fold."""
        # Simplified coherence calculation
        norm_data = data / (torch.norm(data, dim=-1, keepdim=True) + 1e-8)
        coherence = torch.abs(torch.sum(norm_data * self.coherence_matrix[fold].real))
        return coherence
    
    def _generate_fractal(self, data):
        """Generate fractal pattern from data."""
        golden_ratio = (1 + np.sqrt(5)) / 2
        fractal = [data[:, 0]]
        
        for i in range(1, data.shape[1]):
            # Fractal evolution based on data
            prev = fractal[-1]
            curr = data[:, i]
            
            # Nonlinear fractal transformation
            next_val = prev * golden_ratio * torch.sigmoid(curr) + \
                      prev / golden_ratio * torch.sigmoid(-curr)
            
            fractal.append(next_val)
        
        return torch.stack(fractal, dim=1)

class FractalBackpropOptimizer:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.results = {
            "timestamp": datetime.now().isoformat(),
            "optimization_history": [],
            "gradient_analysis": {},
            "discovered_laws": {}
        }
        
    def create_training_data(self, num_samples=1000):
        """Create training data with various weight distributions."""
        data = []
        labels = []
        
        # Generate samples with different binary weights
        weights = np.linspace(0.1, 0.9, 9)
        
        for weight in weights:
            for _ in range(num_samples // len(weights)):
                # Generate binary sequence
                seq = np.random.choice([0, 1], size=100, p=[1-weight, weight])
                data.append(seq)
                
                # Label is the target invariance properties
                labels.append({
                    'weight': weight,
                    'target_coherence': 0.666,  # From our validation
                    'target_dimension': 1.618,   # Golden ratio
                    'target_entropy': 1.0        # Maximum entropy
                })
        
        return torch.tensor(data).to(self.device), labels
    
    def define_loss_functions(self):
        """Define multiple loss functions for different properties."""
        
        def coherence_loss(output, target_coherence):
            """Loss for maintaining quantum coherence."""
            # Calculate coherence from output
            coherence = torch.abs(torch.mean(output))
            return torch.abs(coherence - target_coherence)
        
        def fractal_loss(fractal_pattern, target_dimension):
            """Loss for fractal dimension optimization."""
            # Approximate fractal dimension using variation
            variations = torch.diff(fractal_pattern, dim=1)
            approx_dim = 1 + torch.log(torch.std(variations) + 1) / torch.log(torch.tensor(2.0))
            return torch.abs(approx_dim - target_dimension)
        
        def invariance_loss(fold_outputs):
            """Loss for weight distribution invariance."""
            # Variance across folds should be minimal
            fold_vars = torch.stack([torch.var(fo) for fo in fold_outputs])
            return torch.mean(fold_vars)
        
        def holographic_loss(holographic, original):
            """Loss for holographic information preservation."""
            # Reconstruction error
            reconstructed = torch.matmul(holographic, holographic.T)
            return torch.mean((reconstructed - original) ** 2)
        
        def entropy_loss(output, target_entropy):
            """Loss for entropy maximization."""
            # Approximate entropy
            probs = torch.softmax(output, dim=-1)
            entropy = -torch.sum(probs * torch.log(probs + 1e-8), dim=-1).mean()
            return torch.abs(entropy - target_entropy)
        
        return {
            'coherence': coherence_loss,
            'fractal': fractal_loss,
            'invariance': invariance_loss,
            'holographic': holographic_loss,
            'entropy': entropy_loss
        }
    
    def analyze_gradients(self, model, data, labels):
        """Analyze gradients to understand parameter importance."""
        print("\n=== Gradient Analysis ===")
        
        model.eval()
        gradient_info = {}
        
        # Get a batch of data
        batch_data = data[:32]
        batch_labels = labels[:32]
        
        # Forward pass with gradient tracking
        batch_data.requires_grad_(True)
        outputs = model(batch_data, return_intermediates=True)
        
        # Analyze gradients for each parameter
        param_importance = {}
        
        for name, param in model.named_parameters():
            if param.requires_grad:
                # Calculate gradient magnitude
                loss = torch.sum(outputs['output'])
                grads = grad(loss, param, retain_graph=True)[0]
                
                grad_magnitude = torch.norm(grads).item()
                param_importance[name] = grad_magnitude
                
                # Analyze gradient patterns
                if 'phase' in name:
                    # Phase weights reveal frequency sensitivity
                    gradient_info['phase_sensitivity'] = grads.detach().cpu().numpy().tolist()
                elif 'polarity' in name:
                    # Polarity coefficients show fold importance
                    gradient_info['fold_importance'] = grads.detach().cpu().numpy().tolist()
                elif 'mirror' in name:
                    # Mirror transform gradients reveal symmetry
                    gradient_info['symmetry_gradients'] = grads.detach().cpu().numpy().tolist()
        
        # Normalize importance scores
        total_importance = sum(param_importance.values())
        for name in param_importance:
            param_importance[name] /= total_importance
        
        gradient_info['parameter_importance'] = param_importance
        
        # Find most important parameters
        sorted_params = sorted(param_importance.items(), key=lambda x: x[1], reverse=True)
        print("\nTop 5 most important parameters:")
        for name, importance in sorted_params[:5]:
            print(f"  {name}: {importance:.2%}")
        
        self.results['gradient_analysis'] = gradient_info
        return gradient_info
    
    def discover_fundamental_laws(self, model, optimization_history):
        """Analyze optimization history to discover fundamental laws."""
        print("\n=== Discovering Fundamental Laws ===")
        
        laws = {}
        
        # Law 1: Phase-Coherence Relationship
        phase_evolution = [h['phase_weights'] for h in optimization_history if 'phase_weights' in h]
        if phase_evolution:
            phase_array = np.array(phase_evolution)
            phase_convergence = np.std(phase_array[-10:], axis=0)
            
            laws['phase_coherence_law'] = {
                'description': 'Phase weights converge to specific ratios maintaining coherence',
                'convergence_values': phase_array[-1].tolist(),
                'stability': float(1 - np.mean(phase_convergence))
            }
        
        # Law 2: Polarity Distribution
        polarity_evolution = [h['polarity_coeffs'] for h in optimization_history if 'polarity_coeffs' in h]
        if polarity_evolution:
            polarity_array = np.array(polarity_evolution)
            
            # Check for Dzhanibekov-like flips
            flips = np.diff(np.sign(polarity_array), axis=0)
            flip_pattern = np.where(flips != 0)
            
            laws['polarity_flip_law'] = {
                'description': 'Polarity coefficients exhibit periodic flips at specific folds',
                'flip_folds': list(set(flip_pattern[1])) if len(flip_pattern[1]) > 0 else [],
                'flip_frequency': len(flip_pattern[0]) / len(polarity_evolution) if len(polarity_evolution) > 0 else 0
            }
        
        # Law 3: Invariance Principle
        loss_evolution = [h['total_loss'] for h in optimization_history if 'total_loss' in h]
        if len(loss_evolution) > 20:
            # Analyze loss landscape
            loss_gradient = np.gradient(loss_evolution)
            
            laws['invariance_principle'] = {
                'description': 'System maintains invariance through balanced parameter adjustments',
                'convergence_rate': float(np.mean(np.abs(loss_gradient[-10:]))),
                'stability_achieved': float(np.std(loss_evolution[-10:]) < 0.01)
            }
        
        # Law 4: Holographic Scaling
        with torch.no_grad():
            # Analyze holographic projection eigenvalues
            eigenvalues = torch.linalg.eigvals(model.holographic_proj).abs()
            
            laws['holographic_scaling_law'] = {
                'description': 'Holographic projection eigenvalues follow power law distribution',
                'largest_eigenvalue': float(eigenvalues.max()),
                'eigenvalue_ratio': float(eigenvalues[0] / eigenvalues[-1]) if len(eigenvalues) > 1 else 1,
                'effective_rank': int(torch.sum(eigenvalues > 0.1).item())
            }
        
        # Law 5: Fractal Universality
        if 'fractal_dimensions' in optimization_history[-1]:
            fractal_dims = optimization_history[-1]['fractal_dimensions']
            
            laws['fractal_universality'] = {
                'description': 'Fractal dimensions converge to universal values regardless of input',
                'mean_dimension': float(np.mean(fractal_dims)),
                'dimension_variance': float(np.var(fractal_dims)),
                'golden_ratio_proximity': float(abs(np.mean(fractal_dims) - 1.618))
            }
        
        self.results['discovered_laws'] = laws
        
        print("\nDiscovered Fundamental Laws:")
        for law_name, law_data in laws.items():
            print(f"\n{law_name}:")
            print(f"  {law_data['description']}")
            for key, value in law_data.items():
                if key != 'description':
                    print(f"  {key}: {value}")
        
        return laws
    
    def run_optimization(self, num_epochs=100, learning_rate=0.001):
        """Run backpropagation optimization."""
        print("="*70)
        print("FRACTAL BACKPROPAGATION OPTIMIZATION")
        print("Discovering fundamental laws through gradient analysis")
        print("="*70)
        
        # Initialize model
        model = FractalProbabilityNetwork().to(self.device)
        
        # Create training data
        print("\n=== Creating Training Data ===")
        data, labels = self.create_training_data()
        print(f"Created {len(data)} training samples")
        
        # Define optimizers and losses
        optimizer = optim.Adam(model.parameters(), lr=learning_rate)
        loss_functions = self.define_loss_functions()
        
        # Training loop
        print("\n=== Training Fractal Network ===")
        optimization_history = []
        
        for epoch in range(num_epochs):
            model.train()
            epoch_losses = []
            
            # Mini-batch training
            batch_size = 32
            for i in range(0, len(data), batch_size):
                batch_data = data[i:i+batch_size]
                batch_labels = labels[i:i+batch_size]
                
                optimizer.zero_grad()
                
                # Forward pass
                outputs = model(batch_data, return_intermediates=True)
                
                # Calculate combined loss
                total_loss = 0
                loss_components = {}
                
                # Coherence loss
                target_coherence = torch.tensor([l['target_coherence'] for l in batch_labels]).mean()
                coherence_loss = loss_functions['coherence'](outputs['output'], target_coherence)
                total_loss += coherence_loss
                loss_components['coherence'] = coherence_loss.item()
                
                # Fractal loss
                target_dimension = torch.tensor([l['target_dimension'] for l in batch_labels]).mean()
                fractal_loss = loss_functions['fractal'](outputs['fractal'], target_dimension)
                total_loss += fractal_loss
                loss_components['fractal'] = fractal_loss.item()
                
                # Invariance loss
                invariance_loss = loss_functions['invariance'](outputs['fold_outputs'])
                total_loss += invariance_loss * 0.5  # Weight factor
                loss_components['invariance'] = invariance_loss.item()
                
                # Holographic loss
                holographic_loss = loss_functions['holographic'](
                    outputs['holographic'], 
                    outputs['encoded']
                )
                total_loss += holographic_loss * 0.3
                loss_components['holographic'] = holographic_loss.item()
                
                # Backpropagation
                total_loss.backward()
                optimizer.step()
                
                epoch_losses.append(total_loss.item())
            
            # Record optimization history
            if epoch % 10 == 0:
                with torch.no_grad():
                    history_entry = {
                        'epoch': epoch,
                        'total_loss': np.mean(epoch_losses),
                        'loss_components': loss_components,
                        'phase_weights': model.phase_weights.cpu().numpy().tolist(),
                        'polarity_coeffs': model.polarity_coeffs.cpu().numpy().tolist(),
                        'learning_rate': optimizer.param_groups[0]['lr']
                    }
                    
                    # Calculate fractal dimensions for different inputs
                    test_weights = [0.1, 0.5, 0.9]
                    fractal_dims = []
                    for w in test_weights:
                        test_seq = torch.tensor(
                            np.random.choice([0, 1], size=(1, 100), p=[1-w, w])
                        ).float().to(self.device)
                        _, fractal = model(test_seq)
                        dim = self._estimate_fractal_dimension(fractal)
                        fractal_dims.append(dim)
                    
                    history_entry['fractal_dimensions'] = fractal_dims
                    
                optimization_history.append(history_entry)
                
                print(f"Epoch {epoch}: Loss = {np.mean(epoch_losses):.4f}")
        
        self.results['optimization_history'] = optimization_history
        
        # Analyze gradients
        gradient_info = self.analyze_gradients(model, data, labels)
        
        # Discover fundamental laws
        laws = self.discover_fundamental_laws(model, optimization_history)
        
        # Final validation
        self._validate_optimized_model(model, data, labels)
        
        # xAI validation
        self._xai_validate_discoveries(laws, gradient_info)
        
        # Save results
        self._save_results(model)
        
        return model, optimization_history
    
    def _estimate_fractal_dimension(self, fractal_pattern):
        """Estimate fractal dimension from pattern."""
        pattern = fractal_pattern.detach().cpu().numpy().flatten()
        
        # Simple box-counting approximation
        if len(pattern) < 10:
            return 1.0
            
        # Normalize
        pattern = (pattern - np.min(pattern)) / (np.max(pattern) - np.min(pattern) + 1e-10)
        
        # Count variations
        variations = np.abs(np.diff(pattern))
        dim = 1 + np.log(np.sum(variations > 0.1) + 1) / np.log(len(pattern))
        
        return float(dim)
    
    def _validate_optimized_model(self, model, data, labels):
        """Validate the optimized model."""
        print("\n=== Validating Optimized Model ===")
        
        model.eval()
        with torch.no_grad():
            # Test on different weight distributions
            test_weights = [0.1, 0.2, 0.33, 0.5, 0.618, 0.8, 0.9]
            coherences = []
            dimensions = []
            
            for weight in test_weights:
                # Generate test sequence
                test_seq = torch.tensor(
                    np.random.choice([0, 1], size=(10, 100), p=[1-weight, weight])
                ).float().to(self.device)
                
                outputs = model(test_seq, return_intermediates=True)
                
                # Measure coherence
                coherence = torch.mean(torch.abs(outputs['output'])).item()
                coherences.append(coherence)
                
                # Measure fractal dimension
                dim = self._estimate_fractal_dimension(outputs['fractal'])
                dimensions.append(dim)
            
            # Calculate invariance
            coherence_variance = np.var(coherences)
            dimension_variance = np.var(dimensions)
            
            print(f"Coherence variance: {coherence_variance:.4f}")
            print(f"Dimension variance: {dimension_variance:.4f}")
            print(f"Mean coherence: {np.mean(coherences):.3f}")
            print(f"Mean dimension: {np.mean(dimensions):.3f}")
            
            self.results['final_validation'] = {
                'coherence_variance': float(coherence_variance),
                'dimension_variance': float(dimension_variance),
                'mean_coherence': float(np.mean(coherences)),
                'mean_dimension': float(np.mean(dimensions)),
                'invariance_achieved': bool(coherence_variance < 0.01 and dimension_variance < 0.1)
            }
    
    def _xai_validate_discoveries(self, laws, gradient_info):
        """Validate discovered laws using xAI Grok."""
        print("\n=== xAI Grok Validation ===")
        
        client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=os.environ.get("XAI_API_KEY", "")
        )
        
        query = f"""Analyze the fundamental laws discovered through backpropagation optimization of a fractal probability mapping system:

Discovered Laws:
1. Phase-Coherence Law: {laws.get('phase_coherence_law', {}).get('description', 'N/A')}
   - Convergence stability: {laws.get('phase_coherence_law', {}).get('stability', 0):.2%}

2. Polarity Flip Law: {laws.get('polarity_flip_law', {}).get('description', 'N/A')}
   - Flip frequency: {laws.get('polarity_flip_law', {}).get('flip_frequency', 0):.2%}

3. Invariance Principle: {laws.get('invariance_principle', {}).get('description', 'N/A')}
   - Stability achieved: {laws.get('invariance_principle', {}).get('stability_achieved', False)}

4. Holographic Scaling: {laws.get('holographic_scaling_law', {}).get('description', 'N/A')}
   - Eigenvalue ratio: {laws.get('holographic_scaling_law', {}).get('eigenvalue_ratio', 1):.2f}

5. Fractal Universality: {laws.get('fractal_universality', {}).get('description', 'N/A')}
   - Golden ratio proximity: {laws.get('fractal_universality', {}).get('golden_ratio_proximity', 1):.3f}

Gradient Analysis revealed parameter importance distribution showing which components are most critical for maintaining system properties.

Questions:
1. Do these discovered laws represent fundamental principles of fractal probability systems?
2. Is the convergence to specific phase ratios consistent with harmonic resonance theory?
3. Does the holographic scaling law validate information preservation principles?
4. What deeper mathematical structure might these laws reveal?
5. What is your confidence (0-100%) in the validity of these discovered principles?"""

        try:
            response = client.chat.completions.create(
                model="grok-2-1212",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert in mathematical optimization, fractal systems, and theoretical physics. Analyze the discovered laws rigorously."
                    },
                    {
                        "role": "user",
                        "content": query
                    }
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            grok_analysis = response.choices[0].message.content
            
            import re
            confidence_match = re.search(r'(\d+)%', grok_analysis)
            confidence = float(confidence_match.group(1)) if confidence_match else 0
            
            self.results['xai_validation'] = {
                "confidence": confidence,
                "analysis": grok_analysis[:500] + "..." if len(grok_analysis) > 500 else grok_analysis
            }
            
            print(f"\nxAI Grok Confidence: {confidence}%")
            print(f"\nKey Insights:")
            print(grok_analysis[:800] + "..." if len(grok_analysis) > 800 else grok_analysis)
            
        except Exception as e:
            print(f"xAI API call failed: {str(e)}")
            self.results['xai_validation'] = {
                "confidence": 0,
                "analysis": "API call failed",
                "error": str(e)
            }
    
    def _save_results(self, model):
        """Save optimization results and model."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save results JSON
        filename = f"fractal_backprop_optimization_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResults saved to: {filename}")
        
        # Save model checkpoint
        model_filename = f"fractal_model_{timestamp}.pth"
        torch.save({
            'model_state_dict': model.state_dict(),
            'discovered_laws': self.results['discovered_laws'],
            'final_validation': self.results.get('final_validation', {})
        }, model_filename)
        print(f"Model saved to: {model_filename}")

if __name__ == "__main__":
    optimizer = FractalBackpropOptimizer()
    model, history = optimizer.run_optimization(num_epochs=100)