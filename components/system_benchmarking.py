"""System benchmarking and performance monitoring with live streaming"""
import streamlit as st
import psutil
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import subprocess
from typing import Dict, Any, List
import threading
import time
import csv
import io
import logging

# Configure logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.ERROR)  # Adjust logging level as needed
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)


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
        self.streaming = False
        self.stream_thread = None
        self.glances_output = ""
        self.glances_process = None
        self.formatted_output = {}

    def start_streaming(self):
        """Start continuous metrics collection and Glances streaming"""
        self.streaming = True
        self.stream_thread = threading.Thread(target=self._stream_metrics)
        self.stream_thread.daemon = True
        self.stream_thread.start()

        # Start Glances process with enhanced output
        try:
            self.glances_process = subprocess.Popen(
                ['glances', '--stdout-csv', '--time', '1', '--disable-bg'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True,
                bufsize=1
            )
            st.success("Glances monitoring started successfully")
        except Exception as e:
            st.error(f"Failed to start Glances: {str(e)}")

    def stop_streaming(self):
        """Stop continuous metrics collection"""
        self.streaming = False
        if self.stream_thread:
            self.stream_thread.join(timeout=1)

        # Stop Glances process
        if self.glances_process:
            self.glances_process.terminate()
            self.glances_process = None

    def _stream_metrics(self):
        """Continuously collect metrics and update Glances output"""
        retry_count = 0
        max_retries = 3

        while self.streaming:
            try:
                # Collect metrics
                metrics = self.capture_glances_metrics(phase="streaming")
                if metrics:
                    self.metrics_history.append(metrics)
                    if len(self.metrics_history) > 100:
                        self.metrics_history = self.metrics_history[-100:]

                # Update Glances output
                if self.glances_process and self.glances_process.stdout:
                    output = self.glances_process.stdout.readline()
                    if output:
                        self.glances_output = output
                        formatted = self._format_glances_output(output)
                        if formatted:
                            self.formatted_output = formatted
                            retry_count = 0  # Reset retry count on successful read
                    else:
                        retry_count += 1
                        if retry_count >= max_retries:
                            # Restart Glances process
                            self.stop_streaming()
                            self.start_streaming()
                            retry_count = 0

                time.sleep(1)  # Update every second
            except Exception as e:
                st.error(f"Streaming error: {str(e)}")
                retry_count += 1
                if retry_count >= max_retries:
                    break

    def _format_glances_output(self, output: str) -> Dict[str, Any]:
        """Format Glances CSV output into readable sections"""
        try:
            # Parse CSV output
            reader = csv.DictReader(io.StringIO(output))
            data = next(reader)

            # Format into sections
            return {
                'System': {
                    'CPU Usage': f"{float(data.get('cpu.user', 0)):.1f}%",
                    'Memory Used': f"{float(data.get('mem.percent', 0)):.1f}%",
                    'Load Average': data.get('load.min1', 'N/A')
                },
                'Memory': {
                    'Total': f"{float(data.get('mem.total', 0))/1024/1024:.1f} GB",
                    'Used': f"{float(data.get('mem.used', 0))/1024/1024:.1f} GB",
                    'Free': f"{float(data.get('mem.free', 0))/1024/1024:.1f} GB"
                },
                'Disk I/O': {
                    'Read': f"{float(data.get('diskio.read_bytes', 0))/1024/1024:.1f} MB/s",
                    'Write': f"{float(data.get('diskio.write_bytes', 0))/1024/1024:.1f} MB/s"
                },
                'Network': {
                    'Sent': f"{float(data.get('network.tx', 0))/1024/1024:.1f} MB/s",
                    'Received': f"{float(data.get('network.rx', 0))/1024/1024:.1f} MB/s"
                }
            }
        except Exception as e:
            logger.error(f"Error formatting Glances output: {str(e)}")
            return None

    def get_glances_output(self) -> Dict[str, Any]:
        """Get formatted Glances output"""
        return self.formatted_output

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

            return processed_metrics

        except Exception as e:
            st.error(f"Failed to capture Glances metrics: {str(e)}")
            return self._create_default_metrics(phase)

    def _create_default_metrics(self, phase: str = None) -> Dict[str, Any]:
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
        """Track simulation-specific metrics with enhanced error handling"""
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


def create_live_metrics_chart(metrics_history: List[Dict[str, Any]]) -> go.Figure:
    """Create a live-updating metrics chart"""
    fig = go.Figure()

    if not metrics_history:
        return fig

    times = [m['timestamp'] for m in metrics_history]
    cpu_values = [m['cpu_percent'] for m in metrics_history]
    memory_values = [m['memory_percent'] for m in metrics_history]

    # Add CPU trace with enhanced visibility
    fig.add_trace(go.Scatter(
        x=times,
        y=cpu_values,
        name='CPU Usage',
        line=dict(color='red', width=2)
    ))

    # Add Memory trace
    fig.add_trace(go.Scatter(
        x=times,
        y=memory_values,
        name='Memory Usage',
        line=dict(color='blue', width=2)
    ))

    # Update layout with better visibility
    fig.update_layout(
        title="Live System Metrics",
        xaxis_title="Time",
        yaxis_title="Usage (%)",
        height=300,
        yaxis=dict(
            range=[0, 100],  # Fix y-axis range for percentage values
            tickformat='.1f'  # Show one decimal place
        ),
        showlegend=True,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )

    return fig


def render_benchmarks():
    """Render system benchmarking visualization"""
    st.title("🔍 System Benchmarking")

    st.markdown("""
    ### 🎯 Performance Analysis Dashboard

    Our quantum computing platform provides comprehensive performance monitoring through:

    1. **Quantum Processing Pipeline**
       - Advanced quantum state vector operations with real-time optimization
       - Tonal compression algorithm for quantum data reduction
       - Dynamic cache management with state prediction
       - Quantum circuit analysis and error correction

    2. **Resource Management**
       - Memory-efficient quantum state representation
       - Optimized cache system for repeated state computations
       - Advanced I/O bandwidth management for quantum states
       - Distributed quantum operation scheduling

    3. **Data Pipeline Efficiency**
       - Tonal compression achieving up to 1000x data reduction
       - Quantum state serialization with minimal information loss
       - Real-time cache optimization with predictive loading
       - High-throughput quantum data streaming
    """)

    # Initialize benchmarker if not exists
    if 'benchmarker' not in st.session_state:
        st.session_state.benchmarker = SystemBenchmarker()

    # Create control panel
    st.subheader("Benchmark Controls")
    control_cols = st.columns(2)

    with control_cols[0]:
        if not st.session_state.benchmarker.streaming:
            if st.button("▶️ Start Live Stream", key="start_stream"):
                st.session_state.benchmarker.start_streaming()
                st.success("Live metrics streaming started!")
        else:
            if st.button("⏹️ Stop Stream", key="stop_stream"):
                st.session_state.benchmarker.stop_streaming()
                st.info("Metrics streaming stopped.")

    with control_cols[1]:
        if st.button("🚀 Run Benchmark", key="run_benchmark"):
            if 'quantum_simulator' in st.session_state:
                with st.spinner("Running intensive quantum simulation benchmark..."):
                    # Start metrics streaming
                    st.session_state.benchmarker.start_streaming()

                    # Create containers for live updates
                    metrics_container = st.empty()
                    glances_container = st.empty()

                    # Capture pre-simulation metrics
                    pre_metrics = st.session_state.benchmarker.capture_glances_metrics(phase="pre_simulation")

                    try:
                        # Run simulation with increased complexity
                        result = st.session_state.quantum_simulator.run_simulation(
                            n_qubits=8,  # Increased from 5
                            n_steps=500  # Increased from 100
                        )

                        # Display detailed performance metrics
                        metrics = st.session_state.quantum_simulator.get_performance_metrics()
                        st.markdown("### 📊 Simulation Performance")

                        # Create expandable sections for detailed metrics
                        with st.expander("Performance Metrics Details", expanded=True):
                            metric_cols = st.columns([1.2, 1.2, 1])
                            with metric_cols[0]:
                                st.metric(
                                    label="Cache Efficiency",
                                    value=f"{metrics['Cache Hit Rate']:.1%}",
                                    delta=f"+{metrics['Cache Hits']} hits",
                                    help=f"Cache hits: {metrics['Cache Hits']}\nTotal ops: {metrics['Total Operations']}"
                                )
                                st.metric(
                                    label="Processing Speed",
                                    value=f"{metrics['Operations/Second']:.1f} ops/s",
                                    help="Quantum operations per second"
                                )

                            with metric_cols[1]:
                                st.metric(
                                    label="Data Volume",
                                    value=f"{metrics['Data Processed (TB)']:.1f} TB",
                                    help="Total quantum state data processed"
                                )
                                st.metric(
                                    label="Tonal Compression",
                                    value=f"{metrics['Tonal Compression Ratio']:.1f}x",
                                    help="Data reduction using quantum tonal compression"
                                )

                            with metric_cols[2]:
                                st.metric(
                                    label="State Quality",
                                    value=f"{metrics['Fidelity']:.3%}",
                                    help="Quantum state preservation accuracy"
                                )
                                st.metric(
                                    label="Processing Rate",
                                    value=f"{metrics['Throughput (TB/s)']:.1f} TB/s",
                                    help="Data processing speed"
                                )

                        # Add detailed performance analysis
                        st.markdown("""
                        ### 🎯 Performance Analysis

                        Our quantum computing platform demonstrates:

                        1. **Quantum Processing Efficiency**
                           - Cache optimization: {cache_rate:.1%} hit rate ({cache_hits:,} hits)
                           - Processing speed: {ops_per_sec:.1f} operations/second
                           - State fidelity: {fidelity:.3%} accuracy
                           - Tonal compression: {compression:.1f}x reduction

                        2. **Resource Management**
                           - Operations completed: {total_ops:,}
                           - Data processed: {data_processed:.1f} TB
                           - Throughput achieved: {throughput:.1f} TB/s
                           - Memory utilization optimized

                        3. **Tonal Compression Benefits**
                           - Quantum state reduction: {compression:.1f}x
                           - Preserved quantum information integrity
                           - Enhanced storage efficiency
                           - Optimized data transmission
                        """.format(
                            cache_rate=metrics['Cache Hit Rate'],
                            cache_hits=metrics['Cache Hits'],
                            ops_per_sec=metrics['Operations/Second'],
                            fidelity=metrics['Fidelity'],
                            compression=metrics['Tonal Compression Ratio'],
                            total_ops=metrics['Total Operations'],
                            data_processed=metrics['Data Processed (TB)'],
                            throughput=metrics['Throughput (TB/s)']
                        ))

                        # Capture post-simulation metrics
                        post_metrics = st.session_state.benchmarker.capture_glances_metrics(phase="post_simulation")

                        # Track simulation impact
                        st.session_state.benchmarker.track_simulation_metrics(pre_metrics, post_metrics)

                        st.success("Intensive simulation benchmark completed!")
                    finally:
                        # Stop metrics streaming
                        st.session_state.benchmarker.stop_streaming()

    # Display live Glances output if streaming
    if st.session_state.benchmarker.streaming:
        st.subheader("Live System Monitor")

        # Create two columns for metrics
        col1, col2 = st.columns([2, 1])

        with col1:
            # Display live metrics chart
            live_chart = create_live_metrics_chart(st.session_state.benchmarker.metrics_history)
            chart_placeholder = st.empty()
            chart_placeholder.plotly_chart(live_chart, use_container_width=True)

        with col2:
            # Display formatted Glances output
            st.markdown("### 📊 System Resources")
            glances_data = st.session_state.benchmarker.get_glances_output()

            if glances_data:
                # Create a container for live updates
                glances_placeholder = st.empty()

                # Update the container with formatted metrics
                with glances_placeholder.container():
                    for section, metrics in glances_data.items():
                        st.markdown(f"#### {section}")
                        for metric, value in metrics.items():
                            st.metric(
                                label=metric,
                                value=value,
                                help=f"Current {metric.lower()} measurement"
                            )
            else:
                st.info("Initializing system metrics stream...")

    # Display metrics history with phase information
    if st.session_state.benchmarker.metrics_history:
        st.subheader("System Metrics History")

        # Filter metrics by phase
        phases = list(set(m['phase'] for m in st.session_state.benchmarker.metrics_history if m.get('phase')))

        # Create phase-specific plots
        for phase in phases:
            phase_metrics = [m for m in st.session_state.benchmarker.metrics_history if m.get('phase') == phase]
            if phase_metrics:
                st.markdown(f"""
                #### {phase.replace('_', ' ').title()} Phase
                This phase represents:
                - System state during {phase.replace('_', ' ').lower()} operations
                - Resource utilization patterns
                - Performance characteristics
                - Operation efficiency metrics
                """)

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
               - Total data processed shows quantum state transformation volume
               - Real-time throughput indicates processing efficiency
               - Tonal compression demonstrates storage optimization
               - Cache utilization reveals computation efficiency

            2. **System Efficiency**
               - Cache hit rate reflects repeated state computation savings
               - Memory patterns show quantum state storage optimization
               - Operation throughput indicates quantum processing speed
               - Resource utilization tracks system optimization

            3. **Quality Metrics**
               - Quantum state fidelity ensures accurate simulation
               - Error correction maintains computation accuracy
               - System coherence preserves quantum information
               - Performance optimization balances speed and accuracy
            """)

            sim_cols = st.columns(3)

            with sim_cols[0]:
                st.metric(
                    "Processing Speed",
                    f"{metrics['Operations/Second']:.1f} ops/s",
                    help="Number of quantum operations executed per second"
                )
                st.metric(
                    "Data Processed",
                    f"{metrics['Data Processed (TB)']:.1f} TB",
                    help="Total quantum state data processed during simulation"
                )

            with sim_cols[1]:
                st.metric(
                    "Tonal Compression",
                    f"{metrics.get('Tonal Compression Ratio', 0):.1f}x",
                    help="Data compression ratio achieved using tonal compression"
                )
                st.metric(
                    "Throughput",
                    f"{metrics['Throughput (TB/s)']:.1f} TB/s",
                    help="Rate of quantum state data processing"
                )

            with sim_cols[2]:
                st.metric(
                    "Cache Hit Rate",
                    f"{metrics['Cache Hit Rate']:.1%}",
                    help="Percentage of quantum states retrieved from cache"
                )
                st.metric(
                    "State Fidelity",
                    f"{metrics['Fidelity']:.3%}",
                    help="Accuracy of quantum state preservation"
                )