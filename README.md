# Nigerian Water Quality Intelligence System

A dual-mode water quality monitoring and predictive analytics system aligned with the **Nigerian Standard for Drinking Water Quality (NSDWQ) - NIS 554**.

[Dashboard Preview](![alt text](image.png))

## Overview

This system provides **two powerful tools** for NSDWQ compliance monitoring, each designed for different workflows and user needs:

### 1. Batch Report Generator** (`water_analyzer.py`)
Command-line tool for automated report generation and bulk processing

### 2. Interactive Web Dashboard** (`analyzer_reimagined.py`)
Real-time exploration platform with predictive analytics

Both tools implement the **Nigerian Standard for Drinking Water Quality (NIS 554)** published by the Standards Organisation of Nigeria (SON).

---

## Quick Start

### Prerequisites

- **Python**: 3.8 or higher
- **pip**: Package manager
- **Operating System**: Windows 10+, macOS 10.14+, or Linux

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Deshinor/nigerian-water-quality-monitor.git
cd nigerian-water-quality-monitor
```

2. **Create a virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## Two Tools, Two Workflows

## Tool 1: Batch Report Generator 

**Best for:** Automated workflows, government reports, scheduled monitoring

### Quick Start
```bash
python water_analyzer.py
```

### What It Does
- ✅ Analyzes 3 priority parameters: **Iron, E. coli, pH**
- ✅ Generates **9 professional PNG charts automatically**
- ✅ Prints detailed compliance reports to console
- ✅ Ready for email, printing, or PowerPoint

### Output Files
```
NSDWQ_Iron_distribution.png       # Histogram + box plot
NSDWQ_Iron_trend.png              # Time series with violations
NSDWQ_Iron_locations.png          # Geographic comparison

NSDWQ_E_coli_distribution.png     # Microbiological analysis
NSDWQ_E_coli_trend.png            # Health risk timeline
NSDWQ_E_coli_locations.png        # Contamination hotspots

NSDWQ_pH_distribution.png         # Acidity/alkalinity profile
NSDWQ_pH_trend.png                # Corrosion risk timeline
NSDWQ_pH_locations.png            # State-level comparison
```

### Sample Console Output
```
🇳🇬 NSDWQ COMPLIANCE REPORT: Iron
📊 Sample Size: 15 measurements
📈 Compliance Rate: 80.0%
🎯 Status: 🟡 GOOD
🎯 Violations: 3 out of 15 samples (High levels in Kano & Abuja)

🇳🇬 NSDWQ COMPLIANCE REPORT: E. coli
📊 Sample Size: 15 measurements
📈 Compliance Rate: 60.0%
🎯 Status: 🟠 FAIR
🚨 ALERT: 6 samples EXCEED safety standards (Critical Health Risk)

🇳🇬 NSDWQ COMPLIANCE REPORT: pH
📊 Sample Size: 15 measurements
📈 Compliance Rate: 100.0%
🎯 Status: ✅ EXCELLENT
🎯 Violations: 0 out of 15 samples (Optimal 6.5 - 8.5 range)

|Parameter | Most At-Risk Locations   |Primary Concern              |
|----------|--------------------------|-----------------------------|
|Iron      |Kano, Abuja               |Staining & Metallic Taste    |
|E. coli   |Kano, Lagos, Abuja, Ibadan|Microbiological Contamination|
|pH        |All Locations             |100% Compliant               |

```

### Use Cases
- 📋 Monthly reports for Ministry of Water Resources
- 🔄 Automated compliance checking (cron jobs)
- 📊 Bulk processing of multiple datasets
- 📧 Email reports to stakeholders
- 🖨️ Print-ready documentation for field teams

---

## Tool 2: Interactive Web Dashboard 🌐

**Best for:** Real-time exploration, presentations, stakeholder engagement

### Quick Start
```bash
python -m streamlit run analyzer_reimagined.py
```

**Alternative (if above fails):**
```bash
streamlit run analyzer_reimagined.py
```

The dashboard will open in your browser at `http://localhost:8501`

### What It Does
- 🔄 **Upload & Explore**: Drop your CSV/Excel data and see instant results
- 📊 **Water Quality Index (WQI)**: Single 0-100 score for overall water health
- 🔮 **30-Day Forecasting**: Machine learning predicts future violations
- 🗺️ **Geographic Mapping**: Identifies contamination hotspots
- 🚨 **Early Warning Alerts**: Notifies before standards are breached
- 📈 **4 Interactive Tabs**: Historical Analysis, Predictive Forecast, NSDWQ Compliance, Geographic Analysis

