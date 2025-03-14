import streamlit as st
import streamlit.components.v1 as components
from utils.system_monitor import system_monitor

def render_system_monitor():
    """Render the system monitor window using Bottom"""
    try:
        st.markdown("""
        <style>
        .monitor-window {
            background-color: black;
            border-radius: 5px;
            padding: 10px;
            font-family: monospace;
        }
        .stButton > button {
            width: 100%;
            background-color: #1e1e1e;
            color: #00ff00;
            border: 1px solid #333;
        }
        .stButton > button:hover {
            background-color: #2e2e2e;
            border: 1px solid #00ff00;
        }
        </style>
        """, unsafe_allow_html=True)

        st.sidebar.markdown("### 📊 System Monitor")
        if st.sidebar.button("📈 Open System Monitor", key="open_monitor"):
            with st.sidebar.expander("System Monitor", expanded=True):
                metrics = system_monitor.get_metrics()

                # Create an iframe to display Bottom output
                components.html(
                    f"""
                    <div class="monitor-window">
                        <div style="color: #00ff00;">
                            <pre>
CPU Usage: {metrics.get('cpu_usage', 0):.1f}%
Memory: {metrics.get('memory_used', 0) / 1024 / 1024:.1f}MB / {metrics.get('memory_total', 0) / 1024 / 1024:.1f}MB
Swap: {metrics.get('swap_used', 0) / 1024 / 1024:.1f}MB
Processes: {metrics.get('processes', 0)}
Cache Efficiency: {metrics.get('cache_efficiency', 0):.2f}
Quantum Load: {metrics.get('quantum_load', 0):.2f}
                            </pre>
                        </div>
                        <div style="text-align: center; margin-top: 10px;">
                            <small style="color: #666;">
                                Updates every 2s - Powered by Bottom
                            </small>
                        </div>
                    </div>
                    """,
                    height=200,
                )

    except Exception as e:
        st.error(f"Error rendering system monitor: {str(e)}")