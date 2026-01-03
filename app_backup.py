import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="De-Extinction Value Calculator",
    page_icon="🧬",
    layout="wide"
)

# Custom CSS to reduce vertical margins and adjust spacing
st.markdown("""
<style>
    /* Reduce margins in containers */
    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        gap: 0.5rem;
    }
    /* Reduce space between elements */
    .element-container {
        margin-bottom: 0.5rem;
    }
    /* Reduce container padding */
    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 0.75rem !important;
    }
</style>
""", unsafe_allow_html=True)

# Title and introduction
st.title("🧬 De-Extinction Expected Value Framework")
st.markdown("""
This tool calculates the expected value of developing the field of resurrection biology / de-extinction planning.

**The Framework:**
> Value = P(extinction) × P(archives survive) × P(capable restorer exists) × P(restorer chooses to restore) × P(restoration succeeds) × (value of restored humanity) × (marginal impact of field)
""")

# Create tabs for different views
tab_overview, tab_ai, tab_pandemic, tab_asteroid, tab_nuclear, tab_other, tab_comparison, tab_about = st.tabs([
    "📊 Overview",
    "🤖 AI Risk",
    "🦠 Pandemic",
    "☄️ Asteroid/Comet",
    "☢️ Nuclear War",
    "🌍 Other Risks",
    "📈 Comparison",
    "ℹ️ About"
])

# Logarithmic slider helper function with custom formatter
def log_slider(label, min_log, max_log, default_value, help_text, key=None):
    # Convert to log scale: slider works in log space
    default_log = np.log10(default_value * 100)

    # Display label above slider
    st.markdown(f"**{label}**")

    # Create columns: slider takes most space, value display on right
    slider_col, value_col = st.columns([8, 2])

    with slider_col:
        log_value = st.slider(
            label,  # Label for accessibility
            min_value=min_log,
            max_value=max_log,
            value=default_log,
            step=0.01,
            help=help_text,
            key=key,
            label_visibility="collapsed"
        )

    # Calculate the actual percentage
    current_pct = 10**log_value

    # Format: use scientific notation if < 0.01%, otherwise show decimal
    if current_pct < 0.01:
        pct_display = f"{current_pct:.2e}%"
    else:
        pct_display = f"{current_pct:.2f}%"

    # Show percentage to the right of slider, inline with vertical alignment
    with value_col:
        st.write(f"<div style='margin-top: -10px;'><code>{pct_display}</code></div>", unsafe_allow_html=True)

    # Convert back to linear probability
    return current_pct / 100