### Dashboard Features

#### Tab 1: Historical Analysis
- Time series trends with NSDWQ compliance zones
- Statistical summaries (mean, median, min, max)
- Violation highlighting

#### Tab 2: Predictive Forecast
- 30-day predictions using Linear Regression
- Violation risk assessment
- Days-until-violation countdown

#### Tab 3: NSDWQ Compliance
- Real-time compliance rate calculation
- Parameter-specific health recommendations
- Status indicators (Excellent → Poor)

#### Tab 4: Geographic Analysis
- Location-based comparisons
- Hotspot identification
- Risk cluster mapping

### Use Cases
- 🎤 Live presentations to stakeholders
- 👥 Training sessions for field staff
- 🔬 Research data exploration
- 🌍 Community demonstrations
- 💼 Client meetings and consultations

---

## 📊 Data Format

Both tools accept CSV or Excel files with this structure:

```csv
Date,pH,Iron,Lead,Turbidity,DO,E_coli,Nitrate,Location,State
2024-01-01,7.2,0.15,0.005,2.3,8.5,0,25,Lagos,Lagos
2024-01-02,7.5,0.28,0.008,3.1,7.8,1,30,Ibadan,Oyo
2024-01-03,6.9,0.12,0.003,1.8,9.2,0,22,Abuja,FCT
```

### Required Columns
- `Date`: Format as YYYY-MM-DD or DD/MM/YYYY
- **At least ONE** water quality parameter

### Optional Columns (Recommended)
- `Location`: City/Town name (enables geographic analysis)
- `State`: Nigerian state name (for regional reporting)

### Supported Parameters
| Parameter             | Unit      | NSDWQ Standard |
|-----------------------|-----------|----------------|
| pH                    | -         | 6.5 - 8.5      |
| Iron                  | mg/L      | ≤ 0.3          |
| Lead                  | mg/L      | ≤ 0.01         |
| E_coli                | CFU/100mL | 0 (absent)     |
| Turbidity             | NTU       | ≤ 5            |
| DO (Dissolved Oxygen) | mg/L      | ≥ 5.0          |
| Nitrate               | mg/L      | ≤ 50           |
| TDS                   | mg/L      | ≤ 500          |
| Conductivity          | μS/cm     | ≤ 1000         |

---

## 🔄 Workflow: Using Both Tools Together

### Recommended Workflow

**Step 1: Initial Analysis (Batch Generator)**
```bash
python water_analyzer.py
```
- Generates comprehensive reports
- Produces 9 PNG charts for documentation
- Identifies priority issues

**Step 2: Deep Dive (Interactive Dashboard)**
```bash
python -m streamlit run analyzer_reimagined.py
```
- Explore violations interactively
- Generate 30-day forecasts
- Map geographic hotspots

**Step 3: Stakeholder Presentation**
- Use PNGs from Tool 1 in PowerPoint/Reports
- Use live dashboard from Tool 2 for Q&A sessions
- Combine both for maximum impact


## NSDWQ Standards Implemented

Full compliance with **NIS 554:2015** - Nigerian Standard for Drinking Water Quality

| Parameter       | NSDWQ Limit | Health Impact                         | Priority   |
|-----------------|-------------|---------------------------------------|------------|
| E. coli         | 0 CFU/100mL | Waterborne diseases                   |🔴 Critical |
| Lead            | ≤ 0.01 mg/L | Neurotoxicity, developmental delays   |🔴 Critical |
| Iron            | ≤ 0.3 mg/L  | Aesthetic issues, staining            |🟡 High     |
| pH              | 6.5 - 8.5   | Corrosion, taste                      |🟡 High     |
| Turbidity       | ≤ 5 NTU     | Pathogen carrier, aesthetic           |🟡 High     |
| Dissolved Oxygen| ≥ 5.0 mg/L  | Aquatic ecosystem health              |🟢 Medium   |
| Nitrate         | ≤ 50 mg/L   | Methemoglobinemia (blue baby syndrome)|🟢 Medium   |
| TDS             | ≤ 500 mg/L  | Taste, aesthetic                      |🟢 Medium   |

