import openmc
from openmc.deplete import Results
from sfr_burnup_steps import energy_groups
import matplotlib.pyplot as plt
import numpy as np
from sfr_model import sfr_model

'''
with openmc.StatePoint('statepoint.220.h5') as sp:
    flux_tally = sp.get_tally(name= 'tally')

flux = flux_tally.get_slice(scores=['flux']).mean.ravel()
print(flux)
plt.plot(energy_groups[0:487], flux)
plt.xscale('log')
plt.yscale('log')
plt.show()
'''

res = Results('depletion_results.h5')

nuclides = ['U234', 'U235', 'U236', 'U238', 'Np237', 'Pu236', 'Pu238','Pu239',
'Pu240', 'Pu241', 'Pu242', 'Am241', 'Am242_m1', 'Am243', 'Cm242', 'Cm243',
'Cm244', 'Cm245', 'Cm246']

initial_mass = 0

final_mass = 0

for nuc in nuclides:
    m = res.get_mass('1', nuc)[1][0]
    initial_mass += m

for nuc in nuclides:
    m = res.get_mass('1', nuc)[1][-1]
    final_mass += m

print('fraction= ', final_mass/initial_mass)

mat = res.export_to_materials(-1)

sfr_model.materials = mat

sfr_model.run()
