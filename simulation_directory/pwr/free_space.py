import openmc
import openmc.lib
import openmc.deplete
from UFTR.GitHub_Repository.depletion.depletion_post_processing import TRACKED_NUCLIDES_LIST
from pwr_model import uo2
from simulation_directory.pwr.pwr_model import pwr_model

results = openmc.deplete.Results('depletion_results.h5')

concentrations = []

for nuc in TRACKED_NUCLIDES_LIST:
    concentrations.append(results.get_atoms(uo2, nuc, nuc_units= 'atom/b-cm')[1][5])

openmc.lib.init()
mat = openmc.lib.materials[1]
mat.set_densities(nuclides=TRACKED_NUCLIDES_LIST, densities=concentrations)

print(pwr_model.materials)

pwr_model.run()