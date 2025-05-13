#!/usr/bin/env python3
"""
Quantum Framework Benchmark Suite - GUI Version

A simple GUI for running benchmarks without needing to use the command line.
"""

import os
import sys
import time
import json
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib
matplotlib.use('TkAgg')  # Use TkAgg backend
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Add the current directory to path so we can import our modules
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import utility modules
from utils.digital_root import digital_root, optimized_digital_root
from utils.circular_buffer import CircularBuffer, PalindromicCircularBuffer
from utils.compression import StandardCompression, TonalCompression

class BenchmarkResult:
    """Class to store benchmark results"""
    def __init__(self, name, traditional_time, optimized_time, traditional_memory=0, optimized_memory=0):
        self.name = name
        self.traditional_time = traditional_time
        self.optimized_time = optimized_time
        self.traditional_memory = traditional_memory
        self.optimized_memory = optimized_memory
        
    @property
    def speedup(self):
        """Calculate speedup factor"""
        if self.traditional_time > 0:
            return self.optimized_time / self.traditional_time
        return 1.0
    
    @property
    def memory_reduction(self):
        """Calculate memory reduction percentage"""
        if self.traditional_memory > 0:
            return (self.traditional_memory - self.optimized_memory) / self.traditional_memory * 100
        return 0.0

class BenchmarkWorker:
    """Class to run benchmarks in a separate thread"""
    def __init__(self, app):
        self.app = app
        self.results = {}
        self.running = False
    
    def run_all_benchmarks(self):
        """Run all benchmarks"""
        self.running = True
        self.app.update_status("Running Digital Root benchmark...")
        self.run_digital_root_benchmark()
        
        self.app.update_status("Running Circular Buffer benchmark...")
        self.run_circular_buffer_benchmark()
        
        self.app.update_status("Running Compression benchmark...")
        self.run_compression_benchmark()
        
        self.running = False
        self.app.update_status("All benchmarks completed!")
        self.app.enable_controls()
        
    def run_digital_root_benchmark(self):
        """Run Digital Root benchmark"""
        # Traditional method
        test_values = list(range(1, 10000))
        
        # Time traditional method
        start_time = time.time()
        for val in test_values:
            result = digital_root(val)
        traditional_time = time.time() - start_time
        
        # Time optimized method
        start_time = time.time()
        for val in test_values:
            result = optimized_digital_root(val)
        optimized_time = time.time() - start_time
        
        # Memory usage estimation
        traditional_memory = sys.getsizeof(test_values) * 2  # Rough estimate
        optimized_memory = sys.getsizeof(test_values)
        
        self.results['digital_root'] = BenchmarkResult(
            "Digital Root Processing",
            traditional_time,
            optimized_time,
            traditional_memory,
            optimized_memory
        )
        
        self.app.update_results()
    
    def run_circular_buffer_benchmark(self):
        """Run Circular Buffer benchmark"""
        # Create buffers
        buffer_size = 1000
        standard_buffer = CircularBuffer(buffer_size)
        palindromic_buffer = PalindromicCircularBuffer(buffer_size)
        
        # Generate test data
        test_data = list(range(buffer_size * 2))
        
        # Time standard buffer
        start_time = time.time()
        for val in test_data:
            standard_buffer.write(val)
            _ = standard_buffer.read()
        traditional_time = time.time() - start_time
        
        # Time palindromic buffer
        start_time = time.time()
        for val in test_data:
            palindromic_buffer.write(val)
            _ = palindromic_buffer.read()
        optimized_time = time.time() - start_time
        
        # Memory usage estimation
        traditional_memory = sys.getsizeof(standard_buffer.buffer) + sys.getsizeof(standard_buffer)
        optimized_memory = sys.getsizeof(palindromic_buffer.buffer) + sys.getsizeof(palindromic_buffer)
        
        self.results['circular_buffer'] = BenchmarkResult(
            "Circular Buffer Performance",
            traditional_time,
            optimized_time,
            traditional_memory,
            optimized_memory
        )
        
        self.app.update_results()
    
    def run_compression_benchmark(self):
        """Run Compression benchmark"""
        # Generate test data
        test_data = [i % 100 for i in range(10000)]
        
        # Time standard compression
        standard_compression = StandardCompression()
        start_time = time.time()
        compressed_data = standard_compression.compress(test_data)
        decompressed_data = standard_compression.decompress(compressed_data)
        traditional_time = time.time() - start_time
        
        # Time tonal compression
        tonal_compression = TonalCompression()
        start_time = time.time()
        compressed_data = tonal_compression.compress(test_data)
        decompressed_data = tonal_compression.decompress(compressed_data)
        optimized_time = time.time() - start_time
        
        # Memory usage estimation
        traditional_memory = sys.getsizeof(standard_compression) + sys.getsizeof(compressed_data)
        optimized_memory = sys.getsizeof(tonal_compression) + sys.getsizeof(compressed_data)
        
        self.results['compression'] = BenchmarkResult(
            "Tonal Compression",
            traditional_time,
            optimized_time,
            traditional_memory,
            optimized_memory
        )
        
        self.app.update_results()

