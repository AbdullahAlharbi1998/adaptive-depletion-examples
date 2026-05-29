import openmc.deplete
import openmc

from sfr_burnup_steps import timesteps, power, energy_groups
from sfr_model import sfr_model, u_tru_10zr


openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"

chain_file = '/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/chain_endfb71_sfr.xml'

instance = openmc.deplete.AdaptiveDepletion(chain_file=chain_file,
                             inventory_deviation_tolerance=6)

instance.deplete(model=sfr_model, material_to_deplete=u_tru_10zr, timesteps=timesteps,
                 power=power, timestep_units= 's', energies=energy_groups, alpha= 1)