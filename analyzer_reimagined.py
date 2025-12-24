import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
import matplotlib.dates as mdates

# ==================== CONFIGURATION ====================
st.set_page_config(
    page_title="EcoStream: NSDWQ Water Quality Intelligence",
    page_icon="🌊",
    layout="wide"
)

# Professional styling
sns.set_style("whitegrid")
plt.rcParams['font.family'] = 'Arial'

# ==================== NSDWQ STANDARDS ====================
NSDWQ_STANDARDS = {
    'pH': (6.5, 8.5),
    'Iron': (0, 0.3),
    'Lead': (0, 0.01),
    'Turbidity': (0, 5),
    'Nitrate': (0, 50),
    'TDS': (0, 500),
    'E_coli': (0, 0),
    'Total_Coliforms': (0, 0),
    'DO': (5.0, float('inf')),
    'Manganese': (0, 0.1),
    'Copper': (0, 1.0),
    'Fluoride': (0, 1.5),
    'Conductivity': (0, 1000)
}

PRIORITY_PARAMETERS = ['Iron', 'E_coli', 'Lead', 'pH', 'Turbidity', 'DO']

# ==================== DATA LOADING ====================
@st.cache_data
def load_data(uploaded_file=None):
    """Load water quality data from file or generate demo data"""
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            st.success(f"✅ Loaded {len(df)} records from {uploaded_file.name}")
            return df
        except Exception as e:
            st.error(f"Error loading file: {e}")
            return None
    else:
        # Generate demo Nigerian water quality data
        np.random.seed(42)
        dates = pd.date_range(start="2024-01-01", periods=150, freq="D")
        
        data = {
            "Date": dates,
            "pH": np.random.uniform(6.0, 9.0, 150),
            "DO": np.random.uniform(3.5, 10.0, 150),
            "Turbidity": np.random.uniform(0, 8, 150),
            "Conductivity": np.random.uniform(150, 1200, 150),
            "Iron": np.random.uniform(0, 0.8, 150),
            "Lead": np.random.uniform(0, 0.03, 150),
            "E_coli": np.random.poisson(2, 150),
            "Nitrate": np.random.uniform(0, 70, 150),
            "TDS": np.random.uniform(100, 700, 150),
            "Location": np.random.choice(['Lagos', 'Ibadan', 'Kano', 'Abuja', 'Port Harcourt'], 150),
            "State": np.random.choice(['Lagos', 'Oyo', 'Kano', 'FCT', 'Rivers'], 150)
        }
        
        return pd.DataFrame(data)

# ==================== WQI CALCULATION ====================
def calculate_wqi(row):
    """Calculate Water Quality Index using weighted method"""
    weights = {
        'pH': 0.15,
        'DO': 0.20,
        'Turbidity': 0.15,
        'Conductivity': 0.10,
        'Iron': 0.15,
        'Lead': 0.15,
        'E_coli': 0.10
    }
    
    # Normalize each parameter (0-100 scale)
    scores = {}
    
    # pH score (ideal = 7.0)
    if 'pH' in row:
        ph_dev = abs(row['pH'] - 7.0) / 1.5
        scores['pH'] = max(0, 100 - (ph_dev * 100))
    
    # DO score (ideal >= 8.0)
    if 'DO' in row:
        scores['DO'] = min(100, (row['DO'] / 8.0) * 100)
    
    # Turbidity score (ideal = 0)
    if 'Turbidity' in row:
        scores['Turbidity'] = max(0, 100 - (row['Turbidity'] / 5.0) * 100)
    
    # Conductivity score (ideal = 500)
    if 'Conductivity' in row:
        cond_dev = abs(row['Conductivity'] - 500) / 500
        scores['Conductivity'] = max(0, 100 - (cond_dev * 100))
    
    # Iron score (ideal = 0)
    if 'Iron' in row:
        scores['Iron'] = max(0, 100 - (row['Iron'] / 0.3) * 100)
    
    # Lead score (ideal = 0)
    if 'Lead' in row:
        scores['Lead'] = max(0, 100 - (row['Lead'] / 0.01) * 100)
    
    # E. coli score (ideal = 0)
    if 'E_coli' in row:
        scores['E_coli'] = max(0, 100 - min(100, row['E_coli'] * 20))
    
    # Calculate weighted WQI
    wqi = sum(scores.get(param, 0) * weight for param, weight in weights.items())
    return wqi