# Overview tab - Scenario weights and cumulative calculations
with tab_overview:
    st.header("Extinction Scenario Overview")
    st.markdown("Configure the relative probabilities of different extinction scenarios and see the cumulative impact.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Scenario Probabilities (500 years)")
        st.markdown("*These should sum to your total P(extinction). Each scenario has its own detailed tab.*")

        p_ai = log_slider(
            "AI/AGI Risk",
            min_log=-3.0,
            max_log=2.0,
            default_value=0.015,
            help_text="Probability of extinction from misaligned AI systems",
            key="overview_p_ai"
        )

        p_pandemic = log_slider(
            "Engineered Pandemic",
            min_log=-3.0,
            max_log=2.0,
            default_value=0.008,
            help_text="Probability of extinction from bioengineered pathogens",
            key="overview_p_pandemic"
        )

        p_asteroid = log_slider(
            "Asteroid/Comet Impact",
            min_log=-4.0,
            max_log=1.0,
            default_value=0.001,
            help_text="Probability of civilization-ending impact",
            key="overview_p_asteroid"
        )

        p_nuclear = log_slider(
            "Nuclear War",
            min_log=-3.0,
            max_log=2.0,
            default_value=0.004,
            help_text="Probability of extinction from nuclear winter/collapse",
            key="overview_p_nuclear"
        )

        p_other = log_slider(
            "Other Risks (combined)",
            min_log=-3.0,
            max_log=2.0,
            default_value=0.002,
            help_text="Climate change, supervolcano, unknown unknowns, etc.",
            key="overview_p_other"
        )

        total_p_extinction = p_ai + p_pandemic + p_asteroid + p_nuclear + p_other

        st.markdown("### Total Extinction Probability")
        st.metric(
            "P(extinction in 500 years)",
            f"{total_p_extinction * 100:.3f}%",
            help="Sum of all scenario probabilities"
        )

    with col2:
        st.subheader("Relative Breakdown")

        # Create pie chart of scenario contributions
        scenario_data = {
            'Scenario': ['AI/AGI', 'Pandemic', 'Asteroid', 'Nuclear', 'Other'],
            'Probability': [p_ai, p_pandemic, p_asteroid, p_nuclear, p_other],
            'Percentage': [
                p_ai / total_p_extinction * 100 if total_p_extinction > 0 else 0,
                p_pandemic / total_p_extinction * 100 if total_p_extinction > 0 else 0,
                p_asteroid / total_p_extinction * 100 if total_p_extinction > 0 else 0,
                p_nuclear / total_p_extinction * 100 if total_p_extinction > 0 else 0,
                p_other / total_p_extinction * 100 if total_p_extinction > 0 else 0
            ]
        }

        df_scenarios = pd.DataFrame(scenario_data)

        fig_pie = px.pie(
            df_scenarios,
            values='Probability',
            names='Scenario',
            title='Relative Contribution to Total Extinction Risk'
        )
        st.plotly_chart(fig_pie, use_container_width=True)

        # Show table with percentages
        st.markdown("### Scenario Breakdown")
        display_df = df_scenarios[['Scenario', 'Percentage']].copy()
        display_df['Percentage'] = display_df['Percentage'].apply(lambda x: f"{x:.2f}%")
        st.dataframe(display_df, hide_index=True, use_container_width=True)

