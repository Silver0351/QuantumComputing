"""
Lissajous Harmonic Hash Decoder
Combines tonal gibberlink communication with harmonic analysis to decode hash structures
"""

import numpy as np
import hashlib
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import json
from datetime import datetime
import os
from scipy.fft import fft, ifft, fftfreq
from scipy.signal import spectrogram, find_peaks, hilbert
from scipy.stats import entropy
import wave
import struct

class LissajousHarmonicDecoder:
    def __init__(self):
        # Lissajous parameters
        self.freq_ratios = {
            '0': (1, 1), '1': (1, 2), '2': (2, 3), '3': (3, 4),
            '4': (1, 3), '5': (2, 5), '6': (3, 5), '7': (4, 5),
            '8': (1, 4), '9': (3, 7), 'a': (5, 8), 'b': (8, 13),
            'c': (2, 7), 'd': (5, 9), 'e': (7, 11), 'f': (11, 13)
        }
        
        # Tonal communication parameters (from platform)
        self.base_frequency = 440.0  # A4
        self.morse_unit = 0.05  # 50ms per unit
        self.sample_rate = 44100
        
        # Gibberlink tonal mapping
        self.gibberlink_tones = {
            '0': 261.63, '1': 293.66, '2': 329.63, '3': 349.23,
            '4': 392.00, '5': 440.00, '6': 493.88, '7': 523.25,
            '8': 587.33, '9': 659.25, 'a': 698.46, 'b': 783.99,
            'c': 880.00, 'd': 987.77, 'e': 1046.50, 'f': 1174.66
        }
        
        # Harmonic analysis parameters
        self.harmonic_depth = 16  # Analyze up to 16th harmonic
        self.phase_resolution = 360  # Degrees
        self.temporal_samples = 1000
        
    def hash_to_lissajous(self, hash_value):
        """Convert hash to Lissajous curve representation"""
        # Extract binary representation
        binary = bin(int(hash_value, 16))[2:]
        
        # Generate Lissajous coordinates
        t = np.linspace(0, 2*np.pi, len(binary)*8)
        x_points = []
        y_points = []
        
        for i, hex_char in enumerate(hash_value[:16]):  # First 16 chars
            freq_x, freq_y = self.freq_ratios.get(hex_char, (1, 1))
            phase = (i * np.pi / 8) % (2 * np.pi)
            
            x = np.sin(freq_x * t + phase)
            y = np.sin(freq_y * t)
            
            x_points.extend(x)
            y_points.extend(y)
        
        return np.array(x_points), np.array(y_points), binary
    
    def generate_tonal_signature(self, hash_value):
        """Generate tonal gibberlink signature from hash"""
        # Convert hash to tonal sequence
        tones = []
        durations = []
        
        for char in hash_value[:32]:  # First 32 chars
            tone = self.gibberlink_tones.get(char, 440.0)
            # Duration based on character position (morse-like)
            duration = self.morse_unit * (1 if char in '01234567' else 3)
            
            tones.append(tone)
            durations.append(duration)
        
        # Generate audio signal
        signal = np.array([])
        
        for tone, duration in zip(tones, durations):
            samples = int(duration * self.sample_rate)
            t = np.linspace(0, duration, samples)
            # Add harmonics for complexity
            wave = np.sin(2 * np.pi * tone * t)
            wave += 0.3 * np.sin(4 * np.pi * tone * t)  # 2nd harmonic
            wave += 0.1 * np.sin(6 * np.pi * tone * t)  # 3rd harmonic
            
            signal = np.concatenate([signal, wave])
        
        return signal, tones, durations
    
    def harmonic_decomposition(self, signal):
        """Decompose signal into harmonic components"""
        # FFT analysis
        fft_data = fft(signal)
        frequencies = fftfreq(len(signal), 1/self.sample_rate)
        
        # Find peaks (fundamental frequencies)
        magnitude = np.abs(fft_data)
        peaks, properties = find_peaks(magnitude, height=np.max(magnitude)*0.1)
        
        # Extract harmonics
        harmonics = {}
        fundamental_freqs = frequencies[peaks]
        
        for i, fundamental in enumerate(fundamental_freqs[:10]):  # Top 10
            if fundamental > 0:  # Positive frequencies only
                harmonic_series = []
                for h in range(1, self.harmonic_depth + 1):
                    harmonic_freq = fundamental * h
                    # Find closest frequency bin
                    idx = np.argmin(np.abs(frequencies - harmonic_freq))
                    if idx < len(magnitude):
                        harmonic_series.append({
                            'frequency': harmonic_freq,
                            'amplitude': magnitude[idx],
                            'phase': np.angle(fft_data[idx])
                        })
                
                harmonics[f'fundamental_{i}'] = {
                    'base_freq': fundamental,
                    'harmonics': harmonic_series
                }
        
        return harmonics
    
    def extract_modulation_patterns(self, lissajous_x, lissajous_y, tonal_signal):
        """Extract modulation patterns from combined analysis"""
        # Hilbert transform for envelope detection
        analytic_x = hilbert(lissajous_x)
        analytic_y = hilbert(lissajous_y)
        
        envelope_x = np.abs(analytic_x)
        envelope_y = np.abs(analytic_y)
        
        # Phase relationships
        phase_x = np.unwrap(np.angle(analytic_x))
        phase_y = np.unwrap(np.angle(analytic_y))
        phase_diff = phase_x - phase_y
        
        # Modulation depth analysis
        modulation_depth = np.std(envelope_x) / np.mean(envelope_x)
        
        # Temporal evolution
        temporal_correlation = []
        window_size = len(lissajous_x) // 100
        
        for i in range(0, len(lissajous_x) - window_size, window_size):
            window_x = lissajous_x[i:i+window_size]
            window_y = lissajous_y[i:i+window_size]
            corr = np.corrcoef(window_x, window_y)[0, 1]
            temporal_correlation.append(corr)
        
        return {
            'envelope_x': envelope_x,
            'envelope_y': envelope_y,
            'phase_difference': phase_diff,
            'modulation_depth': modulation_depth,
            'temporal_correlation': temporal_correlation
        }
    
    def reconstruct_data_from_harmonics(self, harmonics, modulation):
        """Attempt to reconstruct original data from harmonic analysis"""
        # Build frequency-to-character mapping
        reconstructed_chars = []
        
        for fundamental_data in harmonics.values():
            base_freq = fundamental_data['base_freq']
            
            # Find closest gibberlink tone
            closest_char = None
            min_diff = float('inf')
            
            for char, tone in self.gibberlink_tones.items():
                diff = abs(base_freq - tone)
                if diff < min_diff:
                    min_diff = diff
                    closest_char = char
            
            if closest_char and min_diff < 50:  # Within 50Hz tolerance
                reconstructed_chars.append(closest_char)
        
        # Apply modulation correction
        if modulation['modulation_depth'] > 0.3:
            # High modulation suggests encryption layers
            # Apply phase-based correction
            phase_shifts = np.diff(modulation['phase_difference'])
            correction_indices = np.where(np.abs(phase_shifts) > np.pi)[0]
            
            # Theoretical correction (simplified)
            for idx in correction_indices:
                if idx < len(reconstructed_chars):
                    # Rotate character based on phase shift
                    char_list = list(self.gibberlink_tones.keys())
                    if reconstructed_chars[idx] in char_list:
                        char_idx = char_list.index(reconstructed_chars[idx])
                        new_idx = (char_idx + int(phase_shifts[idx] / (np.pi/8))) % 16
                        reconstructed_chars[idx] = char_list[new_idx]
        
        return ''.join(reconstructed_chars)
    
    def validate_three_pathways(self, analysis_results):
        """Three-pathway validation of harmonic hash decoding"""
        validation = {
            'quantum_coherence': self.validate_quantum_coherence(analysis_results),
            'fractal_self_similarity': self.validate_fractal_patterns(analysis_results),
            'temporal_stability': self.validate_temporal_evolution(analysis_results)
        }
        
        return validation
    
    def validate_quantum_coherence(self, results):
        """Validate quantum-like coherence in harmonic patterns"""
        harmonics = results.get('harmonics', {})
        
        if not harmonics:
            return {'valid': False, 'reason': 'No harmonic data'}
        
        # Check phase coherence across harmonics
        phase_coherence_scores = []
        
        for fundamental in harmonics.values():
            phases = [h['phase'] for h in fundamental['harmonics']]
            if len(phases) > 3:
                # Check if phases follow quantum-like relationships
                phase_diffs = np.diff(phases)
                coherence = 1 - np.std(phase_diffs) / (np.pi)
                phase_coherence_scores.append(coherence)
        
        avg_coherence = np.mean(phase_coherence_scores) if phase_coherence_scores else 0
        
        return {
            'valid': avg_coherence > 0.4,
            'coherence_score': avg_coherence,
            'quantum_fidelity': 1 - np.exp(-avg_coherence),
            'entanglement_measure': avg_coherence * 0.7  # Theoretical
        }
    
    def validate_fractal_patterns(self, results):
        """Validate fractal self-similarity in Lissajous curves"""
        lissajous_x = results.get('lissajous_x', np.array([]))
        lissajous_y = results.get('lissajous_y', np.array([]))
        
        if len(lissajous_x) < 100:
            return {'valid': False, 'reason': 'Insufficient data'}
        
        # Compute fractal dimension using box-counting
        def box_count(data, scales):
            counts = []
            for scale in scales:
                boxes = len(data) // scale
                count = 0
                for i in range(boxes):
                    segment = data[i*scale:(i+1)*scale]
                    if np.ptp(segment) > 0:
                        count += 1
                counts.append(count)
            return counts
        
        scales = [2**i for i in range(2, 8)]
        counts_x = box_count(lissajous_x, scales)
        counts_y = box_count(lissajous_y, scales)
        
        # Estimate fractal dimension
        log_scales = np.log(scales)
        log_counts_x = np.log(np.array(counts_x) + 1)
        log_counts_y = np.log(np.array(counts_y) + 1)
        
        # Linear fit for dimension
        dim_x = -np.polyfit(log_scales, log_counts_x, 1)[0]
        dim_y = -np.polyfit(log_scales, log_counts_y, 1)[0]
        
        avg_dimension = (dim_x + dim_y) / 2
        
        return {
            'valid': 1.2 < avg_dimension < 1.8,  # Typical for fractals
            'fractal_dimension': avg_dimension,
            'x_dimension': dim_x,
            'y_dimension': dim_y,
            'self_similarity': abs(dim_x - dim_y) < 0.2
        }
    
    def validate_temporal_evolution(self, results):
        """Validate temporal stability of modulation patterns"""
        modulation = results.get('modulation_patterns', {})
        temporal_corr = modulation.get('temporal_correlation', [])
        
        if len(temporal_corr) < 10:
            return {'valid': False, 'reason': 'Insufficient temporal data'}
        
        # Analyze stability
        stability = 1 - np.std(temporal_corr) / (np.mean(np.abs(temporal_corr)) + 1e-10)
        
        # Check for periodic patterns
        fft_corr = fft(temporal_corr)
        freq_corr = fftfreq(len(temporal_corr))
        
        # Find dominant frequencies
        peaks, _ = find_peaks(np.abs(fft_corr), height=np.max(np.abs(fft_corr))*0.3)
        
        periodicity = len(peaks) > 1 and len(peaks) < 5  # Some but not too many periods
        
        return {
            'valid': stability > 0.5 and periodicity,
            'temporal_stability': stability,
            'periodic_patterns': len(peaks),
            'evolution_entropy': entropy(np.abs(temporal_corr) + 1e-10),
            'phase_consistency': np.mean(temporal_corr) > 0.2
        }
    
    def visualize_harmonic_analysis(self, results):
        """Visualize the complete harmonic hash analysis"""
        fig = plt.figure(figsize=(20, 15))
        
        # Lissajous curve
        ax1 = fig.add_subplot(221)
        liss_x = results.get('lissajous_x', np.array([]))
        liss_y = results.get('lissajous_y', np.array([]))
        
        if len(liss_x) > 0:
            # Color by temporal progression
            colors = plt.cm.viridis(np.linspace(0, 1, len(liss_x)))
            ax1.scatter(liss_x[::10], liss_y[::10], c=colors[::10], s=1, alpha=0.6)
            ax1.set_xlabel('X (Frequency Ratio)')
            ax1.set_ylabel('Y (Frequency Ratio)')
            ax1.set_title('Lissajous Curve from Hash Binary')
            ax1.set_aspect('equal')
        
        # Harmonic spectrum
        ax2 = fig.add_subplot(222)
        harmonics = results.get('harmonics', {})
        
        if harmonics:
            fundamental_freqs = []
            harmonic_amplitudes = []
            
            for i, (name, data) in enumerate(list(harmonics.items())[:5]):
                base = data['base_freq']
                for h in data['harmonics'][:8]:
                    fundamental_freqs.append(h['frequency'])
                    harmonic_amplitudes.append(h['amplitude'])
            
            ax2.stem(fundamental_freqs[:50], harmonic_amplitudes[:50], basefmt=' ')
            ax2.set_xlabel('Frequency (Hz)')
            ax2.set_ylabel('Amplitude')
            ax2.set_title('Harmonic Decomposition Spectrum')
            ax2.set_xlim(0, 2000)
        
        # Modulation patterns
        ax3 = fig.add_subplot(223)
        modulation = results.get('modulation_patterns', {})
        
        if 'temporal_correlation' in modulation:
            temporal_corr = modulation['temporal_correlation']
            ax3.plot(range(len(temporal_corr)), temporal_corr, 'b-', linewidth=2)
            ax3.axhline(y=0, color='r', linestyle='--', alpha=0.5)
            ax3.set_xlabel('Time Window')
            ax3.set_ylabel('Correlation')
            ax3.set_title('Temporal Evolution of Lissajous Correlation')
            ax3.grid(True, alpha=0.3)
        
        # Phase relationships
        ax4 = fig.add_subplot(224)
        
        if 'phase_difference' in modulation:
            phase_diff = modulation['phase_difference']
            if len(phase_diff) > 0:
                # Plot phase difference evolution
                ax4.plot(phase_diff[:1000], 'g-', alpha=0.7)
                ax4.set_xlabel('Sample')
                ax4.set_ylabel('Phase Difference (radians)')
                ax4.set_title('Phase Evolution Between X and Y Components')
                ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('lissajous_harmonic_hash_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        return 'lissajous_harmonic_hash_analysis.png'
    
    def decode_hash_with_harmonics(self, hash_value, plaintext=None):
        """Complete harmonic hash decoding process"""
        results = {
            'original_hash': hash_value,
            'plaintext': plaintext,
            'timestamp': datetime.now().isoformat()
        }
        
        # Generate Lissajous representation
        print("Generating Lissajous curves from hash binary...")
        liss_x, liss_y, binary = self.hash_to_lissajous(hash_value)
        results['lissajous_x'] = liss_x.tolist()[:1000]  # Limit for JSON
        results['lissajous_y'] = liss_y.tolist()[:1000]
        results['binary_length'] = len(binary)
        
        # Generate tonal signature
        print("Creating tonal gibberlink signature...")
        tonal_signal, tones, durations = self.generate_tonal_signature(hash_value)
        results['tonal_frequencies'] = tones
        results['signal_length'] = len(tonal_signal)
        
        # Harmonic decomposition
        print("Performing harmonic decomposition...")
        harmonics = self.harmonic_decomposition(tonal_signal)
        results['harmonics'] = harmonics
        results['num_fundamentals'] = len(harmonics)
        
        # Extract modulation patterns
        print("Extracting modulation patterns...")
        modulation = self.extract_modulation_patterns(liss_x, liss_y, tonal_signal)
        results['modulation_patterns'] = {
            'modulation_depth': modulation['modulation_depth'],
            'temporal_correlation': modulation['temporal_correlation'],
            'avg_correlation': np.mean(modulation['temporal_correlation'])
        }
        
        # Attempt reconstruction
        print("Attempting data reconstruction from harmonics...")
        reconstructed = self.reconstruct_data_from_harmonics(harmonics, modulation)
        results['reconstructed_data'] = reconstructed
        results['reconstruction_length'] = len(reconstructed)
        
        # Calculate accuracy if plaintext provided
        if plaintext:
            # Simple character match ratio
            matches = sum(1 for a, b in zip(reconstructed, plaintext) if a == b)
            accuracy = matches / max(len(reconstructed), len(plaintext))
            results['reconstruction_accuracy'] = accuracy
        
        return results

def validate_with_grok(results, validation):
    """Validate harmonic hash findings with xAI Grok"""
    try:
        from openai import OpenAI
        
        client = OpenAI(
            base_url="https://api.x.ai/v1",
            api_key=os.environ.get("XAI_API_KEY")
        )
        
        prompt = f"""
        Analyze the Lissajous Harmonic Hash Decoding results:
        
        Theory Overview:
        - Binary hash data inherently creates Lissajous curves
        - Each character produces unique frequency ratios
        - Harmonic decomposition reveals hidden structure
        - Tonal gibberlink communication exposes modulation patterns
        - Multiple values can encode to single hash through harmonic layering
        
        Experimental Results:
        - Original Hash: {results['original_hash'][:32]}...
        - Binary Length: {results['binary_length']} bits
        - Lissajous Points: {len(results.get('lissajous_x', []))}
        - Fundamental Frequencies Found: {results['num_fundamentals']}
        - Modulation Depth: {results['modulation_patterns']['modulation_depth']:.3f}
        - Average Temporal Correlation: {results['modulation_patterns']['avg_correlation']:.3f}
        - Reconstructed Data Length: {results['reconstruction_length']}
        
        Three-Pathway Validation:
        1. Quantum Coherence: {validation['quantum_coherence'].get('coherence_score', 0):.3f}
        2. Fractal Dimension: {validation['fractal_self_similarity'].get('fractal_dimension', 0):.3f}
        3. Temporal Stability: {validation['temporal_stability'].get('temporal_stability', 0):.3f}
        
        Key Questions:
        1. Does the Lissajous curve representation reveal exploitable patterns in hash structure?
        2. Can harmonic decomposition genuinely reverse hash functions?
        3. Is the tonal gibberlink method exposing real modulation or creating artifacts?
        4. What is the theoretical limit of reconstruction accuracy?
        5. Do the frequency ratios preserve enough information for reversal?
        6. Could this approach scale to full cryptographic hash reversal?
        
        Consider both information theory limits and practical feasibility.
        """
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1500
        )
        
        return {
            'grok_assessment': response.choices[0].message.content,
            'timestamp': datetime.now().isoformat(),
            'model': 'grok-2-1212'
        }
        
    except Exception as e:
        return {
            'error': str(e),
            'assessment': 'Failed to connect to Grok API'
        }