*Source: Standards Organisation of Nigeria (SON)*




## Technical Details

### Water Quality Index (WQI) Calculation

```python
WQI = Σ(Parameter_Score × Weight)

Weights:
- Dissolved Oxygen: 20%
- Iron: 15%
- Lead: 15%
- pH: 15%
- Turbidity: 15%
- Conductivity: 10%
- E. coli: 10%
```

**WQI Categories:**
- **90-100**: Excellent (Safe for all uses)
- **75-89**: Good (Minor treatment needed)
- **50-74**: Fair (Treatment required)
- **25-49**: Poor (Significant contamination)
- **0-24**: Very Poor (Unsafe for consumption)

### Predictive Forecasting Algorithm

The dashboard uses **Linear Regression** for 30-day trend forecasting:

```python
# Train on historical patterns
X = days_since_start
y = parameter_values

model = LinearRegression().fit(X, y)

# Predict future values
future_predictions = model.predict(next_30_days)

# Generate violation alerts
if predicted_value > NSDWQ_limit:
    trigger_early_warning()
```

**Accuracy**: Best for datasets with ≥30 historical data points

---

## 🌍 Real-World Applications

### Government & Regulatory Agencies
- **Ministry of Water Resources**: State-level compliance monitoring
- **Standards Organisation of Nigeria (SON)**: Enforcement and auditing
- **State Water Boards**: Resource allocation and planning
- **Environmental Protection Agencies**: Pollution tracking

### NGOs & International Development
- **UNICEF/WHO**: WASH (Water, Sanitation, Hygiene) programs
- **Water.org**: Impact measurement and reporting
- **Local NGOs**: Community water quality advocacy
- **Development Partners**: Project monitoring and evaluation

### Research & Academia
- **Universities**: Environmental science research
- **Public Health Schools**: Epidemiological studies
- **Agricultural Research**: Irrigation water quality
- **Climate Research**: Long-term trend analysis

### Private Sector
- **Water Treatment Companies**: Process optimization
- **Consulting Firms**: Environmental impact assessments
- **Bottled Water Industry**: Quality assurance and compliance
- **Real Estate Developers**: Pre-construction water surveys

---

## 🎯 Which Tool Should I Use?

| Scenario                             | Recommended Tool |
|--------------------------------------|------------------|
| Generate monthly compliance reports  | 🖥️ **Batch Generator** |
| Present findings to stakeholders     | 🌐 **Web Dashboard** |
| Automate weekly monitoring           | 🖥️ **Batch Generator** |
| Explore a new dataset                | 🌐 **Web Dashboard** |
| Email reports to Ministry officials  | 🖥️ **Batch Generator** |
| Train community health workers       | 🌐 **Web Dashboard** |
| Create documentation for proposals   | 🖥️ **Batch Generator** |
| Live demo during funding pitch       | 🌐 **Web Dashboard** |
| Process 100+ datasets overnight      | 🖥️ **Batch Generator** |
| Interactive Q&A with local government| 🌐 **Web Dashboard** |

**Pro Tip**: Use both! Generate baseline reports with the Batch Generator, then dive deeper with the Interactive Dashboard.


## Contributing

Contributions are welcome! Whether you're fixing bugs, adding features, or improving documentation.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/ImprovementName`)
3. Make your changes
4. Commit with clear messages (`git commit -m 'Add: Feature description'`)
5. Push to your branch (`git push origin feature/ImprovementName`)
6. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

### Priority Areas for Contribution
- 🌐 Additional water quality parameters
- 📊 Enhanced visualization options
- 🤖 More advanced ML models (ARIMA, Prophet)
- 🗺️ GIS integration (mapping with Folium)
- 📱 Mobile app version
- 🔌 API for external integrations

## Author
- 💼 LinkedIn: [https://www.linkedin.com/in/babatunde-idris-adeshina/]

## 🙏 Acknowledgments

- **Standards Organisation of Nigeria (SON)** for publishing NIS 554 standards
- **Nigerian Ministry of Water Resources** for data collection frameworks
- **Federal Ministry of Environment** for environmental guidelines
- **Streamlit** for the open-source dashboard framework
- **scikit-learn** for machine learning tools
- **matplotlib & seaborn** for visualization libraries

## Star this repository if you find it useful!

*Empowering water quality professionals, researchers, and policymakers across Nigeria*