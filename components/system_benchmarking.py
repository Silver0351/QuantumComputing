"""System benchmarking and performance monitoring with Parquet optimization"""
import streamlit as st
import psutil
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import subprocess
from typing import Dict, Any, List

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
        self.metrics_history: List[Dict[str, Any]] = []
        self.last_update = datetime.now()

    def collect_metrics(self) -> Dict[str, float]:
        """Collect current system metrics"""
        return {
            'cpu': psutil.cpu_percent(),
            'memory': psutil.virtual_memory().percent,
            'disk_io': sum(disk.read_bytes + disk.write_bytes for disk in psutil.disk_io_counters(perdisk=True).values()),
            'network': sum(nic.bytes_sent + nic.bytes_recv for nic in psutil.net_io_counters(pernic=True).values())
        }

    def capture_glances_metrics(self) -> Dict[str, Any]:
        """Capture and transcribe Glances metrics"""
        try:
            # Run glances in CSV output mode for one iteration
            process = subprocess.Popen(
                ['glances', '--stdout-csv', '-n', '1'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            output, _ = process.communicate(timeout=5)

            # Parse CSV output
            lines = output.decode('utf-8').strip().split('\n')
            if len(lines) < 2:  # Need header and at least one data row
                return {}

            # Convert to dictionary
            headers = lines[0].split(',')
            values = lines[1].split(',')
            metrics = dict(zip(headers, values))

            # Store processed metrics
            timestamp = datetime.now()
            processed_metrics = {
                'timestamp': timestamp,
                'cpu_percent': float(metrics.get('cpu.user', 0)),
                'memory_percent': float(metrics.get('mem.percent', 0)),
                'disk_read': float(metrics.get('diskio.read_bytes', 0)),
                'disk_write': float(metrics.get('diskio.write_bytes', 0)),
                'network_in': float(metrics.get('network.rx', 0)),
                'network_out': float(metrics.get('network.tx', 0))
            }

            self.metrics_history.append(processed_metrics)
            # Keep last 100 metrics
            if len(self.metrics_history) > 100:
                self.metrics_history = self.metrics_history[-100:]

            return processed_metrics

        except Exception as e:
            st.error(f"Failed to capture Glances metrics: {str(e)}")
            return {}

    def update_history(self):
        """Update metrics history and capture Glances metrics"""
        # Update regular metrics
        current_metrics = self.collect_metrics()
        self.stats_history['timestamps'].append(datetime.now())
        for key in current_metrics:
            self.stats_history[key].append(current_metrics[key])

        # Capture Glances metrics
        self.capture_glances_metrics()

        # Keep last 100 data points
        max_points = 100
        for key in self.stats_history:
            if len(self.stats_history[key]) > max_points:
                self.stats_history[key] = self.stats_history[key][-max_points:]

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
        if st.button("📊 Capture Current Metrics", key="capture_metrics"):
            metrics = st.session_state.benchmarker.capture_glances_metrics()
            if metrics:
                st.success("System metrics captured!")
                with st.expander("View Latest Metrics"):
                    st.json(metrics)

    with control_cols[2]:
        if st.button("🚀 Run Simulation Benchmark", key="run_sim_benchmark"):
            if 'quantum_simulator' in st.session_state:
                with st.spinner("Running quantum simulation benchmark..."):
                    # Capture pre-simulation metrics
                    pre_metrics = st.session_state.benchmarker.capture_glances_metrics()

                    # Run simulation
                    result = st.session_state.quantum_simulator.run_simulation(n_qubits=5, n_steps=100)

                    # Capture post-simulation metrics
                    post_metrics = st.session_state.benchmarker.capture_glances_metrics()

                    st.success("Simulation benchmark completed!")

                    # Show metrics comparison
                    with st.expander("View Simulation Impact"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("#### Pre-Simulation")
                            st.json(pre_metrics)
                        with col2:
                            st.markdown("#### Post-Simulation")
                            st.json(post_metrics)

    # Display metrics history
    if st.session_state.benchmarker.metrics_history:
        st.subheader("System Metrics History")

        # Create temporal plot
        times = [m['timestamp'] for m in st.session_state.benchmarker.metrics_history]
        cpu_values = [m['cpu_percent'] for m in st.session_state.benchmarker.metrics_history]
        memory_values = [m['memory_percent'] for m in st.session_state.benchmarker.metrics_history]

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=times,
            y=cpu_values,
            name='CPU Usage',
            line=dict(color='red', width=2)
        ))

        fig.add_trace(go.Scatter(
            x=times,
            y=memory_values,
            name='Memory Usage',
            line=dict(color='blue', width=2)
        ))

        fig.update_layout(
            title="System Resource Utilization Over Time",
            xaxis_title="Time",
            yaxis_title="Usage (%)",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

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