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
This tool calculates the expected value of developing the field of resurrection biology / de-extinction planning across multiple extinction scenarios.

**The Framework:**
> Value = P(extinction) × P(archives survive) × P(capable restorer exists) × P(restorer chooses to restore) × P(restoration succeeds) × (value of restored humanity)
""")

# Sidebar for value calculations
with st.sidebar:
    st.header("Value Parameters")
    st.markdown("*These affect the bottom-line expected value calculation*")

    restored_years = st.number_input(
        "Years of restored civilization",
        min_value=1000,
        max_value=10000000,
        value=100000,
        step=10000,
        key="sidebar_years"
    )

    restored_population = st.number_input(
        "Average population (billions)",
        min_value=0.1,
        max_value=1000.0,
        value=10.0,
        step=0.5,
        key="sidebar_pop"
    )

    value_per_life_year = st.number_input(
        "Value per life-year ($)",
        min_value=100,
        max_value=1000000,
        value=1000,
        step=100,
        key="sidebar_value"
    )

# Logarithmic slider helper function
def log_slider(label, min_log, max_log, default_value, help_text, key=None):
    default_log = np.log10(default_value * 100)
    st.markdown(f"**{label}**")
    slider_col, value_col = st.columns([8, 2])

    with slider_col:
        log_value = st.slider(
            label,
            min_value=min_log,
            max_value=max_log,
            value=default_log,
            step=0.01,
            help=help_text,
            key=key,
            label_visibility="collapsed"
        )

    current_pct = 10**log_value
    pct_display = f"{current_pct:.2e}%" if current_pct < 0.01 else f"{current_pct:.2f}%"

    with value_col:
        st.write(f"<div style='margin-top: -10px;'><code>{pct_display}</code></div>", unsafe_allow_html=True)

    return current_pct / 100

# Helper function to create scenario-specific probability inputs
def scenario_probability_inputs(scenario_name, key_prefix):
    """Create the probability chain inputs for a specific scenario"""

    # Default values vary by scenario
    defaults = {
        'ai': {'archives': 0.20, 'archives_field': 0.40, 'capable': 0.25, 'capable_field': 0.35,
               'attempts': 0.25, 'attempts_field': 0.45, 'success': 0.30, 'success_field': 0.55},
        'pandemic': {'archives': 0.65, 'archives_field': 0.80, 'capable': 0.35, 'capable_field': 0.45,
                     'attempts': 0.40, 'attempts_field': 0.60, 'success': 0.40, 'success_field': 0.65},
        'asteroid': {'archives': 0.45, 'archives_field': 0.65, 'capable': 0.30, 'capable_field': 0.40,
                     'attempts': 0.35, 'attempts_field': 0.55, 'success': 0.35, 'success_field': 0.60},
        'nuclear': {'archives': 0.50, 'archives_field': 0.70, 'capable': 0.30, 'capable_field': 0.40,
                    'attempts': 0.35, 'attempts_field': 0.55, 'success': 0.35, 'success_field': 0.60},
        'other': {'archives': 0.40, 'archives_field': 0.60, 'capable': 0.30, 'capable_field': 0.40,
                  'attempts': 0.35, 'attempts_field': 0.56, 'success': 0.35, 'success_field': 0.63}
    }

    d = defaults.get(key_prefix, defaults['other'])

    with st.container(border=True):
        st.markdown("### Archive Survival/Quality")
        p_archives = log_slider(
            "BASE scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['archives'],
            help_text=f"Baseline archive survival for {scenario_name}",
            key=f"{key_prefix}_p_archives"
        )
        p_archives_field = log_slider(
            "WITH FIELD scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['archives_field'],
            help_text="With field development: Better preservation, redundancy, strategic placement",
            key=f"{key_prefix}_p_archives_field"
        )

    with st.container(border=True):
        st.markdown("### Capable Restoring Agent Exists")
        p_capable = log_slider(
            "BASE scenario",
            min_log=-2.0, max_log=2.0,
            default_value=d['capable'],
            help_text=f"Baseline probability capable agent emerges after {scenario_name}",
            key=f"{key_prefix}_p_capable"
        )
        p_capable_field = log_slider(
            "WITH FIELD scenario",
            min_log=-2.0, max_log=2.0,
            default_value=d['capable_field'],
            help_text="With field: Better documentation helps future agents understand restoration",
            key=f"{key_prefix}_p_capable_field"
        )

    with st.container(border=True):
        st.markdown("### Restoration Attempt Probability")
        p_attempts = log_slider(
            "BASE scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['attempts'],
            help_text="Baseline: Will they choose to restore us?",
            key=f"{key_prefix}_p_attempts"
        )
        p_attempts_field = log_slider(
            "WITH FIELD scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['attempts_field'],
            help_text="With field: Clearer intent signals, negotiation documentation",
            key=f"{key_prefix}_p_attempts_field"
        )

    with st.container(border=True):
        st.markdown("### Restoration Success Probability")
        p_success = log_slider(
            "BASE scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['success'],
            help_text="Baseline: Can they actually succeed?",
            key=f"{key_prefix}_p_success"
        )
        p_success_field = log_slider(
            "WITH FIELD scenario",
            min_log=-1.0, max_log=2.0,
            default_value=d['success_field'],
            help_text="With field: Documented protocols, validated procedures",
            key=f"{key_prefix}_p_success_field"
        )

    return (p_archives, p_archives_field, p_capable, p_capable_field,
            p_attempts, p_attempts_field, p_success, p_success_field)

# Create tabs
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

# Overview tab
with tab_overview:
    st.header("Extinction Scenario Overview")
    st.markdown("Configure the relative probabilities of different extinction scenarios and see cumulative expected value.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Scenario Probabilities (500 years)")
        st.markdown("*Each scenario has its own detailed restoration probability tab.*")

        p_ai = log_slider(
            "AI/AGI Risk",
            min_log=-3.0, max_log=2.0,
            default_value=0.015,
            help_text="Extinction from misaligned AI systems",
            key="overview_p_ai"
        )

        p_pandemic = log_slider(
            "Engineered Pandemic",
            min_log=-3.0, max_log=2.0,
            default_value=0.008,
            help_text="Extinction from bioengineered pathogens",
            key="overview_p_pandemic"
        )

        p_asteroid = log_slider(
            "Asteroid/Comet Impact",
            min_log=-4.0, max_log=1.0,
            default_value=0.001,
            help_text="Civilization-ending impact",
            key="overview_p_asteroid"
        )

        p_nuclear = log_slider(
            "Nuclear War",
            min_log=-3.0, max_log=2.0,
            default_value=0.004,
            help_text="Extinction from nuclear winter/collapse",
            key="overview_p_nuclear"
        )

        p_other = log_slider(
            "Other Risks (combined)",
            min_log=-3.0, max_log=2.0,
            default_value=0.002,
            help_text="Climate, supervolcano, unknown unknowns, etc.",
            key="overview_p_other"
        )

        total_p_extinction = p_ai + p_pandemic + p_asteroid + p_nuclear + p_other

        st.markdown("### Total Extinction Risk")
        st.metric(
            "P(extinction in 500 years)",
            f"{total_p_extinction * 100:.3f}%",
            help="Sum of all scenario probabilities"
        )

    with col2:
        st.subheader("Relative Breakdown")

        scenario_data = pd.DataFrame({
            'Scenario': ['AI/AGI', 'Pandemic', 'Asteroid', 'Nuclear', 'Other'],
            'Probability': [p_ai, p_pandemic, p_asteroid, p_nuclear, p_other]
        })
        scenario_data['Percentage'] = (scenario_data['Probability'] / total_p_extinction * 100) if total_p_extinction > 0 else 0

        fig_pie = px.pie(
            scenario_data,
            values='Probability',
            names='Scenario',
            title='Contribution to Total Extinction Risk',
            hole=0.3
        )
        st.plotly_chart(fig_pie, width='stretch')

        st.markdown("### Scenario Breakdown Table")
        display_df = scenario_data[['Scenario', 'Percentage']].copy()
        display_df['Percentage'] = display_df['Percentage'].apply(lambda x: f"{x:.2f}%")
        st.dataframe(display_df, hide_index=True, width='stretch')

# AI Risk tab
with tab_ai:
    st.header("🤖 AI Extinction Risk")
    st.markdown("*Configure restoration probabilities specific to AI-caused extinction. AI scenarios may destroy archives systematically.*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")
        st.markdown("*Sliders use logarithmic scale*")

        (ai_p_archives, ai_p_archives_field, ai_p_capable, ai_p_capable_field,
         ai_p_attempts, ai_p_attempts_field, ai_p_success, ai_p_success_field) = scenario_probability_inputs("AI extinction", "ai")

    with col2:
        st.subheader("Results")

        baseline_prob_ai = p_ai * ai_p_archives * ai_p_capable * ai_p_attempts * ai_p_success
        improved_prob_ai = p_ai * ai_p_archives_field * ai_p_capable_field * ai_p_attempts_field * ai_p_success_field

        st.markdown("### Restoration Probabilities")
        st.metric(
            "Baseline (no field)",
            f"{baseline_prob_ai * 100:.6f}%",
            help="P(AI extinction AND successful restoration without field)"
        )
        st.metric(
            "With Field Development",
            f"{improved_prob_ai * 100:.6f}%",
            delta=f"{(improved_prob_ai - baseline_prob_ai) * 100:.6f}%",
            help="P(AI extinction AND successful restoration with field)"
        )

        improvement_ai = improved_prob_ai / baseline_prob_ai if baseline_prob_ai > 0 else 0
        st.metric("Improvement Factor", f"{improvement_ai:.1f}x")

# Pandemic tab
with tab_pandemic:
    st.header("🦠 Pandemic Extinction Risk")
    st.markdown("*Pandemics likely preserve archives better than AI scenarios, but may affect agent emergence timelines.*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")
        st.markdown("*Sliders use logarithmic scale*")

        (pan_p_archives, pan_p_archives_field, pan_p_capable, pan_p_capable_field,
         pan_p_attempts, pan_p_attempts_field, pan_p_success, pan_p_success_field) = scenario_probability_inputs("Pandemic extinction", "pandemic")

    with col2:
        st.subheader("Results")

        baseline_prob_pan = p_pandemic * pan_p_archives * pan_p_capable * pan_p_attempts * pan_p_success
        improved_prob_pan = p_pandemic * pan_p_archives_field * pan_p_capable_field * pan_p_attempts_field * pan_p_success_field

        st.markdown("### Restoration Probabilities")
        st.metric(
            "Baseline (no field)",
            f"{baseline_prob_pan * 100:.6f}%",
            help="P(pandemic extinction AND successful restoration without field)"
        )
        st.metric(
            "With Field Development",
            f"{improved_prob_pan * 100:.6f}%",
            delta=f"{(improved_prob_pan - baseline_prob_pan) * 100:.6f}%"
        )

        improvement_pan = improved_prob_pan / baseline_prob_pan if baseline_prob_pan > 0 else 0
        st.metric("Improvement Factor", f"{improvement_pan:.1f}x")

# Asteroid tab
with tab_asteroid:
    st.header("☄️ Asteroid/Comet Impact Risk")
    st.markdown("*Large impacts may preserve some archives but cause dramatic environmental changes.*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")
        st.markdown("*Sliders use logarithmic scale*")

        (ast_p_archives, ast_p_archives_field, ast_p_capable, ast_p_capable_field,
         ast_p_attempts, ast_p_attempts_field, ast_p_success, ast_p_success_field) = scenario_probability_inputs("Asteroid extinction", "asteroid")

    with col2:
        st.subheader("Results")

        baseline_prob_ast = p_asteroid * ast_p_archives * ast_p_capable * ast_p_attempts * ast_p_success
        improved_prob_ast = p_asteroid * ast_p_archives_field * ast_p_capable_field * ast_p_attempts_field * ast_p_success_field

        st.markdown("### Restoration Probabilities")
        st.metric(
            "Baseline (no field)",
            f"{baseline_prob_ast * 100:.6f}%"
        )
        st.metric(
            "With Field Development",
            f"{improved_prob_ast * 100:.6f}%",
            delta=f"{(improved_prob_ast - baseline_prob_ast) * 100:.6f}%"
        )

        improvement_ast = improved_prob_ast / baseline_prob_ast if baseline_prob_ast > 0 else 0
        st.metric("Improvement Factor", f"{improvement_ast:.1f}x")

# Nuclear tab
with tab_nuclear:
    st.header("☢️ Nuclear War Extinction Risk")
    st.markdown("*Nuclear winter scenarios may preserve infrastructure but complicate biological restoration.*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")
        st.markdown("*Sliders use logarithmic scale*")

        (nuc_p_archives, nuc_p_archives_field, nuc_p_capable, nuc_p_capable_field,
         nuc_p_attempts, nuc_p_attempts_field, nuc_p_success, nuc_p_success_field) = scenario_probability_inputs("Nuclear extinction", "nuclear")

    with col2:
        st.subheader("Results")

        baseline_prob_nuc = p_nuclear * nuc_p_archives * nuc_p_capable * nuc_p_attempts * nuc_p_success
        improved_prob_nuc = p_nuclear * nuc_p_archives_field * nuc_p_capable_field * nuc_p_attempts_field * nuc_p_success_field

        st.markdown("### Restoration Probabilities")
        st.metric(
            "Baseline (no field)",
            f"{baseline_prob_nuc * 100:.6f}%"
        )
        st.metric(
            "With Field Development",
            f"{improved_prob_nuc * 100:.6f}%",
            delta=f"{(improved_prob_nuc - baseline_prob_nuc) * 100:.6f}%"
        )

        improvement_nuc = improved_prob_nuc / baseline_prob_nuc if baseline_prob_nuc > 0 else 0
        st.metric("Improvement Factor", f"{improvement_nuc:.1f}x")

# Other risks tab
with tab_other:
    st.header("🌍 Other Extinction Risks")
    st.markdown("*Climate change, supervolcano, gamma-ray burst, unknown unknowns, etc.*")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Probability Chain")
        st.markdown("*Sliders use logarithmic scale*")

        (oth_p_archives, oth_p_archives_field, oth_p_capable, oth_p_capable_field,
         oth_p_attempts, oth_p_attempts_field, oth_p_success, oth_p_success_field) = scenario_probability_inputs("Other extinction scenarios", "other")

    with col2:
        st.subheader("Results")

        baseline_prob_oth = p_other * oth_p_archives * oth_p_capable * oth_p_attempts * oth_p_success
        improved_prob_oth = p_other * oth_p_archives_field * oth_p_capable_field * oth_p_attempts_field * oth_p_success_field

        st.markdown("### Restoration Probabilities")
        st.metric(
            "Baseline (no field)",
            f"{baseline_prob_oth * 100:.6f}%"
        )
        st.metric(
            "With Field Development",
            f"{improved_prob_oth * 100:.6f}%",
            delta=f"{(improved_prob_oth - baseline_prob_oth) * 100:.6f}%"
        )

        improvement_oth = improved_prob_oth / baseline_prob_oth if baseline_prob_oth > 0 else 0
        st.metric("Improvement Factor", f"{improvement_oth:.1f}x")

# Calculate cumulative probabilities across all scenarios
total_baseline = baseline_prob_ai + baseline_prob_pan + baseline_prob_ast + baseline_prob_nuc + baseline_prob_oth
total_improved = improved_prob_ai + improved_prob_pan + improved_prob_ast + improved_prob_nuc + improved_prob_oth
total_marginal = total_improved - total_baseline

# Value calculations using sidebar inputs
total_life_years = restored_years * restored_population * 1e9
baseline_value = total_baseline * total_life_years * value_per_life_year
improved_value = total_improved * total_life_years * value_per_life_year
marginal_value = improved_value - baseline_value

# Display bottom-line number at the top (visible from all tabs)
st.markdown("---")
col_a, col_b, col_c, col_d = st.columns(4)
with col_a:
    st.metric("💰 Marginal Expected Value", f"${marginal_value:.2e}",
              help="Expected value of field development across all scenarios")
with col_b:
    st.metric("📊 Total Restoration Prob (Baseline)", f"{total_baseline * 100:.4f}%",
              help="Cumulative baseline restoration probability")
with col_c:
    st.metric("📈 Total Restoration Prob (With Field)", f"{total_improved * 100:.4f}%",
              help="Cumulative with field development")
with col_d:
    overall_improvement = total_improved / total_baseline if total_baseline > 0 else 0
    st.metric("⚡ Overall Improvement", f"{overall_improvement:.2f}x",
              help="Field development improvement factor")
st.markdown("---")

# Comparison tab
with tab_comparison:
    st.header("📈 Cross-Scenario Comparison")
    st.markdown("Compare restoration probabilities and field impact across all extinction scenarios.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Cumulative Expected Restoration")

        st.metric(
            "Total Baseline Probability",
            f"{total_baseline * 100:.4f}%",
            help="Sum of all scenarios' baseline restoration probabilities"
        )

        st.metric(
            "Total With Field",
            f"{total_improved * 100:.4f}%",
            delta=f"+{total_marginal * 100:.4f}%",
            help="Sum of all scenarios' improved restoration probabilities"
        )

        overall_improvement_comp = total_improved / total_baseline if total_baseline > 0 else 0
        st.metric(
            "Overall Improvement Factor",
            f"{overall_improvement_comp:.2f}x",
            help="How much more likely is restoration with field development?"
        )

        st.markdown("### Expected Value")
        st.markdown("*Value parameters are in the sidebar (adjustable from any tab)*")

        st.metric("Baseline Expected Value", f"${baseline_value:.2e}")
        st.metric("With Field Development", f"${improved_value:.2e}", delta=f"+${marginal_value:.2e}")
        st.metric("Cumulative Civilization Value", f"${total_life_years * value_per_life_year:.2e}",
                  help="Total value if restoration succeeds")

    with col2:
        st.subheader("Scenario Comparison Chart")

        comparison_data = pd.DataFrame({
            'Scenario': ['AI', 'Pandemic', 'Asteroid', 'Nuclear', 'Other'],
            'Baseline': [baseline_prob_ai * 100, baseline_prob_pan * 100, baseline_prob_ast * 100,
                        baseline_prob_nuc * 100, baseline_prob_oth * 100],
            'With Field': [improved_prob_ai * 100, improved_prob_pan * 100, improved_prob_ast * 100,
                          improved_prob_nuc * 100, improved_prob_oth * 100]
        })

        fig_comparison = go.Figure(data=[
            go.Bar(name='Baseline', x=comparison_data['Scenario'], y=comparison_data['Baseline']),
            go.Bar(name='With Field', x=comparison_data['Scenario'], y=comparison_data['With Field'])
        ])
        fig_comparison.update_layout(
            title='Restoration Probability by Scenario (%)',
            barmode='group',
            yaxis_title='Probability (%)',
            xaxis_title='Extinction Scenario'
        )
        st.plotly_chart(fig_comparison, width='stretch')

        st.markdown("### Improvement Factors")
        improvement_data = pd.DataFrame({
            'Scenario': ['AI', 'Pandemic', 'Asteroid', 'Nuclear', 'Other'],
            'Improvement': [improvement_ai, improvement_pan, improvement_ast, improvement_nuc, improvement_oth]
        })

        fig_improvement = px.bar(
            improvement_data,
            x='Scenario',
            y='Improvement',
            title='Field Development Impact (Improvement Factor)',
            labels={'Improvement': 'Improvement Factor (x)'}
        )
        fig_improvement.add_hline(y=1.0, line_dash="dash", line_color="red", annotation_text="No improvement")
        st.plotly_chart(fig_improvement, width='stretch')

# About tab
with tab_about:
    st.header("ℹ️ About This Tool")

    st.markdown("""
    ### Purpose
    This calculator helps estimate the expected value of developing the field of resurrection biology / de-extinction planning
    by modeling different extinction scenarios and their restoration probabilities.

    ### Framework
    The expected value calculation follows this chain:

    1. **P(Extinction)**: Probability of human extinction for each scenario type (AI, pandemic, etc.)
    2. **P(Archives Survive)**: Probability that biological/informational archives survive the extinction event
    3. **P(Capable Agent Exists)**: Probability that a future agent capable of restoration emerges
    4. **P(Restoration Attempt)**: Probability that the capable agent chooses to restore humanity
    5. **P(Restoration Success)**: Probability that the restoration attempt succeeds
    6. **Value of Restored Civilization**: Years × Population × Value per life-year

    ### Field Development Impact
    Each probability has a BASE scenario (without field development) and a WITH FIELD scenario that accounts for:
    - Better archive preservation and redundancy
    - Clearer documentation for future agents
    - Validated restoration protocols
    - Intent signaling and negotiation frameworks

    ### Logarithmic Sliders
    All probability sliders use a logarithmic scale to allow precise adjustment of very small probabilities.

    ### Multi-Scenario Approach
    Different extinction causes have different implications for restoration:
    - **AI**: May systematically destroy archives
    - **Pandemic**: Likely preserves infrastructure
    - **Asteroid**: Random destruction patterns
    - **Nuclear**: Partial infrastructure preservation
    - **Other**: Various climate, geological, or unknown risks
    """)

    st.markdown("---")
    st.markdown("*Created with Streamlit. For questions or feedback, see the project repository.*")
