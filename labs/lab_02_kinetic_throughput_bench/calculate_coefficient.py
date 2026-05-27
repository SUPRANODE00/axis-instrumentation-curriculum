import os
import matplotlib.pyplot as plt

# Configuration
LOG_FILE = 'assets/data_logs/master_telemetry.log'
OUTPUT_GRAPH = 'assets/data_logs/kappa_fluctuation.png'
NORM_CONSTANT = 0.0185 

def calculate_kappa(phi):
    """Calculates the Kinetic Modulation Coefficient."""
    return phi * NORM_CONSTANT

def process_data():
    # 1. Ensure the output directory exists
    os.makedirs(os.path.dirname(OUTPUT_GRAPH), exist_ok=True)

    if not os.path.exists(LOG_FILE):
        print(f"Error: {LOG_FILE} not found. Please run aggregation first.")
        return

    # 2. Parse the data
    with open(LOG_FILE, 'r') as f:
        lines = f.readlines()
    
    timestamps = []
    kappas = []
    
    for line in lines:
        if ':' in line:
            parts = line.split(':')
            timestamp = parts[0]
            phi = float(parts[1])
            kappa = calculate_kappa(phi)
            
            timestamps.append(timestamp)
            kappas.append(kappa)
    
    if not kappas:
        print("No valid data points found to process.")
        return

    # 3. Output Analysis
    phi_avg = sum([k / NORM_CONSTANT for k in kappas]) / len(kappas)
    print(f"--- Axis Instrumentation Analysis ---")
    print(f"Mean Throughput (phi): {phi_avg:.2f}")
    print(f"Kinetic Modulation Coefficient (kappa): {kappas[-1]:.4f}")

    # 4. Generate Graph
    plt.figure(figsize=(10, 5))
    plt.plot(timestamps, kappas, marker='o', linestyle='-', color='b')
    plt.title('Kinetic Modulation Coefficient (kappa) over Time')
    plt.xlabel('Sync Timestamp')
    plt.ylabel('kappa')
    plt.grid(True)
    
    plt.savefig(OUTPUT_GRAPH)
    print(f"Graph successfully saved to {OUTPUT_GRAPH}")

if __name__ == "__main__":
    process_data()
