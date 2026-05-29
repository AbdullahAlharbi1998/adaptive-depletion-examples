import math
import openmc
import openmc.deplete as deplete
import numpy as np
from sfr_burnup_setup import timesteps, power

# configure cross sections
openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"

# configure depletion chain
chain_file = '/home/eastdusty/openmc_env/share/data/endfb80/endfb-viii.0-hdf5/chain_endfb80_pwr.xml'

# set volume, mass, and density of depletable material
volume = math.pi * 0.39218 * 365.76 # cm^3
density = 10.29769 # g/cm^3
mass = volume * density # grams

u235_mass = (mass/1000) * 0.02116130481 # kg

# create an instance of pwr_pin cell model
model = openmc.examples.pwr_pin_cell()

# set volume of pin cell (required for depletion calculation)
model.materials[0].volume = volume

# set transport settings
model.settings.batches = 535
model.settings.inactive = 35
model.settings.particles = 1000

# create an instance of the operator of the depletion
op = deplete.CoupledOperator(model, chain_file=chain_file)

burnup_cum = np.array([
    0.1, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0,
    12.5, 15.0, 17.5, 20.0, 22.5, 25.0, 27.5, 30.0, 32.5, 35.0, 37.5,
    40.0, 42.5, 45.0, 47.5, 50.0
])
burnup = np.diff(burnup_cum, prepend=0.0)
#power = 174  # W/cm

# Perform simulation using the predictor algorithm
integrator = openmc.deplete.PredictorIntegrator(op, timesteps=timesteps, power=power)
integrator.integrate()