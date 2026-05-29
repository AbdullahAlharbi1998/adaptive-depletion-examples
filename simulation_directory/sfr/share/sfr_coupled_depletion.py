import openmc
import openmc.deplete as deplete
from sfr_burnup_steps import timesteps, power
from sfr_model import sfr_model

# configure cross sections
openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"

# configure depletion chain
chain_file = '/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/chain_endfb71_pwr.xml'

# create an instance of the operator of the depletion
op = deplete.CoupledOperator(sfr_model, chain_file=chain_file)

# Perform simulation using the predictor algorithm
integrator = openmc.deplete.AdaptiveIntegrator(op, timesteps=timesteps, power=power, nwid_tolerance= 9)
integrator.integrate()