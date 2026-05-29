import openmc
import openmc.deplete as deplete
from openmc.deplete import MicroXS

import numpy as np
from math import pi

from pwr_burnup_steps import timesteps, power, energy_groups
from pwr_model import pwr_model, uo2

openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"

chain_file = '/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/chain_endfb71_pwr.xml'

results = openmc.deplete.Results('depletion_results.h5')


'''
pwr_model.materials = results.export_to_materials(8)
print(results.get_mass('1', 'Pu239')[1][8])
print(pwr_model.materials[0])

flux = np.load("independent_fluxes_pwr_step_8.npy")
sigma = [MicroXS.from_csv("independent_microxs_pwr_step_8.csv")]
pwr_model.settings.particles = 5000
chain_file='/home/eastdusty/openmc_env/share/data/endfb80/endfb-viii.0-hdf5/chain_endfb80_pwr.xml'


np.save("fluxes_temp_pwr.npy", flux)
microxs = sigma[0]

microxs.to_csv("microxs_temp_pwr.csv")
'''
'''
flux, sigma = deplete.get_microxs_and_flux(pwr_model, [pwr_model.materials[0]], chain_file=chain_file, energies=energy_groups)

np.save("independent_fluxes_pwr_step_8.npy", flux)

microxs = sigma[0]
microxs.to_csv("independent_microxs_pwr_step_8.csv")

print(flux, sigma, microxs)
print(len(flux[0]))

op = deplete.IndependentOperator([pwr_model.materials[0]], flux, sigma, chain_file=chain_file)

integrator = deplete.PredictorIntegrator(operator=op, power=[power[25], power[26]], timesteps=[timesteps[25], timesteps[26]])
integrator.integrate()
'''
coupled_res = openmc.deplete.Results('depletion_results_pwr_coupled.h5')

previous_results = openmc.deplete.Results('depletion_results_pwr_adaptive_case_1.h5')

adaptive_res1 = openmc.deplete.Results('depletion_results_pwr_segment_1.h5')
adaptive_res2 = openmc.deplete.Results('depletion_results_pwr_segment_2.h5')
adaptive_res3 = openmc.deplete.Results('depletion_results_pwr_segment_3.h5')
adaptive_res4 = openmc.deplete.Results('depletion_results_pwr_segment_4.h5')
adaptive_res5 = openmc.deplete.Results('depletion_results_pwr_segment_5.h5')
adaptive_res6 = openmc.deplete.Results('depletion_results_pwr_segment_6.h5')
adaptive_res7 = openmc.deplete.Results('depletion_results_pwr_segment_7.h5')
adaptive_res8 = openmc.deplete.Results('depletion_results_pwr_segment_8.h5')
adaptive_res9 = openmc.deplete.Results('depletion_results_pwr_segment_9.h5')
adaptive_res10 = openmc.deplete.Results('depletion_results_pwr_segment_10.h5')
adaptive_res11 = openmc.deplete.Results('depletion_results_pwr_segment_11.h5')
adaptive_res12 = openmc.deplete.Results('depletion_results_pwr_segment_12.h5')

coupled_concentration = coupled_res.get_mass('1', 'U235')[1]

previous_concentration = previous_results.get_mass('1', 'U235')[1]

modified_concentration = results.get_mass('1', 'U235')[1]

adaptive_concentration1 = adaptive_res1.get_mass('1', 'U235')[1]
adaptive_concentration2 = adaptive_res2.get_mass('1', 'U235')[1]
adaptive_concentration3 = adaptive_res3.get_mass('1', 'U235')[1]
adaptive_concentration4 = adaptive_res4.get_mass('1', 'U235')[1]
adaptive_concentration5 = adaptive_res5.get_mass('1', 'U235')[1]
adaptive_concentration6 = adaptive_res6.get_mass('1', 'U235')[1]
adaptive_concentration7 = adaptive_res7.get_mass('1', 'U235')[1]
adaptive_concentration8 = adaptive_res8.get_mass('1', 'U235')[1]
adaptive_concentration9 = adaptive_res9.get_mass('1', 'U235')[1]
adaptive_concentration10 = adaptive_res10.get_mass('1', 'U235')[1]
adaptive_concentration11 = adaptive_res11.get_mass('1', 'U235')[1]
adaptive_concentration12 = adaptive_res12.get_mass('1', 'U235')[1]

print('coupled:', coupled_concentration)
print('\nprevious_concentration:', previous_concentration)
print('\nadaptive segment 1:', adaptive_concentration1)
print('\nadaptive segment 2:', adaptive_concentration2)
print('\nadaptive segment 3:', adaptive_concentration3)
print('\nadaptive segment 4:', adaptive_concentration4)
print('\nadaptive segment 5:', adaptive_concentration5)
print('\nadaptive segment 6:', adaptive_concentration6)
print('\nadaptive segment 7:', adaptive_concentration7)
print('\nadaptive segment 8:', adaptive_concentration8)
print('\nadaptive segment 9:', adaptive_concentration9)
print('\nadaptive segment 10:', adaptive_concentration10)
print('\nadaptive segment 11:', adaptive_concentration11)
print('\nadaptive segment 12:', adaptive_concentration12)
print('\nnew method (reject and redo i): ',modified_concentration)
'''
print(f'coupled: {coupled_concentration}\nadaptive: {adaptive_concentration}\nprevious: {previous_concentration} ')
res = deplete.Results('depletion_results.h5')

mat = res.export_to_materials(-1)

pwr_model.materials = mat

pwr_model.run()

u235 = res.get_mass('1', 'U235')[1]
print(u235, '\n')
print(len(u235))

print('fraction= ', u235[-1]/u235[0])

coupled: [0.00000000e+00  9.47525551e-07  3.29606795e+00  3.30065497e+00  3.36488650e+00 
          3.36544656e+00  3.37306509e+00  3.37037323e+00  3.50981404e+00  5.18627920e+00]
'''