def get_wqi_category(wqi):
    """Get WQI category and color"""
    if wqi >= 90:
        return "Excellent", "green"
    elif wqi >= 75:
        return "Good", "blue"
    elif wqi >= 50:
        return "Fair", "orange"
    elif wqi >= 25:
        return "Poor", "red"
    else:
        return "Very Poor", "darkred"

# ==================== COMPLIANCE ANALYSIS ====================
def analyze_compliance(df, parameter):
    """Analyze NSDWQ compliance for a parameter"""
    if parameter not in df.columns:
        return None
    
    data = df[parameter].dropna()
    if len(data) == 0:
        return None
    
    # Find matching standard
    standard = None
    for std_name, (min_val, max_val) in NSDWQ_STANDARDS.items():
        if std_name.lower() in parameter.lower() or parameter.lower() in std_name.lower():
            standard = (min_val, max_val)
            break
    
    if standard is None:
        return None
    
    min_val, max_val = standard
    
    # Calculate violations
    if max_val == 0:
        violations = len(data[data > 0])
    elif max_val == float('inf'):
        violations = len(data[data < min_val])
    else:
        violations = len(data[(data < min_val) | (data > max_val)])
    
    total = len(data)
    compliance_rate = ((total - violations) / total * 100) if total > 0 else 0
    
    # Determine status
    if compliance_rate >= 95:
        status = "Excellent"
        color = "green"
    elif compliance_rate >= 80:
        status = "Good"
        color = "blue"
    elif compliance_rate >= 60:
        status = "Fair"
        color = "orange"
    else:
        status = "Poor"
        color = "red"
    
    return {
        'standard': standard,
        'violations': violations,
        'total': total,
        'compliance_rate': compliance_rate,
        'status': status,
        'color': color,
        'mean': data.mean(),
        'median': data.median(),
        'min': data.min(),
        'max': data.max()
    }

# ==================== PREDICTIVE ANALYSIS ====================
def predict_trend(df, target_col, days_ahead=30):
    """Predict future trends using linear regression"""
    if target_col not in df.columns or 'Date' not in df.columns:
        return None, None
    
    df_clean = df[[target_col, 'Date']].dropna()
    if len(df_clean) < 3:
        return None, None
    
    # Prepare data
    X = np.array((df_clean['Date'] - df_clean['Date'].min()).dt.days).reshape(-1, 1)
    y = df_clean[target_col].values
    
    # Train model
    model = LinearRegression().fit(X, y)
    
    # Predict future
    last_day = int(X.max())
    future_days = np.array([last_day + i for i in range(1, days_ahead + 1)]).reshape(-1, 1)
    predictions = model.predict(future_days)
    
    # Create forecast dates
    last_date = df_clean['Date'].max()
    forecast_dates = [last_date + timedelta(days=i) for i in range(1, days_ahead + 1)]
    
    return forecast_dates, predictions

def predict_violation_risk(df, parameter, days_ahead=30):
    """Predict if parameter will violate standards in the future"""
    forecast_dates, predictions = predict_trend(df, parameter, days_ahead)
    
    if forecast_dates is None:
        return None
    
    # Find standard
    standard = None
    for std_name, (min_val, max_val) in NSDWQ_STANDARDS.items():
        if std_name.lower() in parameter.lower():
            standard = (min_val, max_val)
            break
    
    if standard is None:
        return None
    
    min_val, max_val = standard
    
    # Check for violations in predictions
    if max_val == float('inf'):
        violations = predictions < min_val
    else:
        violations = (predictions < min_val) | (predictions > max_val)
    
    if violations.any():
        first_violation_idx = np.where(violations)[0][0]
        days_until = first_violation_idx + 1
        return {
            'will_violate': True,
            'days_until': days_until,
            'violation_date': forecast_dates[first_violation_idx],
            'predicted_value': predictions[first_violation_idx]
        }
    
    return {'will_violate': False}

