# 🧬 De-Extinction Expected Value Framework

An interactive Streamlit app for calculating the expected value of developing resurrection biology / de-extinction planning as a field.

## The Framework

This tool implements a Bayesian expected value calculation:

```
Value = P(extinction)
      × P(archives survive | extinction)
      × P(capable restorer exists)
      × P(restorer chooses to restore)
      × P(restoration succeeds)
      × (value of restored humanity)
      × (marginal impact of field development)
```

## Features

### 📊 Interactive Calculator
- Adjust all probability parameters with sliders
- Real-time calculation of expected value
- Visual probability cascade showing cumulative effects
- Clear interpretation of results ($10M vs $1B vs $1T scenarios)

### 📈 Scenario Comparison
- Compare pessimistic, moderate, and optimistic worldviews
- AI-dominated future scenario
- Side-by-side value comparisons

### 🎯 Sensitivity Analysis
- See which parameters matter most
- Tornado diagrams showing impact of ±50% changes
- Interactive parameter exploration

### ℹ️ About Section
- Detailed explanation of the framework
- Key assumptions and uncertainties
- Further reading and resources

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/unextinct.git
cd unextinct

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Key Insights

### Probability Estimates

**P(biological extinction in next 500 years)**: 1-10%
- Lower than headline x-risk numbers because many catastrophes don't involve literal extinction

**P(archives survive | extinction)**: 20-60%
- Pandemic/nuclear: High survival
- Hostile ASI: Low survival
- Asteroid: Depends on placement

**P(capable restorer exists)**: 10-50%
- Over geological timescales something capable probably emerges
- But window where both archives and restorer exist is narrow

**P(agent attempts restoration)**: 20-50%
- Where negotiation and intent documentation matter most

**P(restoration succeeds)**: 20-60%
- Depends on comprehensive archives and documented protocols

### Value Ranges

- **Pessimistic**: $10M-$100M (narrow scenarios, high AI discount)
- **Moderate**: $1B-$10B (some scenarios matter, meaningful marginal impact)
- **Optimistic**: $100B-$1T (higher P(extinction), willing to take longtermism seriously)

## Major Uncertainties

1. **Model uncertainty**: Is this framework even correct?
2. **AI timelines**: Good AI reduces extinction risk; bad AI may make archives irrelevant
3. **Replaceability**: If worth trillions, why hasn't field emerged spontaneously?
4. **Astronomical value**: Are we justified in taking 10^15+ life-years seriously?

## What The Field Actually Does

The field's marginal impact primarily affects:
- **Archive quality** (50% weight): Better preservation, redundancy, placement
- **Intent clarity** (60% weight): Clearer signals we want restoration
- **Technical success** (80% weight): Documented protocols, comprehensive archives

## Caveats

This model is **highly speculative**. It's meant to:
✅ Clarify the structure of the argument
✅ Identify key uncertainties
✅ Guide research priorities

It's **not** meant to:
❌ Provide a definitive answer
❌ Justify overconfident claims
❌ Substitute for deeper analysis

Use this as a thinking tool, not an oracle.

## Contributing

Contributions welcome! Areas for improvement:

- Additional scenario presets
- Monte Carlo simulation for parameter uncertainty
- Integration with other x-risk models
- Better mobile responsiveness
- Export to different formats

## License

MIT License - feel free to use, modify, and distribute

## Further Reading

- [Global Priorities Institute](https://globalprioritiesinstitute.org/) - Longtermist value calculations
- [The Precipice by Toby Ord](https://theprecipice.com/) - X-risk probabilities
- [Long Now Foundation](https://longnow.org/) - Information preservation
- [Revive & Restore](https://reviverestore.org/) - De-extinction feasibility

## Contact

Questions? Feedback? Open an issue or submit a PR!
