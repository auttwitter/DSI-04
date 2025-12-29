# Data Science Immersive Projects

This repository collects my work while learning **Data Science Immersive** at **General Assembly** and **True Digital Academy**.

## About
This repository serves as a portfolio of my learning journey in data science, covering various projects and exercises completed during the program.

## Featured Labs

### Lottery Probability Calculator with Birthday Paradox
**Location:** `labs/probability_lottery_lab/`

A comprehensive probability calculator that demonstrates the famous birthday paradox and applies it to lottery scenarios. 

**Key Features:**
- Calculate birthday paradox probabilities
- Analyze lottery winning odds (6/49, Powerball, EuroMillions, etc.)
- Apply birthday paradox to lottery tickets (duplicate probability)
- Interactive Jupyter notebook with visualizations
- Complete test suite with verified calculations

**Quick Start:**
```bash
cd labs/probability_lottery_lab
python examples.py              # Run example demonstrations
python lottery_probability.py   # See basic analysis
python test_lottery_probability.py  # Run test suite
jupyter notebook lottery-analysis.ipynb  # Interactive analysis
```

**Key Insight:** For a 6/49 lottery with ~14 million possible combinations, you only need about 4,400 randomly chosen tickets for a 50% chance that at least two tickets have identical numbers!
