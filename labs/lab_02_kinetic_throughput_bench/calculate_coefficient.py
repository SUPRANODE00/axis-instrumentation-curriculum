import os

LOG_FILE = 'assets/data_logs/master_telemetry.log'
# Normalization constant for kinetic conversion (based on system throughput)
NORM_CONSTANT = 0.0185 

def calculate_kinetic_coefficient():
    if not os.path.exists(LOG_FILE):
        print(f"Error: {LOG_FILE} not found. Run aggregation first.")
        return

    try:
        with open(LOG_FILE, 'r') as f:
            lines = f.readlines()
            
        # Parse oscillation values (phi) from the second column
        values = [float(line.split(':')[1]) for line in lines if ':' in line]
        
        if not values:
            print("No valid telemetry data found.")
            return

        # Calculate Mean Throughput Density (phi)
        phi_avg = sum(values) / len(values)
        
        # Calculate Kinetic Modulation Coefficient (kappa)
        # Formula: kappa = phi * NORM_CONSTANT
        kappa = phi_avg * NORM_CONSTANT
        
        print(f"--- Axis Instrumentation Analysis ---")
        print(f"Mean Throughput (phi): {phi_avg:.2f}")
        print(f"Kinetic Modulation Coefficient (kappa): {kappa:.4f}")
        
    except Exception as e:
        print(f"Calculation Error: {e}")

if __name__ == "__main__":
    calculate_kinetic_coefficient()
