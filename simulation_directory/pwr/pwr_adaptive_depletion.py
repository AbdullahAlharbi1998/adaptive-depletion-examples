import openmc.deplete
import openmc

from pwr_burnup_steps import timesteps, power, energy_groups
from pwr_model import pwr_model, uo2


openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"

chain_file = '/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/chain_endfb71_pwr.xml'

instance = openmc.deplete.AdaptiveDepletion(chain_file=chain_file,
                             inventory_deviation_tolerance=1)

instance.deplete(model=pwr_model, material_to_deplete=uo2, timesteps=timesteps,
                 power=power, timestep_units= 's', energies=energy_groups, alpha= 1)