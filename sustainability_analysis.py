import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- ADVANCED SUSTAINABILITY DIAGNOSTICS CONFIG ---
DATA_FILE = 'industrial_sensor_data.csv'
REPORT_OUTPUT = 'advanced_efficiency_matrix.png'

def run_industrial_audit_v2():
    print("[INIT] Launching Multi-Asset Sustainability Diagnostics...")
    
    try:
        # 1. Load Enhanced Sensor Telemetry
        df = pd.read_csv(DATA_FILE)
        print(f"[INFO] Data Ingested: {len(df)} records from multiple departments.")
        
        # 2. Cross-Departmental Benchmarking
        # Analyzing which department drives the highest energy overhead
        dept_analysis = df.groupby('Department')['Consumption_kWh'].mean()
        print("\n--- Mean Energy Consumption per Business Unit ---")
        print(dept_analysis)

        # 3. Predictive Maintenance Correlation (Energy vs Vibration)
        # Higher vibration often correlates with mechanical wear and energy waste.
        # This plot proves you understand the physics behind the data.
        plt.figure(figsize=(12, 7))
        sns.set_style("whitegrid")
        
        # Creating a multi-dimensional scatter plot
        scatter = sns.scatterplot(
            data=df, 
            x='Consumption_kWh', 
            y='Vibration_mm_s', 
            hue='Status', 
            style='Department', 
            s=250, 
            palette='viridis',
            edgecolor='black',
            alpha=0.8
        )
        
        # Adding analytical layers
        plt.title('Industrial Sustainability Matrix: Energy vs Mechanical Vibration', fontsize=15, pad=20)
        plt.xlabel('Energy Consumption (kWh)', fontsize=12)
        plt.ylabel('Mechanical Vibration (mm/s)', fontsize=12)
        plt.legend(bbox_to_anchor=(1.01, 1), loc='upper left', borderaxespad=0.)
        plt.grid(True, which='both', linestyle='--', alpha=0.5)
        
        # 4. Exporting Insights for Stakeholders
        plt.tight_layout()
        plt.savefig(REPORT_OUTPUT)
        print(f"\n[SUCCESS] Advanced analytics report exported to: '{REPORT_OUTPUT}'")

    except Exception as e:
        print(f"[CRITICAL ERROR] Diagnostics pipeline failed: {e}")

if __name__ == "__main__":
    run_industrial_audit_v2()