"""System benchmarking and performance monitoring with transcription timing"""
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
        self.simulation_metrics = None

    def capture_glances_metrics(self, phase: str = None) -> Dict[str, Any]:
        """Capture and transcribe Glances metrics with phase tracking"""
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
                return self._create_default_metrics(phase)

            # Convert to dictionary
            headers = lines[0].split(',')
            values = lines[1].split(',')
            raw_metrics = dict(zip(headers, values))

            # Store processed metrics with phase information
            timestamp = datetime.now()
            processed_metrics = {
                'timestamp': timestamp,
                'phase': phase,
                'cpu_percent': float(raw_metrics.get('cpu.user', '0')),
                'memory_percent': float(raw_metrics.get('mem.percent', '0')),
                'disk_read': float(raw_metrics.get('diskio.read_bytes', '0')),
                'disk_write': float(raw_metrics.get('diskio.write_bytes', '0')),
                'network_in': float(raw_metrics.get('network.rx', '0')),
                'network_out': float(raw_metrics.get('network.tx', '0'))
            }

            self.metrics_history.append(processed_metrics)
            # Keep last 100 metrics
            if len(self.metrics_history) > 100:
                self.metrics_history = self.metrics_history[-100:]

            return processed_metrics

        except Exception as e:
            st.error(f"Failed to capture Glances metrics: {str(e)}")
            return self._create_default_metrics(phase)

    def _create_default_metrics(self, phase: str) -> Dict[str, Any]:
        """Create default metrics structure"""
        return {
            'timestamp': datetime.now(),
            'phase': phase,
            'cpu_percent': 0.0,
            'memory_percent': 0.0,
            'disk_read': 0.0,
            'disk_write': 0.0,
            'network_in': 0.0,
            'network_out': 0.0
        }

    def track_simulation_metrics(self, pre_metrics: Dict[str, Any], post_metrics: Dict[str, Any]):
        """Track simulation-specific metrics"""
        try:
            # Ensure timestamps are datetime objects
            pre_time = pre_metrics['timestamp'] if isinstance(pre_metrics['timestamp'], datetime) else datetime.now()
            post_time = post_metrics['timestamp'] if isinstance(post_metrics['timestamp'], datetime) else datetime.now()

            self.simulation_metrics = {
                'cpu_delta': post_metrics.get('cpu_percent', 0) - pre_metrics.get('cpu_percent', 0),
                'memory_delta': post_metrics.get('memory_percent', 0) - pre_metrics.get('memory_percent', 0),
                'disk_io_delta': (post_metrics.get('disk_write', 0) - pre_metrics.get('disk_write', 0)) + 
                               (post_metrics.get('disk_read', 0) - pre_metrics.get('disk_read', 0)),
                'duration': (post_time - pre_time).total_seconds()
            }
        except Exception as e:
            st.error(f"Error tracking simulation metrics: {str(e)}")
            self.simulation_metrics = {
                'cpu_delta': 0.0,
                'memory_delta': 0.0,
                'disk_io_delta': 0.0,
                'duration': 0.0
            }

    def get_simulation_impact(self) -> Dict[str, float]:
        """Get the impact of last simulation run"""
        return self.simulation_metrics if self.simulation_metrics else {}

def render_benchmarks():
    """Render system benchmarking visualization"""
    st.title("🔍 System Benchmarking")

    st.markdown("""
    ### Real-time System Performance Analysis

    Our quantum virtual machine utilizes advanced data optimization techniques:

    1. **Performance Monitoring**
       - Real-time metric transcription
       - Phase-aware resource tracking
       - Simulation impact analysis
       - System load monitoring

    2. **Simulation Metrics**
       - Pre/Post execution comparison
       - Resource utilization deltas
       - Execution duration tracking
       - Performance optimization insights
    """)

    # Initialize benchmarker if not exists
    if 'benchmarker' not in st.session_state:
        st.session_state.benchmarker = SystemBenchmarker()

    # Create control panel
    st.subheader("Benchmark Controls")
    control_cols = st.columns(3)

    with control_cols[0]:
        if st.button("📊 Update System Metrics", key="update_system_metrics"):
            st.session_state.benchmarker.capture_glances_metrics(phase="manual_update")
            st.success("System metrics updated!")

    with control_cols[1]:
        if st.button("📊 Capture Snapshot", key="capture_snapshot"):
            metrics = st.session_state.benchmarker.capture_glances_metrics(phase="snapshot")
            if metrics:
                st.success("System snapshot captured!")
                with st.expander("View Latest Metrics"):
                    st.json(metrics)

    with control_cols[2]:
        if st.button("🚀 Run Benchmark", key="run_benchmark"):
            if 'quantum_simulator' in st.session_state:
                with st.spinner("Running quantum simulation benchmark..."):
                    # Capture pre-simulation metrics
                    pre_metrics = st.session_state.benchmarker.capture_glances_metrics(phase="pre_simulation")

                    # Run simulation
                    result = st.session_state.quantum_simulator.run_simulation(n_qubits=5, n_steps=100)

                    # Capture post-simulation metrics
                    post_metrics = st.session_state.benchmarker.capture_glances_metrics(phase="post_simulation")

                    # Track simulation impact
                    st.session_state.benchmarker.track_simulation_metrics(pre_metrics, post_metrics)

                    st.success("Simulation benchmark completed!")

                    # Show simulation impact
                    impact = st.session_state.benchmarker.get_simulation_impact()
                    if impact:
                        with st.expander("View Simulation Impact"):
                            impact_cols = st.columns(4)
                            with impact_cols[0]:
                                st.metric("CPU Impact", f"{impact['cpu_delta']:.1f}%")
                            with impact_cols[1]:
                                st.metric("Memory Impact", f"{impact['memory_delta']:.1f}%")
                            with impact_cols[2]:
                                st.metric("I/O Impact", f"{impact['disk_io_delta']/1024/1024:.1f} MB")
                            with impact_cols[3]:
                                st.metric("Duration", f"{impact['duration']:.2f}s")

    # Display metrics history with phase information
    if st.session_state.benchmarker.metrics_history:
        st.subheader("System Metrics History")

        # Filter metrics by phase
        phases = list(set(m['phase'] for m in st.session_state.benchmarker.metrics_history if m.get('phase')))

        # Create phase-specific plots
        for phase in phases:
            phase_metrics = [m for m in st.session_state.benchmarker.metrics_history if m.get('phase') == phase]
            if phase_metrics:
                st.markdown(f"#### {phase.replace('_', ' ').title()} Phase")

                fig = go.Figure()

                times = [m['timestamp'] for m in phase_metrics]
                cpu_values = [m['cpu_percent'] for m in phase_metrics]
                memory_values = [m['memory_percent'] for m in phase_metrics]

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
                    title=f"Resource Utilization - {phase.replace('_', ' ').title()} Phase",
                    xaxis_title="Time",
                    yaxis_title="Usage (%)",
                    height=300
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