
# Droplet Microfluidics Calculator
# Version 1.0

def reynolds_number(rho, velocity, diameter, viscosity):
    return (rho * velocity * diameter) / viscosity


def capillary_number(viscosity, velocity, surface_tension):
    return (viscosity * velocity) / surface_tension


def flow_rate_ratio(q_disperse, q_continuous):
    return q_disperse / q_continuous


def viscosity_ratio(mu_disperse, mu_continuous):
    return mu_disperse / mu_continuous


print("DROPLET MICROFLUIDICS CALCULATOR")

# Example input values
rho = 1000       # kg/m3
velocity = 0.012 # m/s
diameter = 0.0002 # m
viscosity = 0.001 # Pa.s
surface_tension = 0.008 # N/m

Re = reynolds_number(rho, velocity, diameter, viscosity)
Ca = capillary_number(viscosity, velocity, surface_tension)

print("Reynolds Number:", Re)
print("Capillary Number:", Ca)

print("Flow Rate Ratio:", flow_rate_ratio(0.05, 0.1))
print("Viscosity Ratio:", viscosity_ratio(0.001, 0.00134))