class BenchmarkApp:
    """Main benchmark application GUI"""
    def __init__(self, root):
        self.root = root
        self.root.title("Quantum Framework Benchmark Suite")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # Set up the benchmark worker
        self.worker = BenchmarkWorker(self)
        
        # Configure styles
        self.configure_styles()
        
        # Create UI components
        self.create_header()
        self.create_benchmark_controls()
        self.create_results_view()
        self.create_visualization()
        self.create_status_bar()
        
        # Initialize results dictionary
        self.results_data = {}
        
    def configure_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.configure("Header.TLabel", font=("Helvetica", 16, "bold"))
        style.configure("Subheader.TLabel", font=("Helvetica", 12, "bold"))
        style.configure("Bold.TLabel", font=("Helvetica", 10, "bold"))
        style.configure("Status.TLabel", font=("Helvetica", 10, "italic"))
        
        # Button styles
        style.configure("Primary.TButton", font=("Helvetica", 10, "bold"))
        style.configure("Secondary.TButton", font=("Helvetica", 10))
    
    def create_header(self):
        """Create header section"""
        header_frame = ttk.Frame(self.root, padding=10)
        header_frame.pack(fill=tk.X)
        
        ttk.Label(
            header_frame, 
            text="Quantum Framework Benchmark Suite", 
            style="Header.TLabel"
        ).pack(pady=5)
        
        ttk.Label(
            header_frame,
            text="Validate the computational advantages of our quantum mathematical framework",
            style="Subheader.TLabel"
        ).pack(pady=5)
        
        ttk.Separator(self.root, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10)
    
    def create_benchmark_controls(self):
        """Create benchmark controls section"""
        controls_frame = ttk.LabelFrame(self.root, text="Benchmark Controls", padding=10)
        controls_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Buttons
        button_frame = ttk.Frame(controls_frame)
        button_frame.pack(fill=tk.X, pady=5)
        
        self.run_button = ttk.Button(
            button_frame, 
            text="Run All Benchmarks",
            command=self.run_benchmarks,
            style="Primary.TButton"
        )
        self.run_button.pack(side=tk.LEFT, padx=5)
        
        self.export_button = ttk.Button(
            button_frame,
            text="Export Results",
            command=self.export_results,
            style="Secondary.TButton",
            state=tk.DISABLED
        )
        self.export_button.pack(side=tk.LEFT, padx=5)
        
        # Options frame
        options_frame = ttk.Frame(controls_frame)
        options_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(options_frame, text="Data Size:").pack(side=tk.LEFT, padx=5)
        self.data_size_var = tk.StringVar(value="medium")
        self.data_size_combo = ttk.Combobox(
            options_frame,
            textvariable=self.data_size_var,
            values=["small", "medium", "large", "extra large"],
            state="readonly",
            width=15
        )
        self.data_size_combo.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(options_frame, text="Iterations:").pack(side=tk.LEFT, padx=5)
        self.iterations_var = tk.StringVar(value="3")
        self.iterations_spin = ttk.Spinbox(
            options_frame,
            from_=1,
            to=10,
            textvariable=self.iterations_var,
            width=5
        )
        self.iterations_spin.pack(side=tk.LEFT, padx=5)
    
    def create_results_view(self):
        """Create results view section"""
        results_frame = ttk.LabelFrame(self.root, text="Benchmark Results", padding=10)
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create treeview for results
        columns = ("benchmark", "traditional", "optimized", "speedup", "memory")
        self.results_tree = ttk.Treeview(
            results_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )
        
        # Define headings
        self.results_tree.heading("benchmark", text="Benchmark")
        self.results_tree.heading("traditional", text="Traditional Time (s)")
        self.results_tree.heading("optimized", text="Optimized Time (s)")
        self.results_tree.heading("speedup", text="Speedup Factor")
        self.results_tree.heading("memory", text="Memory Reduction (%)")
        
        # Define columns
        self.results_tree.column("benchmark", width=200, minwidth=150)
        self.results_tree.column("traditional", width=120, minwidth=100)
        self.results_tree.column("optimized", width=120, minwidth=100)
        self.results_tree.column("speedup", width=120, minwidth=100)
        self.results_tree.column("memory", width=150, minwidth=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscroll=scrollbar.set)
        
        # Pack the treeview and scrollbar
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_visualization(self):
        """Create visualization section"""
        viz_frame = ttk.LabelFrame(self.root, text="Visualization", padding=10)
        viz_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Initial plot
        self.update_visualization()
    
    def create_status_bar(self):
        """Create status bar"""
        status_frame = ttk.Frame(self.root, padding=(10, 5))
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_var = tk.StringVar(value="Ready to run benchmarks")
        self.status_label = ttk.Label(
            status_frame,
            textvariable=self.status_var,
            style="Status.TLabel"
        )
        self.status_label.pack(side=tk.LEFT)
    
    def run_benchmarks(self):
        """Run all benchmarks in a separate thread"""
        # Disable controls
        self.disable_controls()
        
        # Start benchmark thread
        thread = threading.Thread(target=self.worker.run_all_benchmarks)
        thread.daemon = True
        thread.start()
    
    def update_results(self):
        """Update results in the treeview"""
        # Clear existing items
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Add new results
        for key, result in self.worker.results.items():
            self.results_tree.insert(
                "",
                tk.END,
                values=(
                    result.name,
                    f"{result.traditional_time:.6f}",
                    f"{result.optimized_time:.6f}",
                    f"{result.traditional_time / result.optimized_time:.2f}x",
                    f"{result.memory_reduction:.1f}%"
                )
            )
        
        # Store results data for export
        self.results_data = self.worker.results
        
        # Update visualization
        self.update_visualization()
        
        # Enable export button if we have results
        if self.worker.results:
            self.export_button.config(state=tk.NORMAL)
    
    def update_visualization(self):
        """Update the visualization with current results"""
        self.ax.clear()
        
        # If we have results, create a bar chart
        if hasattr(self.worker, 'results') and self.worker.results:
            # Prepare data
            benchmarks = []
            traditional = []
            optimized = []
            
            for key, result in self.worker.results.items():
                benchmarks.append(result.name)
                traditional.append(result.traditional_time)
                optimized.append(result.optimized_time)
            
            # Create positions for the bars
            x = np.arange(len(benchmarks))
            width = 0.35
            
            # Create bars
            self.ax.bar(x - width/2, traditional, width, label='Traditional')
            self.ax.bar(x + width/2, optimized, width, label='Optimized')
            
            # Add labels and legend
            self.ax.set_xlabel('Benchmark')
            self.ax.set_ylabel('Time (s)')
            self.ax.set_title('Benchmark Results Comparison')
            self.ax.set_xticks(x)
            self.ax.set_xticklabels(benchmarks, rotation=45, ha='right')
            self.ax.legend()
            
            # Adjust layout
            plt.tight_layout()
        else:
            # No results yet, show a placeholder
            self.ax.text(
                0.5, 0.5, 
                "Run benchmarks to view results", 
                ha='center', va='center', 
                fontsize=12
            )
            self.ax.set_xticks([])
            self.ax.set_yticks([])
        
        # Update the canvas
        self.canvas.draw()
    
    def export_results(self):
        """Export results to a file"""
        if not self.results_data:
            messagebox.showinfo("No Results", "Run benchmarks first to generate results.")
            return
        
        # Ask for a file to save
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Export Benchmark Results"
        )
        
        if not file_path:
            return
        
        try:
            # Prepare data for export
            export_data = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "system_info": {
                    "platform": sys.platform,
                    "python_version": sys.version
                },
                "results": {}
            }
            
            for key, result in self.results_data.items():
                export_data["results"][key] = {
                    "name": result.name,
                    "traditional_time": result.traditional_time,
                    "optimized_time": result.optimized_time,
                    "speedup_factor": result.traditional_time / result.optimized_time,
                    "traditional_memory": result.traditional_memory,
                    "optimized_memory": result.optimized_memory,
                    "memory_reduction_percent": result.memory_reduction
                }
            
            # Write to file
            with open(file_path, "w") as f:
                json.dump(export_data, f, indent=2)
            
            messagebox.showinfo("Export Successful", f"Results exported to {file_path}")
        
        except Exception as e:
            messagebox.showerror("Export Error", f"Error exporting results: {str(e)}")
    
    def update_status(self, message):
        """Update status bar message"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def disable_controls(self):
        """Disable controls during benchmark"""
        self.run_button.config(state=tk.DISABLED)
        self.data_size_combo.config(state=tk.DISABLED)
        self.iterations_spin.config(state=tk.DISABLED)
    
    def enable_controls(self):
        """Enable controls after benchmark"""
        self.run_button.config(state=tk.NORMAL)
        self.data_size_combo.config(state="readonly")
        self.iterations_spin.config(state=tk.NORMAL)

def main():
    """Main function to start the application"""
    root = tk.Tk()
    app = BenchmarkApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()