# AI Risk tab
with tab_ai:
    st.header("🤖 AI Extinction Risk")
    st.markdown("*Configure restoration probabilities specific to AI-caused extinction*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")

        st.markdown("### Restoration Probabilities")
        st.markdown("*Sliders use logarithmic scale for better precision at low probabilities*")

        p_extinction = log_slider(
            "P(human biological extinction in next 500 years)",
            min_log=-2.0,  # 10^-2 = 1%
            max_log=2.0,   # 10^2 = 100%
            default_value=0.03,
            help_text="Lower than headline x-risk because many catastrophes don't involve literal extinction",
            key="p_extinction"
        )

        # Archives survival - grouped in container
        with st.container(border=True):
            st.markdown("### Archive Survival/Quality")
            p_archives = log_slider(
                "BASE scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.40,
                help_text="Baseline: Depends on cause: pandemic/nuclear leaves archives, hostile ASI might destroy them",
                key="p_archives"
            )

            p_archives_field = log_slider(
                "WITH FIELD scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.60,
                help_text="With field development: Better preservation, redundancy, strategic placement of archives",
                key="p_archives_field"
            )

        # Capable agent exists - grouped in container
        with st.container(border=True):
            st.markdown("### Capable Restoring Agent Exists")
            p_capable = log_slider(
                "BASE scenario",
                min_log=-2.0,  # 10^-2 = 1%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.30,
                help_text="Baseline: Over geological timescales something capable probably emerges, but window is narrow",
                key="p_capable"
            )

            p_capable_field = log_slider(
                "WITH FIELD scenario",
                min_log=-2.0,  # 10^-2 = 1%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.40,
                help_text="With field development: Better documentation may help future agents understand restoration is possible/desirable, affecting whether capable agents emerge",
                key="p_capable_field"
            )

        # Restoration attempts - grouped in container
        with st.container(border=True):
            st.markdown("### Restoration Attempt Probability")
            p_attempts = log_slider(
                "BASE scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.35,
                help_text="Baseline: Where negotiation and intent documentation matter most",
                key="p_attempts"
            )

            p_attempts_field = log_slider(
                "WITH FIELD scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.56,
                help_text="With field development: Clearer intent signals, negotiation with future agents, documentation of our desire to be restored",
                key="p_attempts_field"
            )

        # Restoration success - grouped in container
        with st.container(border=True):
            st.markdown("### Restoration Success Probability")
            p_success = log_slider(
                "BASE scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.35,
                help_text="Baseline: Depends on whether technical chain is documented and archives comprehensive",
                key="p_success"
            )

            p_success_field = log_slider(
                "WITH FIELD scenario",
                min_log=-1.0,  # 10^-1 = 10%
                max_log=2.0,   # 10^2 = 100%
                default_value=0.63,
                help_text="With field development: Documented protocols, comprehensive technical archives, validated restoration procedures",
                key="p_success_field"
            )

        st.markdown("### Value Calculations")

        restored_years = st.number_input(
            "Years of restored civilization",
            min_value=1000,
            max_value=10000000,
            value=100000,
            step=10000,
            help="Conservative: 100k years; Optimistic: 1M+ years"
        )

        restored_population = st.number_input(
            "Average population (billions)",
            min_value=0.1,
            max_value=1000.0,
            value=10.0,
            step=0.5,
            help="Future population size"
        )

        value_per_life_year = st.number_input(
            "Value per life-year ($)",
            min_value=100,
            max_value=1000000,
            value=1000,
            step=100,
            help="Standard longtermist VSL approximation"
        )

    with col2:
        st.subheader("Results")

        # Calculate baseline (without field development)
        baseline_prob = p_extinction * p_archives * p_capable * p_attempts * p_success

        # Calculate with field development using the "WITH FIELD" probability values
        improved_prob = p_extinction * p_archives_field * p_capable_field * p_attempts_field * p_success_field

        # Total value
        total_life_years = restored_years * restored_population * 1e9
        baseline_value = baseline_prob * total_life_years * value_per_life_year
        improved_value = improved_prob * total_life_years * value_per_life_year
        marginal_value = improved_value - baseline_value

        # Display metrics
        st.markdown("### Without Field Development (Baseline)")
        st.metric(
            "Overall Success Probability",
            f"{baseline_prob * 100:.6f}%",
            help="Probability that humanity gets restored"
        )
        st.metric(
            "Expected Value",
            f"${baseline_value:.2e}",
            help="Baseline expected value"
        )

        st.markdown("### With Field Development")
        st.metric(
            "Overall Success Probability",
            f"{improved_prob * 100:.6f}%",
            delta=f"{(improved_prob - baseline_prob) * 100:.6f}%",
            help="Improved probability with field development"
        )
        st.metric(
            "Expected Value",
            f"${improved_value:.2e}",
            delta=f"${marginal_value:.2e}",
            help="Expected value with field development"
        )

        st.markdown("### Marginal Impact of Field")
        st.metric(
            "Additional Expected Value",
            f"${marginal_value:.2e}",
            help="The value of developing the field"
        )

        improvement_factor = improved_prob / baseline_prob if baseline_prob > 0 else 0
        st.metric(
            "Probability Improvement",
            f"{improvement_factor:.1f}x",
            help="How much more likely is success with the field?"
        )

        # Breakdown visualization
        st.markdown("### Probability Cascade")

        probs_baseline = [
            p_extinction,
            p_extinction * p_archives,
            p_extinction * p_archives * p_capable,
            p_extinction * p_archives * p_capable * p_attempts,
            baseline_prob
        ]

        probs_improved = [
            p_extinction,
            p_extinction * p_archives_field,
            p_extinction * p_archives_field * p_capable_field,
            p_extinction * p_archives_field * p_capable_field * p_attempts_field,
            improved_prob
        ]

        stages = [
            "Extinction",
            "Archives Survive",
            "Capable Agent Exists",
            "Agent Attempts",
            "Restoration Succeeds"
        ]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=stages,
            y=[p * 100 for p in probs_baseline],
            name="Baseline",
            mode='lines+markers',
            line=dict(color='red', width=2)
        ))
        fig.add_trace(go.Scatter(
            x=stages,
            y=[p * 100 for p in probs_improved],
            name="With Field",
            mode='lines+markers',
            line=dict(color='green', width=2)
        ))
        fig.update_layout(
            title="Cumulative Probability Through Each Stage",
            xaxis_title="Stage",
            yaxis_title="Cumulative Probability (%)",
            yaxis_type="log",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

        # Value interpretation
        st.markdown("### What Does This Mean?")

        if marginal_value < 1e8:
            category = "Low Priority"
            color = "red"
            interpretation = "< $100M: Probably not worth dedicated focus"
        elif marginal_value < 1e10:
            category = "Worth Exploring"
            color = "orange"
            interpretation = "$100M - $10B: Worth serious investigation"
        elif marginal_value < 1e12:
            category = "High Priority"
            color = "yellow"
            interpretation = "$10B - $1T: Strong case for field development"
        else:
            category = "Astronomical Value"
            color = "green"
            interpretation = "> $1T: Among most valuable interventions (if model is correct)"

        st.markdown(f"""
        <div style='padding: 20px; background-color: {color}; border-radius: 10px; opacity: 0.8;'>
            <h3 style='margin: 0;'>{category}</h3>
            <p style='margin: 5px 0 0 0;'>{interpretation}</p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.header("Scenario Comparison")
    st.markdown("Compare different worldviews and assumptions")

    # Predefined scenarios
    scenarios = {
        "Pessimistic": {
            "p_extinction": 0.01,
            "p_archives": 0.20,
            "p_capable": 0.10,
            "p_attempts": 0.20,
            "p_success": 0.20,
            "years": 10000,
            "population": 5.0,
            "marginal_archives": 1.3,
            "marginal_attempts": 1.4,
            "marginal_success": 1.5
        },
        "Moderate": {
            "p_extinction": 0.03,
            "p_archives": 0.40,
            "p_capable": 0.30,
            "p_attempts": 0.35,
            "p_success": 0.35,
            "years": 100000,
            "population": 10.0,
            "marginal_archives": 1.5,
            "marginal_attempts": 1.6,
            "marginal_success": 1.8
        },
        "Optimistic": {
            "p_extinction": 0.10,
            "p_archives": 0.60,
            "p_capable": 0.50,
            "p_attempts": 0.50,
            "p_success": 0.60,
            "years": 1000000,
            "population": 20.0,
            "marginal_archives": 2.0,
            "marginal_attempts": 2.5,
            "marginal_success": 3.0
        },
        "AI-Dominated Future": {
            "p_extinction": 0.05,
            "p_archives": 0.70,
            "p_capable": 0.80,
            "p_attempts": 0.60,
            "p_success": 0.70,
            "years": 500000,
            "population": 15.0,
            "marginal_archives": 1.8,
            "marginal_attempts": 2.0,
            "marginal_success": 2.5
        }
    }

    results = []

    for scenario_name, params in scenarios.items():
        baseline_prob = (params["p_extinction"] * params["p_archives"] *
                        params["p_capable"] * params["p_attempts"] * params["p_success"])

        improved_archives = min(1.0, params["p_archives"] * params["marginal_archives"])
        improved_attempts = min(1.0, params["p_attempts"] * params["marginal_attempts"])
        improved_success = min(1.0, params["p_success"] * params["marginal_success"])

        improved_prob = (params["p_extinction"] * improved_archives *
                        params["p_capable"] * improved_attempts * improved_success)

        total_life_years = params["years"] * params["population"] * 1e9
        marginal_value = (improved_prob - baseline_prob) * total_life_years * value_per_life_year

        results.append({
            "Scenario": scenario_name,
            "Baseline Probability": f"{baseline_prob * 100:.6f}%",
            "Improved Probability": f"{improved_prob * 100:.6f}%",
            "Marginal Value": f"${marginal_value:.2e}",
            "Value (numeric)": marginal_value
        })

    df = pd.DataFrame(results)

    # Display table
    st.dataframe(df[["Scenario", "Baseline Probability", "Improved Probability", "Marginal Value"]],
                 use_container_width=True)

    # Bar chart
    fig = px.bar(
        df,
        x="Scenario",
        y="Value (numeric)",
        title="Marginal Value Across Scenarios",
        labels={"Value (numeric)": "Expected Value ($)"},
        color="Scenario"
    )
    fig.update_layout(yaxis_type="log", height=500)
    st.plotly_chart(fig, use_container_width=True)

    # Key insights
    st.markdown("### Key Insights")
    st.markdown("""
    - **Pessimistic**: Field worth ~$10M-$100M (near-term benefits, narrow scenarios)
    - **Moderate**: Field worth ~$1B-$10B (some scenarios matter, meaningful marginal impact)
    - **Optimistic**: Field worth ~$100B-$1T (higher extinction risk, willing to take astronomical value seriously)
    - **AI-Dominated**: Higher probabilities but depends heavily on AI alignment outcomes
    """)

with tab3:
    st.header("Sensitivity Analysis")
    st.markdown("See which parameters matter most")

    # Choose parameter to vary
    param_to_vary = st.selectbox(
        "Select parameter to analyze",
        [
            "P(extinction)",
            "P(archives survive)",
            "P(capable agent)",
            "P(attempts restoration)",
            "P(restoration succeeds)",
            "Civilization duration",
            "Population size",
            "Marginal impact on archives",
            "Marginal impact on attempts",
            "Marginal impact on success"
        ]
    )

    # Use moderate scenario as baseline
    base = scenarios["Moderate"].copy()

    # Create range for selected parameter
    param_values = np.linspace(0.01, 0.99, 50)
    marginal_values = []

    for val in param_values:
        params = base.copy()

        if param_to_vary == "P(extinction)":
            params["p_extinction"] = val
        elif param_to_vary == "P(archives survive)":
            params["p_archives"] = val
        elif param_to_vary == "P(capable agent)":
            params["p_capable"] = val
        elif param_to_vary == "P(attempts restoration)":
            params["p_attempts"] = val
        elif param_to_vary == "P(restoration succeeds)":
            params["p_success"] = val
        elif param_to_vary == "Civilization duration":
            params["years"] = int(val * 1000000)
        elif param_to_vary == "Population size":
            params["population"] = val * 50
        elif param_to_vary == "Marginal impact on archives":
            params["marginal_archives"] = 1 + val * 4
        elif param_to_vary == "Marginal impact on attempts":
            params["marginal_attempts"] = 1 + val * 4
        elif param_to_vary == "Marginal impact on success":
            params["marginal_success"] = 1 + val * 4

        baseline_prob = (params["p_extinction"] * params["p_archives"] *
                        params["p_capable"] * params["p_attempts"] * params["p_success"])

        improved_archives = min(1.0, params["p_archives"] * params["marginal_archives"])
        improved_attempts = min(1.0, params["p_attempts"] * params["marginal_attempts"])
        improved_success = min(1.0, params["p_success"] * params["marginal_success"])

        improved_prob = (params["p_extinction"] * improved_archives *
                        params["p_capable"] * improved_attempts * improved_success)

        total_life_years = params["years"] * params["population"] * 1e9
        marginal_value = (improved_prob - baseline_prob) * total_life_years * value_per_life_year

        marginal_values.append(marginal_value)

    # Plot
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=param_values * 100,
        y=marginal_values,
        mode='lines',
        line=dict(color='blue', width=3),
        fill='tozeroy'
    ))

    if param_to_vary in ["Civilization duration", "Population size", "Marginal impact on archives",
                         "Marginal impact on attempts", "Marginal impact on success"]:
        if param_to_vary == "Civilization duration":
            xlabel = "Years (% of 1M)"
        elif param_to_vary == "Population size":
            xlabel = "Population (% of 50B)"
        else:
            xlabel = "Marginal Impact Multiplier (% of 5x)"
    else:
        xlabel = f"{param_to_vary} (%)"

    fig.update_layout(
        title=f"Sensitivity to {param_to_vary}",
        xaxis_title=xlabel,
        yaxis_title="Marginal Value ($)",
        yaxis_type="log",
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

    # Multi-parameter tornado chart
    st.markdown("### Tornado Diagram: Impact of ±50% Changes")

    tornado_data = []
    base_params = scenarios["Moderate"].copy()

    # Calculate baseline
    baseline_prob = (base_params["p_extinction"] * base_params["p_archives"] *
                    base_params["p_capable"] * base_params["p_attempts"] * base_params["p_success"])

    improved_archives = min(1.0, base_params["p_archives"] * base_params["marginal_archives"])
    improved_attempts = min(1.0, base_params["p_attempts"] * base_params["marginal_attempts"])
    improved_success = min(1.0, base_params["p_success"] * base_params["marginal_success"])

    improved_prob = (base_params["p_extinction"] * improved_archives *
                    base_params["p_capable"] * improved_attempts * improved_success)

    total_life_years = base_params["years"] * base_params["population"] * 1e9
    base_marginal = (improved_prob - baseline_prob) * total_life_years * value_per_life_year

    # Test each parameter
    for param_name in ["p_extinction", "p_archives", "p_capable", "p_attempts", "p_success",
                       "marginal_archives", "marginal_attempts", "marginal_success"]:
        for direction in [-0.5, 0.5]:
            params = base_params.copy()
            params[param_name] = max(0.01, min(0.99, params[param_name] * (1 + direction)))

            baseline_prob_test = (params["p_extinction"] * params["p_archives"] *
                            params["p_capable"] * params["p_attempts"] * params["p_success"])

            improved_archives_test = min(1.0, params["p_archives"] * params["marginal_archives"])
            improved_attempts_test = min(1.0, params["p_attempts"] * params["marginal_attempts"])
            improved_success_test = min(1.0, params["p_success"] * params["marginal_success"])

            improved_prob_test = (params["p_extinction"] * improved_archives_test *
                            params["p_capable"] * improved_attempts_test * improved_success_test)

            test_marginal = (improved_prob_test - baseline_prob_test) * total_life_years * value_per_life_year

            # Format parameter name for display
            display_name = param_name.replace("p_", "P(").replace("_", " ")
            if "marginal" in param_name:
                display_name = display_name.replace("marginal ", "Marginal: ").title()
            if "P(" in display_name:
                display_name = display_name + ")"

            if direction < 0:
                tornado_data.append({
                    "Parameter": display_name,
                    "Impact": (test_marginal - base_marginal) / base_marginal * 100,
                    "Direction": "Low (-50%)"
                })
            else:
                tornado_data.append({
                    "Parameter": display_name,
                    "Impact": (test_marginal - base_marginal) / base_marginal * 100,
                    "Direction": "High (+50%)"
                })

    tornado_df = pd.DataFrame(tornado_data)

    # Calculate range for each parameter
    ranges = []
    for param in tornado_df["Parameter"].unique():
        param_data = tornado_df[tornado_df["Parameter"] == param]
        low = param_data[param_data["Direction"] == "Low (-50%)"]["Impact"].values[0]
        high = param_data[param_data["Direction"] == "High (+50%)"]["Impact"].values[0]
        ranges.append({
            "Parameter": param,
            "Low": low,
            "High": high,
            "Range": abs(high - low)
        })

    ranges_df = pd.DataFrame(ranges).sort_values("Range", ascending=True)

    fig = go.Figure()

    for _, row in ranges_df.iterrows():
        fig.add_trace(go.Bar(
            name=row["Parameter"],
            y=[row["Parameter"]],
            x=[row["High"] - row["Low"]],
            base=[row["Low"]],
            orientation='h',
            marker=dict(color='steelblue')
        ))

    fig.update_layout(
        title="Sensitivity Tornado Diagram (±50% parameter changes)",
        xaxis_title="% Change in Marginal Value",
        yaxis_title="Parameter",
        showlegend=False,
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.header("About This Framework")

    st.markdown("""
    ## The Expected Value Calculation

    This calculator implements a Bayesian framework for estimating the value of developing resurrection biology as a field.

    ### The Core Formula

    ```
    Value = P(extinction)
          × P(archives survive | extinction)
          × P(capable restorer exists)
          × P(restorer chooses to restore)
          × P(restoration succeeds)
          × (value of restored humanity)
          × (marginal impact of field development)
    ```

    ### Key Assumptions

    1. **Biological extinction only**: Many x-risks (dystopia, value lock-in) don't involve literal extinction

    2. **Archive survivability**: Depends heavily on extinction cause
       - Pandemic/nuclear: High survival
       - Hostile ASI: Low survival
       - Asteroid: Depends on archive placement

    3. **Capable restorer**: Over geological timescales, something capable probably emerges
       - But archives degrade even with best storage
       - Window where both exist might be narrow

    4. **Intent matters**: Negotiation and clear documentation increase restoration probability

    5. **Technical feasibility**: Success depends on comprehensive archived knowledge

    ### What The Field Actually Does

    The field's marginal impact is broken down into three separate components:
    - **Archive survival/quality**: Better preservation, redundancy, strategic placement
    - **Restoration attempt probability**: Clearer intent signals, negotiation with future agents
    - **Technical success**: Documented protocols, comprehensive archives, validated procedures

    Each component can have different multipliers based on how much the field development improves that specific aspect.

    ### Major Uncertainties

    1. **Model uncertainty**: Is this framework even correct?
    2. **AI timelines**: Good AI reduces extinction risk; bad AI may make archives irrelevant
    3. **Replaceability**: If this is worth trillions, why hasn't it emerged spontaneously?
    4. **Astronomical value**: Are we justified in taking 10^15+ life-years seriously?

    ### Reasonable Value Estimates

    - **Pessimistic**: $10M-$100M (narrow scenarios, high AI discount)
    - **Moderate**: $1B-$10B (some scenarios matter, meaningful marginal impact)
    - **Optimistic**: $100B-$1T (higher P(extinction), willing to take longtermism seriously)

    ### Further Reading

    - Longtermist value calculations: [Global Priorities Institute](https://globalprioritiesinstitute.org/)
    - X-risk probabilities: [The Precipice by Toby Ord](https://theprecipice.com/)
    - Information preservation: [Long Now Foundation](https://longnow.org/)
    - Resurrection biology: [De-extinction feasibility studies](https://reviverestore.org/)

    ### Caveats

    This model is **highly speculative**. It's meant to:
    - Clarify the structure of the argument
    - Identify key uncertainties
    - Guide research priorities

    It's **not** meant to:
    - Provide a definitive answer
    - Justify overconfident claims
    - Substitute for deeper analysis

    Use this as a thinking tool, not an oracle.
    """)

    st.markdown("---")
    st.markdown("*Built with Streamlit • Open source • Contributions welcome*")

# Sidebar with quick presets
with st.sidebar:
    st.header("Quick Presets")

    if st.button("🔴 Pessimistic View"):
        st.session_state.preset = "pessimistic"
        st.rerun()

    if st.button("🟡 Moderate View"):
        st.session_state.preset = "moderate"
        st.rerun()

    if st.button("🟢 Optimistic View"):
        st.session_state.preset = "optimistic"
        st.rerun()

    if st.button("🤖 AI-Dominated Future"):
        st.session_state.preset = "ai"
        st.rerun()

    st.markdown("---")

    st.markdown("### Export Results")

    # Create downloadable summary
    if st.button("📥 Download Summary"):
        summary = f"""
        De-Extinction Expected Value Analysis
        =====================================

        Base Probabilities (No Field):
        - P(extinction): {p_extinction:.1%}
        - P(archives survive): {p_archives:.1%}
        - P(capable agent): {p_capable:.1%}
        - P(attempts restoration): {p_attempts:.1%}
        - P(restoration succeeds): {p_success:.1%}

        With Field Development:
        - P(archives survive): {p_archives_field:.1%}
        - P(capable agent): {p_capable_field:.1%}
        - P(attempts restoration): {p_attempts_field:.1%}
        - P(restoration succeeds): {p_success_field:.1%}

        Value Parameters:
        - Civilization duration: {restored_years:,} years
        - Population: {restored_population}B
        - Value per life-year: ${value_per_life_year:,}

        Results:
        - Baseline probability: {baseline_prob:.6%}
        - Improved probability: {improved_prob:.6%}
        - Marginal value: ${marginal_value:.2e}
        - Improvement factor: {improvement_factor:.1f}x

        Generated: {pd.Timestamp.now()}
        """

        st.download_button(
            label="Download as .txt",
            data=summary,
            file_name="de_extinction_analysis.txt",
            mime="text/plain"
        )
