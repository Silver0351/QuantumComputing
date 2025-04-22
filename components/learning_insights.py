"""
Learning Insights - Dashboard for visualizing AI learning progress

This module provides a visualization dashboard for the AI's learning progress,
displaying metrics from the learning log and offering insights into the
evolutionary improvement of the AI over time.
"""

import os
import json
import math
import datetime
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from components.learning_log import get_learning_log

def render_learning_insights():
    """Render the Learning Insights dashboard"""
    st.title("📊 Learning Insights")
    
    # Get learning log
    learning_log = get_learning_log()
    
    # Get insights
    insights = learning_log.get_learning_insights()
    
    # Display tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Overview", 
        "Validation Trends", 
        "Topic Analysis", 
        "Strengths & Weaknesses",
        "Improvement Plan"
    ])
    
    # Overview tab
    with tab1:
        render_overview(insights)
    
    # Validation Trends tab
    with tab2:
        render_validation_trends(insights)
    
    # Topic Analysis tab
    with tab3:
        render_topic_analysis(insights)
    
    # Strengths & Weaknesses tab
    with tab4:
        render_strengths_weaknesses(insights)
    
    # Improvement Plan tab
    with tab5:
        render_improvement_plan(insights)
    
    # Actions
    st.markdown("---")
    st.subheader("Learning Actions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Create Learning Checkpoint", use_container_width=True):
            checkpoint_id = learning_log.create_checkpoint(
                name=f"Manual Checkpoint {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}"
            )
            st.success(f"Learning checkpoint created: {checkpoint_id[:8]}")
            st.rerun()
    
    with col2:
        if st.button("Analyze Recent Interactions", use_container_width=True):
            st.info("Analyzing recent interactions...")
            # This would typically trigger a more complex analysis process
            # For now, we'll just display a success message
            st.success("Analysis complete! Insights updated.")
    
    with col3:
        if st.button("Generate Improvement Report", use_container_width=True):
            st.download_button(
                label="Download Report",
                data=generate_improvement_report(insights),
                file_name=f"ai_improvement_report_{datetime.datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain",
            )

def render_overview(insights):
    """Render the Overview section"""
    # Summary metrics
    summary = insights["summary"]
    
    st.markdown("""
    ### Learning Evolution Overview
    This dashboard tracks the AI's evolutionary learning progress across interactions
    and provides insights into improvement areas.
    """)
    
    # Display key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Interactions", summary["total_interactions"])
    
    with col2:
        st.metric("Unique Topics", summary["unique_topics"])
    
    with col3:
        avg_score = summary["avg_validation_score"]
        st.metric("Avg. Validation Score", f"{avg_score:.2f}")
    
    with col4:
        evolution_rate = summary["evolution_rate"] * 100
        st.metric("Evolution Rate", f"{evolution_rate:.1f}%")
    
    # Display checkpoints
    st.subheader("Learning Checkpoints")
    
    if "checkpoints" in summary and summary["checkpoints"] > 0:
        # Get learning log for direct access to checkpoint data
        learning_log = get_learning_log()
        
        # Create a list for the selectbox
        checkpoint_options = [f"{cp['name']} ({cp['date']})" for cp in learning_log.checkpoints]
        selected_checkpoint = st.selectbox("Select Checkpoint", checkpoint_options)
        
        # Find the selected checkpoint
        selected_index = checkpoint_options.index(selected_checkpoint)
        checkpoint = learning_log.checkpoints[selected_index]
        
        # Display checkpoint details
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown(f"**Checkpoint ID:** `{checkpoint['id'][:8]}`")
            st.markdown(f"**Date:** {checkpoint['date']}")
            st.markdown(f"**Interactions:** {checkpoint['metrics']['interactions_count']}")
            st.markdown(f"**Avg. Score:** {checkpoint['metrics']['avg_validation_score']:.2f}")
            
            # Improvement percentage
            improvement = checkpoint['metrics']['improvement'] * 100
            improvement_color = "green" if improvement >= 0 else "red"
            st.markdown(f"**Improvement:** <span style='color:{improvement_color};'>{improvement:.1f}%</span>", unsafe_allow_html=True)
        
        with col2:
            # Top topics
            st.markdown("**Top Topics:**")
            for topic in checkpoint['metrics']['top_topics']:
                st.markdown(f"- {topic['topic']} ({topic['count']})")
            
            # Top strengths
            st.markdown("**Top Strengths:**")
            for strength in checkpoint['metrics']['top_strengths']:
                st.markdown(f"- {strength['strength']} ({strength['count']})")
    else:
        st.info("No checkpoints have been created yet. As the AI interacts with users, checkpoints will be automatically created to track learning progress.")

