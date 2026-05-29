from functools import reduce
import numpy as np
import matplotlib.pyplot as plt

import openmc


magnox = openmc.mgxs.GROUP_STRUCTURES['MPACT-69']
shem = openmc.mgxs.GROUP_STRUCTURES['SHEM-361']
casmo = openmc.mgxs.GROUP_STRUCTURES['CASMO-70']

energy_groups = reduce(np.union1d, (magnox, shem, casmo))

sp = openmc.StatePoint('statepoint.PWR_BOL.h5')

tally = sp.get_tally(scores=['flux'])
bol_flux = tally.get_slice(['flux']).mean.ravel()
modified_bol_flux = bol_flux/np.diff(energy_groups)
normalized_flux = modified_bol_flux/np.sum(modified_bol_flux)
#print(flux.mean.ravel())

fig, ax = plt.subplots(dpi= 1000, figsize=(8, 5))
ax.plot(energy_groups[:-1], normalized_flux, label='BOL', color='C0')

sp = openmc.StatePoint('statepoint.PWR_EOL.h5')

tally = sp.get_tally(scores=['flux'])
eol_flux = tally.get_slice(['flux']).mean.ravel()
modified_eol_flux = eol_flux/np.diff(energy_groups)
normalized_flux = modified_eol_flux/np.sum(modified_eol_flux)

ax.plot(energy_groups[:-1], normalized_flux, label='EOL', color= 'C1')
ax.set_ylim(1.0e-9, 1.0e-3)
ax.set_xlim(0.9, 5.0e6)
ax.set_xlabel('Energy (eV)')
ax.set_ylabel('Normalized Neutron Flux')
ax.set_xscale('log')
ax.set_yscale('log')
ax.grid(alpha=0.5)
ax.legend(loc='best', fontsize='large')

fig.tight_layout()
plt.show()