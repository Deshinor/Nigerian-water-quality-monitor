import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import numpy as np
import matplotlib.dates as mdates

# Set up professional Nigerian-focused styling
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.family'] = 'Arial'

class NigerianWaterQualityAnalyzer:
    """Analyzes water quality data against Nigerian Standard for Drinking Water Quality (NSDWQ)"""
    
    def __init__(self, data_file):
        """Load water quality data and initialize NSDWQ standards"""
        print("🚀 Loading Nigerian water quality data...")
        print("="*70)
        print("NIGERIAN WATER QUALITY ANALYSIS SYSTEM")
        print("Compliance with NSDWQ (NIS 554 Standard)")
        print("="*70)
        
        try:
            # Try reading as CSV first
            self.data = pd.read_csv(data_file)
        except:
            try:
                # If that fails, try Excel format
                self.data = pd.read_excel(data_file)
            except Exception as e:
                print(f"❌ Error loading data: {e}")
                print("Please ensure your file is in CSV or Excel format")
                raise
        
        print(f"✅ Successfully loaded {len(self.data)} water quality records")
        print(f"📋 Available columns: {', '.join(list(self.data.columns)[:8])}...")
        
        # Nigerian Standard for Drinking Water Quality (NSDWQ) - NIS 554
        self.nsdwq_standards = {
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
        }
        
        self.priority_parameters = ['Iron', 'E_coli', 'Lead', 'pH', 'Turbidity']
    
    def explore_data(self):
        """Display comprehensive overview of Nigerian water quality dataset"""
        print("\n" + "="*70)
        print("NIGERIAN WATER QUALITY DATASET OVERVIEW")
        print("="*70)
        
        print(f"\n📊 Total measurements: {len(self.data)}")
        print(f"📍 Geographic coverage: {self.data['State'].nunique() if 'State' in self.data.columns else 'Multiple'} Nigerian states")
        
        # Date range analysis
        date_cols = [col for col in self.data.columns if 'date' in col.lower() or 'time' in col.lower()]
        if date_cols:
            date_col = date_cols[0]
            self.data[date_col] = pd.to_datetime(self.data[date_col], errors='coerce')
            date_range = self.data[date_col].dropna()
            if not date_range.empty:
                print(f"📅 Date range: {date_range.min().strftime('%Y-%m-%d')} to {date_range.max().strftime('%Y-%m-%d')}")
        
        print(f"\n📋 Available water quality parameters:")
        for param in self.nsdwq_standards.keys():
            if any(param.lower() in col.lower() for col in self.data.columns):
                print(f"   ✅ {param}")
        
        print(f"\n🔍 First few records:")
        print(self.data.head().to_string())
        
        return self.data.columns
    
    def clean_data(self, parameter_column, date_column=None, location_column=None):
        """Clean and prepare Nigerian water quality data"""
        print(f"\n🔧 Cleaning data for parameter: {parameter_column}")
        
        # Create working copy
        df = self.data.copy()
        
        # Handle missing values
        initial_count = len(df)
        df = df.dropna(subset=[parameter_column])
        missing_count = initial_count - len(df)
        
        # Convert to numeric
        df[parameter_column] = pd.to_numeric(df[parameter_column], errors='coerce')
        df = df.dropna(subset=[parameter_column])
        
        # Handle date column
        if date_column and date_column in df.columns:
            df[date_column] = pd.to_datetime(df[date_column], errors='coerce')
            df = df.dropna(subset=[date_column])
            df = df.sort_values(date_column)
        
        print(f"✅ Data cleaning complete: {len(df)} valid records")
        if missing_count > 0:
            print(f"⚠️  Removed {missing_count} records with missing/invalid {parameter_column} values")
        
        return df
    
    def analyze_parameter(self, df, parameter_column):
        """Comprehensive analysis of water quality parameter against NSDWQ"""
        data = df[parameter_column]
        
        stats = {
            'count': len(data),
            'mean': data.mean(),
            'median': data.median(),
            'std': data.std(),
            'min': data.min(),
            'max': data.max(),
            'q25': data.quantile(0.25),
            'q75': data.quantile(0.75)
        }
        
        print(f"\n{'='*70}")
        print(f"📊 NSDWQ ANALYSIS: {parameter_column}")
        print(f"{'='*70}")
        
        # Basic statistics
        print(f"📈 Sample size:        {stats['count']} measurements")
        print(f"📈 Average:            {stats['mean']:.3f}")
        print(f"📈 Median:             {stats['median']:.3f}")
        print(f"📈 Standard deviation: {stats['std']:.3f}")
        print(f"📈 Range:              {stats['min']:.3f} - {stats['max']:.3f}")
        print(f"📈 25th-75th percentile: {stats['q25']:.3f} - {stats['q75']:.3f}")
        
        # NSDWQ Compliance analysis
        print(f"\n{'-'*50}")
        print("🇳🇬 NSDWQ COMPLIANCE ANALYSIS")
        print(f"{'-'*50}")
        
        compliance_found = False
        for standard_name, (min_val, max_val) in self.nsdwq_standards.items():
            if standard_name.lower() in parameter_column.lower():
                compliance_found = True
                
                # Calculate violations
                if max_val == 0:
                    violations = len(data[data > 0])
                else:
                    violations = len(data[(data < min_val) | (data > max_val)])
                
                total = len(data)
                compliance_rate = ((total - violations) / total) * 100 if total > 0 else 0
                
                # Determine severity level
                if compliance_rate >= 95:
                    status = "✅ EXCELLENT"
                    status_color = "green"
                elif compliance_rate >= 80:
                    status = "🟡 GOOD"
                    status_color = "yellow"
                elif compliance_rate >= 60:
                    status = "🟠 FAIR"
                    status_color = "orange"
                else:
                    status = "🔴 POOR - URGENT ATTENTION NEEDED"
                    status_color = "red"
                
                print(f"🎯 NSDWQ Standard: {min_val} - {max_val}")
                print(f"🎯 Compliance Rate: {compliance_rate:.1f}%")
                print(f"🎯 Status: {status}")
                print(f"🎯 Violations: {violations} out of {total} samples")
                
                if violations > 0:
                    print(f"🚨 ALERT: {violations} samples EXCEED Nigerian drinking water safety standards")
                    if standard_name in ['E_coli', 'Total_Coliforms', 'Lead']:
                        print(f"   💀 CRITICAL HEALTH RISK: Microbiological/Heavy metal contamination")
                    elif standard_name == 'Iron':
                        print(f"   🚰 AESTHETIC ISSUE: High iron causes staining and taste problems")
                
                return {
                    **stats,
                    'nsdwq_standard': (min_val, max_val),
                    'compliance_rate': compliance_rate,
                    'violations': violations,
                    'status': status,
                    'status_color': status_color
                }
        
        if not compliance_found:
            print(f"ℹ️  No NSDWQ standard found for '{parameter_column}'")
        
        return stats
    
    def plot_trends(self, df, parameter_column, date_column):
        """Create professional trend analysis with NSDWQ compliance indicators"""
        fig, ax = plt.subplots(figsize=(14, 7))
        
        # Plot the data
        ax.plot(df[date_column], df[parameter_column], 
               marker='o', linestyle='-', linewidth=2, markersize=6, 
               color='#2E86AB', alpha=0.8, label='Measured Values')
        
        # Add trend line
        df_copy = df.copy()
        df_copy['date_numeric'] = (df_copy[date_column] - df_copy[date_column].min()).dt.days
        if len(df_copy) > 2:
            z = np.polyfit(df_copy['date_numeric'], df_copy[parameter_column], 1)
            p = np.poly1d(z)
            ax.plot(df_copy[date_column], p(df_copy['date_numeric']), 
                   "r--", linewidth=3, label=f'Trend line (slope: {z[0]:.4f})', alpha=0.9)
        
        # Add NSDWQ standard ranges
        for standard_name, (min_val, max_val) in self.nsdwq_standards.items():
            if standard_name.lower() in parameter_column.lower():
                if max_val != float('inf'):
                    ax.axhspan(min_val, max_val, alpha=0.2, color='green', label='NSDWQ Safe Range')
                
                ax.axhline(y=min_val, color='darkgreen', linestyle='-', 
                          linewidth=2, alpha=0.8, label=f'NSDWQ Minimum: {min_val}')
                if max_val != float('inf'):
                    ax.axhline(y=max_val, color='darkgreen', linestyle='-', 
                              linewidth=2, alpha=0.8, label=f'NSDWQ Maximum: {max_val}')
                
                # Highlight violations
                violations = df[(df[parameter_column] < min_val) | (df[parameter_column] > max_val)]
                if not violations.empty:
                    ax.scatter(violations[date_column], violations[parameter_column],
                              color='red', s=100, alpha=0.8, marker='X', 
                              label=f'Violations ({len(violations)})')
        
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_ylabel(parameter_column, fontsize=12, fontweight='bold')
        ax.set_title(f'{parameter_column} Trend Analysis - Nigerian Water Quality', 
                    fontsize=14, fontweight='bold', pad=20)
        
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
        plt.xticks(rotation=45)
        
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best', framealpha=0.9)
        
        plt.tight_layout()
        
        filename = f'NSDWQ_{parameter_column.replace(" ", "_")}_trend.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"\n✅ Saved NSDWQ trend plot: {filename}")
        plt.show()
    
    def plot_distribution(self, df, parameter_column, stats=None):
        """Create distribution analysis with NSDWQ compliance zones"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        data = df[parameter_column]
        
        # Histogram
        counts, bins, patches = ax1.hist(data, bins=20, color='#2E86AB', 
                                       edgecolor='black', alpha=0.7, density=False)
        
        # Add NSDWQ standard lines
        for standard_name, (min_val, max_val) in self.nsdwq_standards.items():
            if standard_name.lower() in parameter_column.lower():
                ax1.axvline(x=min_val, color='darkgreen', linestyle='--', 
                           linewidth=2, alpha=0.8, label=f'NSDWQ Min: {min_val}')
                if max_val != float('inf'):
                    ax1.axvline(x=max_val, color='darkgreen', linestyle='--', 
                               linewidth=2, alpha=0.8, label=f'NSDWQ Max: {max_val}')
        
        ax1.axvline(data.mean(), color='red', linestyle='-', linewidth=2, 
                   label=f'Mean: {data.mean():.2f}')
        ax1.axvline(data.median(), color='purple', linestyle='-', linewidth=2, 
                   label=f'Median: {data.median():.2f}')
        
        ax1.set_xlabel(parameter_column, fontsize=12, fontweight='bold')
        ax1.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax1.set_title('Distribution with NSDWQ Standards', fontsize=12, fontweight='bold')
        ax1.legend()
        
        # Box plot
        box = ax2.boxplot(data, vert=True, patch_artist=True,
                         boxprops=dict(facecolor='#A23B72', alpha=0.7),
                         medianprops=dict(color='white', linewidth=2),
                         whiskerprops=dict(color='#2E86AB', linewidth=1.5),
                         capprops=dict(color='#2E86AB', linewidth=1.5),
                         flierprops=dict(marker='o', color='red', alpha=0.5))
        
        for standard_name, (min_val, max_val) in self.nsdwq_standards.items():
            if standard_name.lower() in parameter_column.lower():
                ax2.axhline(y=min_val, color='darkgreen', linestyle='--', alpha=0.7)
                if max_val != float('inf'):
                    ax2.axhline(y=max_val, color='darkgreen', linestyle='--', alpha=0.7)
        
        ax2.set_ylabel(parameter_column, fontsize=12, fontweight='bold')
        ax2.set_title('Box Plot with Outlier Detection', fontsize=12, fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        
        plt.suptitle(f'NSDWQ Compliance Analysis: {parameter_column}', 
                    fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        filename = f'NSDWQ_{parameter_column.replace(" ", "_")}_distribution.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✅ Saved NSDWQ distribution plot: {filename}")
        plt.show()
    
    def plot_location_comparison(self, df, parameter_column, location_column):
        """Compare parameter across Nigerian locations with NSDWQ compliance"""
        if location_column not in df.columns:
            print(f"⚠️ Warning: Location column '{location_column}' not found")
            return
        
        top_locations = df[location_column].value_counts().head(10).index
        df_subset = df[df[location_column].isin(top_locations)]
        
        plt.figure(figsize=(14, 7))
        
        sns.boxplot(data=df_subset, x=location_column, y=parameter_column, 
                   palette='viridis', width=0.8)
        
        for standard_name, (min_val, max_val) in self.nsdwq_standards.items():
            if standard_name.lower() in parameter_column.lower():
                plt.axhline(y=min_val, color='darkgreen', linestyle='--', 
                           linewidth=2, alpha=0.7, label=f'NSDWQ Min: {min_val}')
                if max_val != float('inf'):
                    plt.axhline(y=max_val, color='darkgreen', linestyle='--', 
                               linewidth=2, alpha=0.7, label=f'NSDWQ Max: {max_val}')
        
        plt.title(f'{parameter_column} by Nigerian Location - NSDWQ Compliance', 
                 fontsize=14, fontweight='bold', pad=20)
        plt.xlabel('Location', fontsize=12, fontweight='bold')
        plt.ylabel(parameter_column, fontsize=12, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.legend(loc='best')
        plt.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        filename = f'NSDWQ_{parameter_column.replace(" ", "_")}_locations.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✅ Saved NSDWQ location comparison plot: {filename}")
        plt.show()
    
    def generate_nigerian_report(self, parameter_column, date_column=None, location_column=None):
        """Generate comprehensive NSDWQ-compliant report"""
        print("\n" + "="*70)
        print(f"🇳🇬 GENERATING NSDWQ COMPLIANCE REPORT: {parameter_column}")
        print("="*70)
        
        # Clean data
        df = self.clean_data(parameter_column, date_column, location_column)
        
        # Analyze with NSDWQ compliance
        analysis_results = self.analyze_parameter(df, parameter_column)
        
        # Create visualizations
        self.plot_distribution(df, parameter_column, analysis_results)
        
        if date_column and date_column in df.columns:
            self.plot_trends(df, parameter_column, date_column)
        
        if location_column and location_column in df.columns:
            self.plot_location_comparison(df, parameter_column, location_column)
        
        # Generate insights
        print(f"\n{'='*70}")
        print("💡 NIGERIAN WATER QUALITY INSIGHTS & RECOMMENDATIONS")
        print(f"{'='*70}")
        
        compliance_rate = analysis_results.get('compliance_rate', 0)
        violations = analysis_results.get('violations', 0)
        status = analysis_results.get('status', 'Unknown')
        
        if violations > 0:
            print(f"🚨 URGENT ACTION REQUIRED: {violations} samples violate NSDWQ standards")
            
            if 'Iron' in parameter_column:
                print(f"   🔧 RECOMMENDATION: Install iron removal systems")
            elif 'E_coli' in parameter_column or 'Coliforms' in parameter_column:
                print(f"   💀 CRITICAL HEALTH ALERT: Microbiological contamination")
            elif 'Lead' in parameter_column:
                print(f"   ☠️  TOXIC CONTAMINATION: Lead exposure risk")
        else:
            print(f"✅ GOOD NEWS: All samples meet Nigerian standards")
        
        print(f"\n📊 Overall Assessment: {status}")
        print(f"   Compliance Rate: {compliance_rate:.1f}%")
        
        print(f"\n{'='*70}")
        print("✅ NSDWQ REPORT COMPLETE")
        print(f"{'='*70}")
        
        return analysis_results


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    print("="*70)
    print("🌊 NIGERIAN WATER QUALITY MONITORING SYSTEM 🌊")
    print("🚀 Powered by NSDWQ Standards (NIS 554) - Standards Organisation of Nigeria")
    print("="*70)
    
    try:
        # Initialize analyzer
        analyzer = NigerianWaterQualityAnalyzer('nigerian_water_samples.csv')
        
        # Explore data
        columns = analyzer.explore_data()
        
        print(f"\n{'='*70}")
        print("🎯 PRIORITIZING NIGERIA'S MOST CRITICAL WATER PARAMETERS")
        print(f"{'='*70}")
        
        # Priority parameters to analyze
        parameters_to_analyze = [
            ('Iron', '0.3 mg/L maximum', 'Critical for Nigerian groundwater safety'),
            ('E_coli', '0 CFU/100ml', 'Public health indicator'),
            ('pH', '6.5 - 8.5', 'Corrosion and health implications')
        ]
        
        successful_analyses = 0
        
        for idx, (param, standard, description) in enumerate(parameters_to_analyze, 1):
            print(f"\n{'-'*70}")
            print(f"{idx}️⃣ {param.upper().replace('_', ' ')} ANALYSIS - {description}")
            print(f"   🎯 NSDWQ Standard: {standard}")
            print(f"{'-'*70}")
            
            try:
                analyzer.generate_nigerian_report(
                    parameter_column=param,
                    date_column='Date',
                    location_column='Location'
                )
                successful_analyses += 1
                print(f"✅ {param} analysis completed successfully!")
            except Exception as e:
                print(f"❌ Error analyzing {param}: {e}")
                print(f"⚠️  Skipping {param} and continuing with next parameter...")
                continue
        
        print(f"\n{'='*70}")
        print("🎯 PROJECT COMPLETION SUMMARY")
        print(f"{'='*70}")
        print(f"✅ Successfully analyzed {successful_analyses} out of 3 water quality parameters")
        if successful_analyses == 3:
            print("✅ Generated 9 NSDWQ-compliant visualization charts")
            print("✅ All reports completed successfully")
        elif successful_analyses > 0:
            print(f"⚠️  {3 - successful_analyses} parameter(s) failed - check errors above")
            print(f"✅ Generated {successful_analyses * 3} visualization charts")
        print("\n✨ Perfect for your CV and scholarship applications!")
        
    except Exception as e:
        print(f"\n❌ Critical error occurred: {e}")
        print("\n💡 TROUBLESHOOTING:")
        print("   1. Ensure 'nigerian_water_samples.csv' exists")
        print("   2. Verify column names match: Iron, E_coli, pH, etc.")
        print("   3. Check all libraries are installed")