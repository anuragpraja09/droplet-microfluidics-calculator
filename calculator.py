
# DROPLET MICROFLUIDICS CALCULATOR
# Version 2.0

print("=" * 45)
print("     DROPLET MICROFLUIDICS CALCULATOR")
print("=" * 45)

# User inputs
rho = float(input("Enter density (kg/m3): "))
velocity = float(input("Enter velocity (m/s): "))
diameter = float(input("Enter characteristic diameter (m): "))
viscosity = float(input("Enter continuous phase viscosity (Pa.s): "))
surface_tension = float(input("Enter interfacial tension (N/m): "))

q_disperse = float(input("Enter dispersed phase flow rate: "))
q_continuous = float(input("Enter continuous phase flow rate: "))

mu_disperse = float(input("Enter dispersed phase viscosity (Pa.s): "))
mu_continuous = float(input("Enter continuous phase viscosity (Pa.s): "))

# Calculations
Re = (rho * velocity * diameter) / viscosity
Ca = (viscosity * velocity) / surface_tension

Q_ratio = q_disperse / q_continuous
lambda_ratio = mu_disperse / mu_continuous

# Results
print("\n========== CALCULATION RESULTS ==========")

print(f"Reynolds Number (Re): {Re:.4f}")
print(f"Capillary Number (Ca): {Ca:.6f}")
print(f"Flow Rate Ratio: {Q_ratio:.4f}")
print(f"Viscosity Ratio (Lambda): {lambda_ratio:.4f}")

print("=" * 45)
print("Calculation completed successfully!")
