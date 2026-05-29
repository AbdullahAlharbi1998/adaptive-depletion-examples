from functools import reduce
import numpy as np
import matplotlib.pyplot as plt
from IPython.core.pylabtools import figsize

import openmc

ecco = openmc.mgxs.GROUP_STRUCTURES['ECCO-33']
vitaminj = openmc.mgxs.GROUP_STRUCTURES['VITAMIN-J-175']

energy_groups = reduce(np.union1d, (ecco, vitaminj))

sp = openmc.StatePoint('statepoint.SFR_BOL.h5')

tally = sp.get_tally(scores=['flux'])
flux = tally.get_slice(['flux']).mean.ravel()
normalized_flux = flux/np.max(flux)
#print(flux.mean.ravel())

fig, ax = plt.subplots(dpi= 1000, figsize=(8, 5))

ax.plot(energy_groups[:-1], normalized_flux/np.diff(energy_groups), label='BOL')

sp = openmc.StatePoint('statepoint.SFR_EOL.h5')

tally = sp.get_tally(scores=['flux'])
flux = tally.get_slice(['flux']).mean.ravel()
normalized_flux = flux/np.max(flux)

ax.plot(energy_groups[:-1], normalized_flux/np.diff(energy_groups), label='EOL')
ax.set_xlim(750,6.0e06)
ax.set_ylim(1.0e-7, 3.5e-4)
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xticks([1e3, 1e4, 1e5, 1e6])
ax.set_xlabel('Energy (eV)')
ax.set_ylabel('Normalized Neutron Flux')
ax.grid(alpha=0.5)
ax.legend(loc='best', fontsize='large')

fig.tight_layout()
plt.show()