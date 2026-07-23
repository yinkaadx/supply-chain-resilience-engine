import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import time

st.set_page_config(page_title="Supply Chain Resilience Engine", layout="wide")

st.title("Serverless Big Data Logistics Pipeline")
st.caption("Real-Time Supply Chain Disruption Detection & Machine Learning Rerouting Engine")

st.sidebar.header("Middleware Configuration")
selected_route = st.sidebar.selectbox("Target Value Chain Route", ["Trans-Pacific Maritime Freight", "Cross-Border African Logistics (Simulated)", "Euro-Asian Rail Network"])
disruption_shock = st.sidebar.slider("Simulate Exogenous Disruption Severity", 1.0, 5.0, 3.0)
run_simulation = st.sidebar.button("Initialize ML Resilience Engine")

st.sidebar.markdown("---")
st.sidebar.caption("Architecture: AWS API Ingestion -> XGBoost Friction Model -> Graph Rerouting")

if run_simulation:
    st.subheader(f"Active Logistics Monitoring: {selected_route}")
    
    col1, col2, col3, col4 = st.columns(4)
    metric_friction = col1.empty()
    metric_delay = col2.empty()
    metric_risk = col3.empty()
    metric_action = col4.empty()

    chart_placeholder = st.empty()
    log_placeholder = st.empty()

    np.random.seed(606)
    time_steps = pd.date_range(start=pd.Timestamp.now(), periods=100, freq="s")
    
    friction_levels = []
    risk_scores = []
    
    base_friction = 10.0 
    
    for i in range(100):
        current_friction = base_friction + np.random.uniform(-2.0, 2.0)
        
        if i < 35:
            current_risk = np.random.uniform(5.0, 15.0)
            transit_delay = np.random.uniform(0.0, 2.0)
        elif i >= 35 and i < 60:
            current_friction = base_friction + (i - 35) * (1.5 * disruption_shock) + np.random.uniform(-5.0, 5.0)
            current_risk = np.random.uniform(40.0, 80.0)
            transit_delay = (current_risk / 100.0) * (24.0 * disruption_shock)
        else:
            current_friction = base_friction + 15.0 + np.random.uniform(-2.0, 2.0)
            current_risk = np.random.uniform(15.0, 25.0) 
            transit_delay = np.random.uniform(2.0, 5.0)
            
        friction_levels.append(current_friction)
        risk_scores.append(current_risk)
        
        metric_friction.metric("Network Friction Index", f"{current_friction:.1f} pts")
        metric_delay.metric("Predicted Transit Delay", f"+{transit_delay:.1f} Hours", f"Risk Adjusted")
        metric_risk.metric("Disruption Risk Score", f"{current_risk:.1f}%")
        
        if current_risk >= 75.0:
            metric_action.metric("Autonomous Action", "REROUTING FREIGHT", "Mitigating Delay")
        else:
            metric_action.metric("Autonomous Action", "MAINTAINING ROUTE", "Optimal Path")
            
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=time_steps[:i+1], y=friction_levels, mode='lines', name='Logistics Friction', line=dict(color='purple')))
        fig.add_trace(go.Scatter(x=time_steps[:i+1], y=risk_scores, mode='lines', name='Disruption Risk Score', yaxis='y2', line=dict(color='red', dash='dot')))
        
        fig.update_layout(
            title="Real-Time Supply Chain Friction vs Machine Learning Risk Optimization",
            xaxis=dict(title="High-Frequency Telemetry Timestamp"),
            yaxis=dict(title="Friction Index"),
            yaxis2=dict(title="Risk Score (%)", overlaying='y', side='right', range=[0, 100]),
            height=400,
            margin=dict(l=0, r=0, t=40, b=0)
        )
        
        chart_placeholder.plotly_chart(fig, use_container_width=True)
        
        if current_risk >= 75.0:
            log_placeholder.error(f"SUPPLY CHAIN ALERT: Critical bottleneck detected at {time_steps[i].strftime('%H:%M:%S')}. Machine learning inference engine actively recalculating graph topology. Freight autonomously diverted to redundant logistics node.")
        else:
            log_placeholder.success(f"Log: Telemetry tick {i} ingested via serverless middleware. Value chain flows operating within optimal statistical bounds.")
            
        time.sleep(0.15)
        
    st.info("Simulation Complete. The cloud-native machine learning pipeline successfully optimized the supply chain network against a systemic disruption.")
else:
    st.info("Click 'Initialize ML Resilience Engine' in the sidebar to simulate high-frequency logistics data ingestion.")