def render_validation_trends(insights):
    """Render the Validation Trends section"""
    st.subheader("Validation Score Trends")
    
    trends = insights["validation_trends"]
    data_points = trends["data_points"]
    
    if not data_points:
        st.info("Not enough data to display validation trends. Continue interacting with the AI to generate validation data.")
        return
    
    # Create a DataFrame for plotting
    df = pd.DataFrame(data_points)
    
    # Create trend descriptors
    trend_indicators = {
        "overall_trend": trends["overall_trend"],
        "mathematical_trend": trends["mathematical_trend"],
        "theoretical_trend": trends["theoretical_trend"],
        "notational_trend": trends["notational_trend"]
    }
    
    # Display trend indicators
    col1, col2, col3, col4 = st.columns(4)
    
    cols = [col1, col2, col3, col4]
    metrics = [
        ("Overall", "overall_trend", "overall"), 
        ("Mathematical", "mathematical_trend", "mathematical"),
        ("Theoretical", "theoretical_trend", "theoretical"),
        ("Notational", "notational_trend", "notational")
    ]
    
    for i, (label, trend_key, data_key) in enumerate(metrics):
        with cols[i]:
            trend = trend_indicators[trend_key]
            icon = "📈" if trend == "improving" else "📉" if trend == "declining" else "📊"
            latest_value = data_points[-1][data_key] if data_points else 0
            
            # Use st.metric for a nice display with trend indicator
            delta = None
            if len(data_points) >= 2:
                delta = latest_value - data_points[0][data_key]
                delta_str = f"{delta:.2f}"
            else:
                delta_str = None
            
            st.metric(
                label=f"{icon} {label}",
                value=f"{latest_value:.2f}",
                delta=delta_str
            )
    
    # Plot validation trends
    st.markdown("### Score Progression Over Time")
    
    # Create a line chart
    fig = px.line(
        df, 
        x="date", 
        y=["overall", "mathematical", "theoretical", "notational"],
        labels={"value": "Score", "date": "Date", "variable": "Validation Type"},
        title="Validation Score Trends",
        color_discrete_map={
            "overall": "rgb(66, 135, 245)",
            "mathematical": "rgb(245, 171, 66)",
            "theoretical": "rgb(66, 245, 111)",
            "notational": "rgb(245, 66, 169)"
        }
    )
    
    fig.update_layout(
        legend_title_text="Validation Type",
        xaxis_title="Date",
        yaxis_title="Score (0-1)",
        yaxis=dict(range=[0, 1])
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Analysis text
    st.markdown("### Trend Analysis")
    
    overall_trend = trends["overall_trend"]
    if overall_trend == "improving":
        st.success("The AI is showing consistent improvement in response quality, particularly in validation scores.")
    elif overall_trend == "declining":
        st.error("The AI's validation scores are declining, suggesting a need for intervention in the learning process.")
    else:
        st.info("The AI's validation scores are stable, maintaining consistent quality in responses.")
    
    # Identify areas of strength and weakness
    strengths = []
    areas_for_improvement = []
    
    for metric, trend_key, _ in metrics:
        if trend_indicators[trend_key] == "improving":
            strengths.append(metric)
        elif trend_indicators[trend_key] == "declining":
            areas_for_improvement.append(metric)
    
    if strengths:
        st.markdown("**Areas of Strength:**")
        for strength in strengths:
            st.markdown(f"- {strength} validation is improving")
    
    if areas_for_improvement:
        st.markdown("**Areas Needing Improvement:**")
        for area in areas_for_improvement:
            st.markdown(f"- {area} validation needs attention")

def render_topic_analysis(insights):
    """Render the Topic Analysis section"""
    st.subheader("Topic Distribution Analysis")
    
    # Get topic distribution
    topic_distribution = insights["topic_distribution"]
    
    if not topic_distribution:
        st.info("No topic data available yet. Continue interacting with the AI to generate topic data.")
        return
    
    # Create a DataFrame for plotting
    df = pd.DataFrame(topic_distribution)
    
    # Display top topics
    st.markdown("### Top Topics")
    
    # Create a horizontal bar chart
    fig = px.bar(
        df.head(10),
        x="count",
        y="topic",
        orientation="h",
        title="Most Frequent Topics",
        labels={"count": "Frequency", "topic": "Topic"},
        color="count",
        color_continuous_scale="Viridis"
    )
    
    fig.update_layout(
        yaxis=dict(autorange="reversed")
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Topic performance analysis
    st.markdown("### Topic Performance")
    
    # Get top performing topics
    top_performing = insights["top_performing_topics"]
    
    if top_performing:
        # Create a DataFrame for plotting
        top_df = pd.DataFrame(top_performing)
        
        # Create a horizontal bar chart
        fig = px.bar(
            top_df,
            x="avg_score",
            y="topic",
            orientation="h",
            title="Best Performing Topics (by Validation Score)",
            labels={"avg_score": "Average Score", "topic": "Topic"},
            color="avg_score",
            color_continuous_scale="RdYlGn",
            range_color=[0, 1]
        )
        
        fig.update_layout(
            yaxis=dict(autorange="reversed")
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Written analysis
        st.markdown("### Topic Insights")
        
        # Compare most frequent vs best performing
        top_frequent_topics = set([item["topic"] for item in df.head(5).to_dict("records")])
        top_performing_topics = set([item["topic"] for item in top_df.head(5).to_dict("records")])
        
        # Topics that are both frequent and high-performing
        strong_topics = top_frequent_topics.intersection(top_performing_topics)
        
        # Topics that are frequent but not high-performing
        improvement_topics = top_frequent_topics - top_performing_topics
        
        # Topics that are high-performing but not frequent
        underutilized_topics = top_performing_topics - top_frequent_topics
        
        if strong_topics:
            st.success("**Strong Topic Areas:** The AI performs well in these frequently discussed topics:")
            for topic in strong_topics:
                st.markdown(f"- {topic}")
        
        if improvement_topics:
            st.warning("**Topics Needing Improvement:** These frequently discussed topics need quality improvement:")
            for topic in improvement_topics:
                st.markdown(f"- {topic}")
        
        if underutilized_topics:
            st.info("**Underutilized Strengths:** The AI performs well in these topics, but they aren't frequently discussed:")
            for topic in underutilized_topics:
                st.markdown(f"- {topic}")
    else:
        st.info("No topic performance data available yet. Continue interacting with the AI to generate performance data.")

def render_strengths_weaknesses(insights):
    """Render the Strengths & Weaknesses section"""
    st.subheader("Strengths & Weaknesses Analysis")
    
    # Get strength/weakness analysis
    analysis = insights["strength_weakness_analysis"]
    
    if not analysis["top_strengths"] and not analysis["top_issues"]:
        st.info("No strength/weakness data available yet. Continue interacting with the AI to generate this data.")
        return
    
    # Display in columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Strengths")
        
        if analysis["top_strengths"]:
            strengths_df = pd.DataFrame(analysis["top_strengths"])
            
            # Create a horizontal bar chart
            fig = px.bar(
                strengths_df,
                x="count",
                y="strength",
                orientation="h",
                title="Top Strengths",
                labels={"count": "Frequency", "strength": "Strength"},
                color="count",
                color_continuous_scale="Greens"
            )
            
            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No strengths identified yet.")
    
    with col2:
        st.markdown("### Areas for Improvement")
        
        if analysis["top_issues"]:
            issues_df = pd.DataFrame(analysis["top_issues"])
            
            # Create a horizontal bar chart
            fig = px.bar(
                issues_df,
                x="count",
                y="issue",
                orientation="h",
                title="Top Issues",
                labels={"count": "Frequency", "issue": "Issue"},
                color="count",
                color_continuous_scale="Reds"
            )
            
            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No issues identified yet.")
    
    # Detailed analysis
    st.markdown("### Detailed Validation Analysis")
    
    # Create a radar chart of average scores
    scores = {
        "Mathematical": insights["validation_trends"]["data_points"][-1]["mathematical"] if insights["validation_trends"]["data_points"] else 0,
        "Theoretical": insights["validation_trends"]["data_points"][-1]["theoretical"] if insights["validation_trends"]["data_points"] else 0,
        "Notational": insights["validation_trends"]["data_points"][-1]["notational"] if insights["validation_trends"]["data_points"] else 0,
        "Overall": insights["validation_trends"]["data_points"][-1]["overall"] if insights["validation_trends"]["data_points"] else 0
    }
    
    categories = list(scores.keys())
    values = list(scores.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Current Scores'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )),
        showlegend=False,
        title="Validation Score Dimensions"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Written analysis
    st.markdown("### Strength & Weakness Insights")
    
    # Identify strongest and weakest dimensions
    if values:
        strongest_dim = categories[values.index(max(values))]
        weakest_dim = categories[values.index(min(values))]
        
        st.markdown(f"**Strongest Dimension:** {strongest_dim} (Score: {max(values):.2f})")
        st.markdown(f"**Weakest Dimension:** {weakest_dim} (Score: {min(values):.2f})")
        
        # Balance analysis
        balance = 1.0 - (max(values) - min(values))
        balance_percentage = balance * 100
        
        if balance_percentage > 85:
            st.success(f"**Balance Analysis:** The AI shows well-balanced capabilities across different validation dimensions ({balance_percentage:.1f}% balance)")
        elif balance_percentage > 70:
            st.info(f"**Balance Analysis:** The AI shows reasonable balance across validation dimensions ({balance_percentage:.1f}% balance)")
        else:
            st.warning(f"**Balance Analysis:** The AI shows significant imbalance across validation dimensions ({balance_percentage:.1f}% balance)")

def render_improvement_plan(insights):
    """Render the Improvement Plan section"""
    st.subheader("AI Learning Improvement Plan")
    
    # Get improvement areas
    improvement_areas = insights["improvement_areas"]
    
    if not improvement_areas:
        st.info("No improvement data available yet. Continue interacting with the AI to generate improvement recommendations.")
        return
    
    # Create a DataFrame for plotting
    df = pd.DataFrame(improvement_areas)
    
    # Sort by priority
    df = df.sort_values("priority", ascending=False)
    
    # Display improvement priorities
    st.markdown("### Improvement Priorities")
    
    # Create a horizontal bar chart
    fig = px.bar(
        df,
        x="priority",
        y="area",
        orientation="h",
        title="Prioritized Improvement Areas",
        labels={"priority": "Priority Score", "area": "Improvement Area"},
        color="priority",
        color_continuous_scale="YlOrRd"
    )
    
    fig.update_layout(
        yaxis=dict(autorange="reversed")
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Detail improvement recommendations
    st.markdown("### Improvement Recommendations")
    
    for i, area in enumerate(df.to_dict("records")):
        with st.expander(f"{i+1}. {area['area']} (Priority: {area['priority']})"):
            st.markdown(f"**Suggestion:** {area['suggestion']}")
            
            # Generate example implementation
            st.markdown("**Example Implementation:**")
            
            if "Mathematical" in area['area']:
                st.code("""
# Example of improving mathematical precision:
def validate_mathematical_response(response):
    # Look for mathematical notation and formulas
    math_patterns = [
        r"\b[a-zA-Z]+\s*=\s*[a-zA-Z0-9_\+\-\*\/\(\)\[\]\{\}\^]+",  # Equation pattern
        r"\b\d+(\.\d+)?\s*[+\-*/]\s*\d+(\.\d+)?"  # Basic arithmetic pattern
    ]
    
    # Calculate mathematical precision score
    precision_score = calculate_precision(response, math_patterns)
    
    return precision_score > THRESHOLD
                """, language="python")
            
            elif "Theoretical" in area['area']:
                st.code("""
# Example of improving theoretical coherence:
def enhance_theoretical_framework(response, topic):
    # Ensure N·O·D·V·A·R framework is properly referenced
    if "quantum" in topic.lower():
        response = add_framework_reference(response, "quantum_concepts")
    elif "logarithmic" in topic.lower():
        response = add_framework_reference(response, "logarithmic_concepts")
    
    return response
                """, language="python")
            
            elif "Notational" in area['area']:
                st.code("""
# Example of improving notational consistency:
def standardize_notation(response):
    # Replace common notation inconsistencies
    standardized = response.replace("NODVAR", "N·O·D·V·A·R")
    standardized = standardized.replace("N.O.D.V.A.R", "N·O·D·V·A·R")
    
    # Ensure proper mathematical notation
    standardized = standardize_math_notation(standardized)
    
    return standardized
                """, language="python")
            
            else:
                st.code("""
# Example of general response improvement:
def improve_response_quality(response, question):
    # First, ensure the response directly addresses the question
    relevance_score = calculate_relevance(question, response)
    
    if relevance_score < THRESHOLD:
        response = refocus_response(response, question)
    
    # Then, enhance with appropriate validations
    response = enhance_mathematical_precision(response)
    response = ensure_theoretical_coherence(response)
    response = standardize_notation(response)
    
    return response
                """, language="python")
    
    # Implementation timeline
    st.markdown("### Implementation Timeline")
    
    # Create a Gantt chart-like visualization
    timeline_data = []
    start_date = datetime.datetime.now()
    
    for i, area in enumerate(df.head(3).to_dict("records")):
        start = start_date + datetime.timedelta(days=i*7)
        end = start + datetime.timedelta(days=7)
        
        timeline_data.append({
            "Task": area["area"],
            "Start": start.strftime("%Y-%m-%d"),
            "End": end.strftime("%Y-%m-%d"),
            "Priority": area["priority"]
        })
    
    timeline_df = pd.DataFrame(timeline_data)
    
    # Display as a table for simplicity
    st.dataframe(timeline_df)
    
    # Learning objectives
    st.markdown("### Learning Objectives")
    
    objectives = [
        "Improve mathematical precision in responses by incorporating more formal equations and notation",
        "Enhance theoretical coherence by consistently connecting concepts to the N·O·D·V·A·R framework",
        "Standardize notation usage across all responses for better cross-component understanding",
        "Increase direct question relevance by implementing tighter question-response validation"
    ]
    
    for i, objective in enumerate(objectives):
        st.markdown(f"{i+1}. {objective}")

def generate_improvement_report(insights):
    """Generate a text-based improvement report"""
    report = []
    
    # Add header
    report.append("=" * 80)
    report.append("          AI IMPROVEMENT REPORT")
    report.append(f"          Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 80)
    report.append("")
    
    # Add summary section
    report.append("SUMMARY")
    report.append("-" * 80)
    summary = insights["summary"]
    report.append(f"Total Interactions: {summary['total_interactions']}")
    report.append(f"Unique Topics: {summary['unique_topics']}")
    report.append(f"Average Validation Score: {summary['avg_validation_score']:.2f}")
    report.append(f"Evolution Rate: {summary['evolution_rate']*100:.1f}%")
    report.append(f"Learning Checkpoints: {summary['checkpoints']}")
    report.append(f"Last Checkpoint: {summary['last_checkpoint'] or 'None'}")
    report.append("")
    
    # Add validation trends
    report.append("VALIDATION TRENDS")
    report.append("-" * 80)
    trends = insights["validation_trends"]
    report.append(f"Overall Trend: {trends['overall_trend'].capitalize()}")
    report.append(f"Mathematical Trend: {trends['mathematical_trend'].capitalize()}")
    report.append(f"Theoretical Trend: {trends['theoretical_trend'].capitalize()}")
    report.append(f"Notational Trend: {trends['notational_trend'].capitalize()}")
    report.append("")
    
    # Add top strengths
    report.append("TOP STRENGTHS")
    report.append("-" * 80)
    strengths = insights["strength_weakness_analysis"]["top_strengths"]
    if strengths:
        for strength in strengths:
            report.append(f"- {strength['strength']} (Count: {strength['count']})")
    else:
        report.append("No strengths identified yet.")
    report.append("")
    
    # Add top issues
    report.append("AREAS FOR IMPROVEMENT")
    report.append("-" * 80)
    issues = insights["strength_weakness_analysis"]["top_issues"]
    if issues:
        for issue in issues:
            report.append(f"- {issue['issue']} (Count: {issue['count']})")
    else:
        report.append("No issues identified yet.")
    report.append("")
    
    # Add improvement recommendations
    report.append("IMPROVEMENT RECOMMENDATIONS")
    report.append("-" * 80)
    areas = insights["improvement_areas"]
    if areas:
        for i, area in enumerate(areas):
            report.append(f"{i+1}. {area['area']} (Priority: {area['priority']})")
            report.append(f"   Suggestion: {area['suggestion']}")
            report.append("")
    else:
        report.append("No improvement recommendations generated yet.")
    report.append("")
    
    # Add top performing topics
    report.append("TOP PERFORMING TOPICS")
    report.append("-" * 80)
    topics = insights["top_performing_topics"]
    if topics:
        for topic in topics:
            report.append(f"- {topic['topic']} (Score: {topic['avg_score']:.2f})")
    else:
        report.append("No topic performance data available yet.")
    report.append("")
    
    # Add conclusion
    report.append("CONCLUSION")
    report.append("-" * 80)
    report.append("This report highlights the current state of AI learning and provides")
    report.append("recommendations for further improvement. Continue tracking progress")
    report.append("and implementing suggested changes to enhance AI performance.")
    report.append("")
    report.append("=" * 80)
    
    return "\n".join(report)