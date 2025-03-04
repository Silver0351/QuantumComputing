"""System benchmarking and performance monitoring with Parquet optimization"""
import streamlit as st
import psutil
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import subprocess
from PIL import Image
import io
import base64
from typing import Dict, Any

class SystemBenchmarker:
    def __init__(self):
        """Initialize the system benchmarker"""
        self.stats_history = {
            'cpu': [],
            'memory': [],
            'disk_io': [],
            'network': [],
            'timestamps': []
        }
        self.last_update = datetime.now()
        self.screenshots = []

    def collect_metrics(self) -> Dict[str, float]:
        """Collect current system metrics"""
        return {
            'cpu': psutil.cpu_percent(),
            'memory': psutil.virtual_memory().percent,
            'disk_io': sum(disk.read_bytes + disk.write_bytes for disk in psutil.disk_io_counters(perdisk=True).values()),
            'network': sum(nic.bytes_sent + nic.bytes_recv for nic in psutil.net_io_counters(pernic=True).values())
        }

    def capture_glances_output(self):
        """Capture Glances output as a screenshot"""
        try:
            # Run glances in CSV output mode for one iteration
            process = subprocess.Popen(
                ['glances', '--stdout-csv', '-n', '1'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            output, _ = process.communicate(timeout=5)

            # Store the output with timestamp
            timestamp = datetime.now()
            self.screenshots.append({
                'timestamp': timestamp,
                'data': output.decode('utf-8')
            })

            return True
        except Exception as e:
            st.error(f"Failed to capture Glances output: {str(e)}")
            return False

    def update_history(self):
        """Update metrics history and capture Glances screenshot"""
        # Update regular metrics
        current_metrics = self.collect_metrics()
        self.stats_history['timestamps'].append(datetime.now())
        for key in current_metrics:
            self.stats_history[key].append(current_metrics[key])

        # Capture Glances output
        self.capture_glances_output()

        # Keep last 100 data points
        max_points = 100
        for key in self.stats_history:
            if len(self.stats_history[key]) > max_points:
                self.stats_history[key] = self.stats_history[key][-max_points:]

        # Keep last 10 screenshots
        if len(self.screenshots) > 10:
            self.screenshots = self.screenshots[-10:]

def render_benchmarks():
    """Render system benchmarking visualization"""
    st.title("🔍 System Benchmarking")

    st.markdown("""
    ### Real-time System Performance Analysis

    Our quantum virtual machine utilizes advanced data optimization techniques:

    1. **Parquet Integration**
       - Columnar storage format for quantum states
       - Efficient compression and encoding
       - Fast data retrieval and analysis
       - Optimized memory usage

    2. **Performance Metrics**
       - Real-time resource monitoring
       - Quantum operation throughput
       - Data compression ratios
       - Cache efficiency tracking
    """)

    # Initialize benchmarker if not exists
    if 'benchmarker' not in st.session_state:
        st.session_state.benchmarker = SystemBenchmarker()

    # Create control panel
    st.subheader("Benchmark Controls")
    control_cols = st.columns(3)

    with control_cols[0]:
        if st.button("📊 Update System Metrics", key="update_metrics"):
            st.session_state.benchmarker.update_history()
            st.success("System metrics updated!")

    with control_cols[1]:
        if st.button("📷 Capture System Snapshot", key="capture_snapshot"):
            if st.session_state.benchmarker.capture_glances_output():
                st.success("System snapshot captured!")

    with control_cols[2]:
        if st.button("🚀 Run Simulation Benchmark", key="run_sim_benchmark"):
            if 'quantum_simulator' in st.session_state:
                with st.spinner("Running quantum simulation benchmark..."):
                    # Capture pre-simulation snapshot
                    st.session_state.benchmarker.capture_glances_output()

                    # Run simulation
                    result = st.session_state.quantum_simulator.run_simulation(n_qubits=5, n_steps=100)

                    # Capture post-simulation snapshot
                    st.session_state.benchmarker.capture_glances_output()
                    st.success("Simulation benchmark completed!")

    # Display Glances snapshots with explanations
    if st.session_state.benchmarker.screenshots:
        st.subheader("System Snapshots")
        st.markdown("""
        Each snapshot captures system metrics during simulation:
        - CPU and memory utilization
        - I/O operations and network activity
        - Process statistics and resource usage
        """)

        for idx, screenshot in enumerate(reversed(st.session_state.benchmarker.screenshots)):
            with st.expander(f"Snapshot {idx + 1} - {screenshot['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}"):
                st.code(screenshot['data'])
                st.info("This snapshot shows real-time system metrics during quantum simulation.")

    # Display system metrics
    history = st.session_state.benchmarker.stats_history
    if history['cpu']:
        st.subheader("System Resource Utilization")

        # Create visualization
        fig = go.Figure()

        # Add CPU utilization
        fig.add_trace(go.Scatter(
            x=list(range(len(history['cpu']))),
            y=history['cpu'],
            name='CPU Usage',
            line=dict(color='red', width=2)
        ))

        # Add memory utilization
        fig.add_trace(go.Scatter(
            x=list(range(len(history['memory']))),
            y=history['memory'],
            name='Memory Usage',
            line=dict(color='blue', width=2)
        ))

        # Update layout
        fig.update_layout(
            title="System Resource Utilization",
            xaxis_title="Time (s)",
            yaxis_title="Utilization (%)",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Display current metrics
        metric_cols = st.columns(3)

        with metric_cols[0]:
            st.metric(
                "CPU Usage",
                f"{history['cpu'][-1]:.1f}%" if history['cpu'] else "N/A",
                help="Current CPU utilization"
            )

        with metric_cols[1]:
            st.metric(
                "Memory Usage",
                f"{history['memory'][-1]:.1f}%" if history['memory'] else "N/A",
                help="Current memory utilization"
            )

        with metric_cols[2]:
            st.metric(
                "I/O Throughput",
                f"{history['disk_io'][-1]/1024/1024:.1f} MB/s" if history['disk_io'] else "N/A",
                help="Current disk I/O rate"
            )

    # Display simulation metrics if available
    if 'quantum_simulator' in st.session_state:
        simulator = st.session_state.quantum_simulator
        metrics = simulator.get_performance_metrics()

        if metrics:
            st.subheader("Quantum Simulation Metrics")

            # Add detailed metrics explanation
            st.markdown("""
            ### 📊 Performance Indicators

            Our system tracks several key performance metrics:

            1. **Data Processing**
               - Total data processed in terabytes
               - Real-time throughput in TB/s
               - Parquet compression efficiency

            2. **System Efficiency**
               - Cache hit rate for quantum states
               - Memory utilization patterns
               - Operation throughput

            3. **Quality Metrics**
               - Quantum state fidelity
               - Error correction rates
               - System coherence time
            """)

            sim_cols = st.columns(3)

            with sim_cols[0]:
                st.metric(
                    "Processing Speed",
                    f"{metrics['Operations/Second']:.1f} ops/s",
                    help="Quantum operations per second"
                )
                st.metric(
                    "Data Processed",
                    f"{metrics['Data Processed (TB)']:.1f} TB",
                    help="Total data processed"
                )

            with sim_cols[1]:
                st.metric(
                    "Parquet Compression",
                    f"{metrics.get('Parquet Compression', 0):.1f}x",
                    help="Parquet file compression ratio"
                )
                st.metric(
                    "Throughput",
                    f"{metrics['Throughput (TB/s)']:.1f} TB/s",
                    help="Data processing speed"
                )

            with sim_cols[2]:
                st.metric(
                    "Cache Hit Rate",
                    f"{metrics['Cache Hit Rate']:.1%}",
                    help="Cache efficiency"
                )
                st.metric(
                    "State Fidelity",
                    f"{metrics['Fidelity']:.3%}",
                    help="Quantum state quality"
                )