# ==================== GEOSPATIAL ANALYSIS ====================
def analyze_geospatial_risk(df, parameter):
    """Identify high-risk geographic clusters"""
    if 'Location' not in df.columns or parameter not in df.columns:
        return None
    
    compliance = analyze_compliance(df, parameter)
    if compliance is None or compliance['violations'] == 0:
        return None
    
    # Find standard
    standard = compliance['standard']
    min_val, max_val = standard
    
    # Identify violation locations
    if max_val == float('inf'):
        violations_df = df[df[parameter] < min_val]
    else:
        violations_df = df[(df[parameter] < min_val) | (df[parameter] > max_val)]
    
    if len(violations_df) == 0:
        return None
    
    # Location statistics
    location_counts = violations_df['Location'].value_counts()
    location_means = violations_df.groupby('Location')[parameter].mean()
    
    return {
        'hotspot': location_counts.index[0],
        'hotspot_violations': location_counts.iloc[0],
        'all_violations': location_counts.to_dict(),
        'location_means': location_means.to_dict()
    }

# ==================== VISUALIZATION FUNCTIONS ====================
def plot_parameter_trend(df, parameter):
    """Plot parameter trend with NSDWQ standards"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    df_plot = df[['Date', parameter]].dropna()
    ax.plot(df_plot['Date'], df_plot[parameter], 
           marker='o', linestyle='-', linewidth=2, markersize=4,
           color='#2E86AB', alpha=0.7, label='Measured Values')
    
    # Add NSDWQ standards
    for std_name, (min_val, max_val) in NSDWQ_STANDARDS.items():
        if std_name.lower() in parameter.lower():
            if max_val != float('inf'):
                ax.axhspan(min_val, max_val, alpha=0.2, color='green', 
                          label='NSDWQ Safe Range')
                ax.axhline(max_val, color='darkgreen', linestyle='--', 
                          linewidth=2, alpha=0.7, label=f'Max: {max_val}')
            ax.axhline(min_val, color='darkgreen', linestyle='--', 
                      linewidth=2, alpha=0.7, label=f'Min: {min_val}')
    
    ax.set_xlabel('Date', fontsize=11, fontweight='bold')
    ax.set_ylabel(parameter, fontsize=11, fontweight='bold')
    ax.set_title(f'{parameter} Trend Analysis - NSDWQ Compliance', 
                fontsize=13, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='best', fontsize=9)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    return fig

def plot_location_comparison(df, parameter):
    """Compare parameter across locations"""
    if 'Location' not in df.columns:
        return None
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    df_plot = df[[parameter, 'Location']].dropna()
    locations = df_plot['Location'].value_counts().head(10).index
    df_subset = df_plot[df_plot['Location'].isin(locations)]
    
    sns.boxplot(data=df_subset, x='Location', y=parameter, 
               palette='viridis', ax=ax)
    
    # Add NSDWQ standards
    for std_name, (min_val, max_val) in NSDWQ_STANDARDS.items():
        if std_name.lower() in parameter.lower():
            ax.axhline(min_val, color='darkgreen', linestyle='--', 
                      linewidth=2, alpha=0.7)
            if max_val != float('inf'):
                ax.axhline(max_val, color='darkgreen', linestyle='--', 
                          linewidth=2, alpha=0.7)
    
    ax.set_title(f'{parameter} by Location - NSDWQ Compliance', 
                fontsize=13, fontweight='bold')
    ax.set_xlabel('Location', fontsize=11, fontweight='bold')
    ax.set_ylabel(parameter, fontsize=11, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    return fig

# ==================== MAIN APPLICATION ====================
def main():
    st.title("🌊 EcoStream: Nigerian Water Quality Intelligence System")
    st.markdown("**Real-time NSDWQ Compliance Monitoring & 30-Day Predictive Forecasting**")
    st.markdown("*Powered by NIS 554 Standards - Standards Organisation of Nigeria*")
    
    # Sidebar
    st.sidebar.header("⚙️ Configuration")
    
    # File upload
    uploaded_file = st.sidebar.file_uploader(
        "Upload Water Quality Data (CSV/Excel)",
        type=['csv', 'xlsx', 'xls']
    )
    
    # Load data
    df = load_data(uploaded_file)
    
    if df is None:
        st.error("Failed to load data. Please check your file format.")
        return
    
    # Calculate WQI
    if 'WQI' not in df.columns:
        df['WQI'] = df.apply(calculate_wqi, axis=1)
    
    # Main metrics
    st.header("📊 Current Water Quality Status")
    
    col1, col2, col3, col4 = st.columns(4)
    
    latest = df.iloc[-1]
    wqi_category, wqi_color = get_wqi_category(latest['WQI'])
    
    with col1:
        st.metric("Water Quality Index", f"{latest['WQI']:.1f}", 
                 delta=wqi_category, delta_color="normal")
    
    with col2:
        if 'pH' in df.columns:
            st.metric("pH Level", f"{latest['pH']:.2f}",
                     delta="Within range" if 6.5 <= latest['pH'] <= 8.5 else "Out of range")
    
    with col3:
        if 'DO' in df.columns:
            st.metric("Dissolved Oxygen", f"{latest['DO']:.1f} mg/L",
                     delta="Healthy" if latest['DO'] >= 5.0 else "Low")
    
    with col4:
        if 'Iron' in df.columns:
            st.metric("Iron Level", f"{latest['Iron']:.3f} mg/L",
                     delta="Safe" if latest['Iron'] <= 0.3 else "High")
    
    # Main tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Historical Analysis",
        "🔮 Predictive Forecast",
        "🎯 NSDWQ Compliance",
        "🗺️ Geographic Analysis"
    ])
    
    # Tab 1: Historical Analysis
    with tab1:
        st.subheader("Historical Parameter Trends")
        
        available_params = [col for col in df.columns if col not in ['Date', 'Location', 'State', 'WQI']]
        param = st.selectbox("Select Parameter", available_params, key='hist_param')
        
        if param in df.columns:
            fig = plot_parameter_trend(df, param)
            st.pyplot(fig)
            
            # Statistics
            st.markdown("### Statistical Summary")
            col1, col2, col3, col4 = st.columns(4)
            data = df[param].dropna()
            col1.metric("Mean", f"{data.mean():.3f}")
            col2.metric("Median", f"{data.median():.3f}")
            col3.metric("Min", f"{data.min():.3f}")
            col4.metric("Max", f"{data.max():.3f}")
    
    # Tab 2: Predictive Forecast
    with tab2:
        st.subheader("30-Day Predictive Trend Analysis")
        
        forecast_param = st.selectbox("Forecast Target", available_params, key='forecast_param')
        
        forecast_dates, predictions = predict_trend(df, forecast_param, 30)
        
        if forecast_dates is not None:
            forecast_df = pd.DataFrame({
                'Date': forecast_dates,
                f'Predicted {forecast_param}': predictions
            })
            
            # Plot forecast
            fig, ax = plt.subplots(figsize=(12, 6))
            
            # Historical data
            df_hist = df[['Date', forecast_param]].dropna()
            ax.plot(df_hist['Date'], df_hist[forecast_param], 
                   'o-', color='#2E86AB', label='Historical', linewidth=2, markersize=4)
            
            # Forecast
            ax.plot(forecast_df['Date'], forecast_df[f'Predicted {forecast_param}'],
                   's--', color='#FF6B6B', label='30-Day Forecast', linewidth=2, markersize=5)
            
            # Standards
            for std_name, (min_val, max_val) in NSDWQ_STANDARDS.items():
                if std_name.lower() in forecast_param.lower():
                    if max_val != float('inf'):
                        ax.axhspan(min_val, max_val, alpha=0.15, color='green', 
                                  label='NSDWQ Safe Range')
                        ax.axhline(max_val, color='darkgreen', linestyle='--', linewidth=2)
                    ax.axhline(min_val, color='darkgreen', linestyle='--', linewidth=2)
            
            ax.set_xlabel('Date', fontsize=11, fontweight='bold')
            ax.set_ylabel(forecast_param, fontsize=11, fontweight='bold')
            ax.set_title(f'{forecast_param} - 30-Day Predictive Forecast', 
                        fontsize=13, fontweight='bold')
            ax.legend(loc='best')
            ax.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            st.pyplot(fig)
            
            # Violation risk analysis
            risk = predict_violation_risk(df, forecast_param, 30)
            if risk and risk['will_violate']:
                st.error(f"""
                🚨 **PREDICTIVE ALERT**: Predicted NSDWQ violation within **{risk['days_until']} days**
                
                - Violation Date: {risk['violation_date'].strftime('%Y-%m-%d')}
                - Predicted Value: {risk['predicted_value']:.3f}
                - **Action Required**: Immediate intervention needed
                """)
            else:
                st.success("✅ No NSDWQ violations predicted in the next 30 days")
        else:
            st.warning("Insufficient data for predictive analysis")
    
    # Tab 3: NSDWQ Compliance
    with tab3:
        st.subheader("NSDWQ Compliance Dashboard")
        
        compliance_param = st.selectbox("Select Parameter", available_params, key='compliance_param')
        
        compliance = analyze_compliance(df, compliance_param)
        
        if compliance:
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Compliance Rate", f"{compliance['compliance_rate']:.1f}%")
            with col2:
                st.metric("Violations", f"{compliance['violations']}/{compliance['total']}")
            with col3:
                status_emoji = "✅" if compliance['status'] in ['Excellent', 'Good'] else "⚠️" if compliance['status'] == 'Fair' else "🔴"
                st.metric("Status", f"{status_emoji} {compliance['status']}")
            
            # Standard info
            st.info(f"**NSDWQ Standard**: {compliance['standard'][0]} - {compliance['standard'][1]}")
            
            # Recommendations
            if compliance['violations'] > 0:
                st.markdown("### 💡 Recommendations")
                
                if 'Iron' in compliance_param:
                    st.warning("""
                    🔧 **Iron Contamination Detected**
                    - Install iron removal systems (aeration/filtration)
                    - Reduces staining, improves taste
                    - Extends plumbing infrastructure life
                    """)
                elif 'E_coli' in compliance_param or 'Coliforms' in compliance_param:
                    st.error("""
                    💀 **CRITICAL HEALTH RISK: Microbiological Contamination**
                    - Immediate chlorination required
                    - Source protection and sanitation
                    - Risk: Diarrheal diseases, typhoid, cholera
                    """)
                elif 'Lead' in compliance_param:
                    st.error("""
                    ☠️ **TOXIC CONTAMINATION: Lead Exposure Risk**
                    - Source identification urgent
                    - Pipe replacement needed
                    - Special risk to children's development
                    """)
                else:
                    st.warning(f"""
                    ⚠️ **Parameter Violation Detected**
                    - {compliance['violations']} samples exceed NSDWQ standards
                    - Immediate water quality intervention needed
                    - Consult with SON for compliance strategy
                    """)
        else:
            st.info("No NSDWQ standard available for this parameter")
    
    # Tab 4: Geographic Analysis
    with tab4:
        st.subheader("Geographic Risk Assessment")
        
        if 'Location' in df.columns:
            geo_param = st.selectbox("Select Parameter", available_params, key='geo_param')
            
            fig = plot_location_comparison(df, geo_param)
            if fig:
                st.pyplot(fig)
            
            # Risk analysis
            geo_risk = analyze_geospatial_risk(df, geo_param)
            
            if geo_risk:
                st.markdown("### 🗺️ High-Risk Geographic Clusters")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.error(f"""
                    **Primary Hotspot: {geo_risk['hotspot']}**
                    
                    - Violations: {geo_risk['hotspot_violations']}
                    - Immediate attention required
                    """)
                
                with col2:
                    st.markdown("**All Affected Locations:**")
                    for loc, count in list(geo_risk['all_violations'].items())[:5]:
                        st.write(f"- {loc}: {count} violations")
            else:
                st.success("✅ No geographic risk clusters identified")
        else:
            st.info("Location data not available in dataset")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center'>
        <p><strong>EcoStream Water Quality Intelligence System</strong></p>
        <p>Powered by NSDWQ Standards (NIS 554) | Standards Organisation of Nigeria</p>
        <p>💧 Protecting Nigerian Water Resources Through Data-Driven Decision Making</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()