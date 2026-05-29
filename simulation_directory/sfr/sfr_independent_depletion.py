import openmc.deplete as deplete
from openmc.deplete import MicroXS

from sfr_burnup_steps import timesteps, power
from sfr_model import sfr_model, u_tru_10zr

import numpy as np

# sfr_model.settings.particles = 20_000

"""
flux, sigma = deplete.get_microxs_and_flux(sfr_model, domains=[u_tru_10zr], chain_file='/home/eastdusty/openmc_env/share/data/endfb80/endfb-viii.0-hdf5/chain_endfb80_sfr.xml')

np.save("fluxes_temp_sfr.npy", flux)
microxs = sigma[0]

microxs.to_csv("microxs_temp_sfr.csv")
"""

flux = np.load("flux_1.npy")
sigma = [MicroXS.from_csv("microxs_1.csv")]


op = deplete.IndependentOperator([u_tru_10zr], flux, sigma, chain_file='/home/eastdusty/openmc_env/share/data/endfb80/endfb-viii.0-hdf5/chain_endfb80_sfr.xml')

integrator = deplete.PredictorIntegrator(operator=op, power=power, timesteps=timesteps)
integrator.integrate()


'''
nuclides = ['U234', 'U235', 'U236', 'U238', 'Np237', 'Pu236', 'Pu238','Pu239',
'Pu240', 'Pu241', 'Pu242', 'Am241', 'Am242_m1', 'Am243', 'Cm242', 'Cm243',
'Cm244', 'Cm245', 'Cm246']

initial_mass = 0

final_mass = 0


res = deplete.Results('depletion_results.h5')

for nuc in nuclides:
    m = res.get_mass('1', nuc)[1][0]
    initial_mass += m

for nuc in nuclides:
    m = res.get_mass('1', nuc)[1][-1]
    final_mass += m

print('fraction= ', final_mass/initial_mass)

mat = res.export_to_materials(0)

sfr_model.materials = mat

sfr_model.run()
'''