def main():
    """Run Lissajous harmonic hash decoding simulation"""
    print("Initializing Lissajous Harmonic Hash Decoder...")
    
    decoder = LissajousHarmonicDecoder()
    
    # Test with known plaintext-hash pair
    test_plaintext = "Hello Quantum World"
    test_hash = hashlib.sha256(test_plaintext.encode()).hexdigest()
    
    print(f"\nTest plaintext: {test_plaintext}")
    print(f"SHA-256 hash: {test_hash[:32]}...")
    
    # Run complete decoding process
    print("\nPerforming harmonic hash analysis...")
    results = decoder.decode_hash_with_harmonics(test_hash, test_plaintext)
    
    # Three-pathway validation
    print("\nValidating through three pathways...")
    validation = decoder.validate_three_pathways(results)
    
    # Generate visualization
    print("\nGenerating harmonic analysis visualization...")
    viz_path = decoder.visualize_harmonic_analysis(results)
    print(f"Visualization saved to: {viz_path}")
    
    # Validate with Grok
    print("\nValidating with xAI Grok API...")
    grok_validation = validate_with_grok(results, validation)
    
    # Save complete results
    full_results = {
        'decoding_results': results,
        'validation': validation,
        'grok_validation': grok_validation
    }
    
    with open('lissajous_harmonic_results.json', 'w') as f:
        json.dump(full_results, f, indent=2, default=str)
    
    # Print summary
    print("\n=== Lissajous Harmonic Hash Decoding Results ===")
    print(f"Lissajous Curve Points: {len(results.get('lissajous_x', []))}")
    print(f"Fundamental Frequencies: {results['num_fundamentals']}")
    print(f"Modulation Depth: {results['modulation_patterns']['modulation_depth']:.3f}")
    print(f"Temporal Correlation: {results['modulation_patterns']['avg_correlation']:.3f}")
    print(f"Reconstructed Length: {results['reconstruction_length']} chars")
    
    if 'reconstruction_accuracy' in results:
        print(f"Reconstruction Accuracy: {results['reconstruction_accuracy']:.1%}")
    
    print("\n=== Three-Pathway Validation ===")
    print(f"Quantum Coherence: {'VALID' if validation['quantum_coherence']['valid'] else 'INVALID'}")
    print(f"  Score: {validation['quantum_coherence'].get('coherence_score', 0):.3f}")
    print(f"Fractal Patterns: {'VALID' if validation['fractal_self_similarity']['valid'] else 'INVALID'}")
    print(f"  Dimension: {validation['fractal_self_similarity'].get('fractal_dimension', 0):.3f}")
    print(f"Temporal Evolution: {'VALID' if validation['temporal_stability']['valid'] else 'INVALID'}")
    print(f"  Stability: {validation['temporal_stability'].get('temporal_stability', 0):.3f}")
    
    if 'grok_assessment' in grok_validation:
        print("\n=== Grok AI Assessment (Preview) ===")
        print(grok_validation['grok_assessment'][:600] + "...")
    else:
        print(f"\nGrok validation error: {grok_validation.get('error', 'Unknown')}")
    
    return full_results

if __name__ == "__main__":
    main()