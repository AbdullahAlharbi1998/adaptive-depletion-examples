import openmc.deplete

from depletion.simulation_directory.pwr.pwr_burnup_steps import burnup


import numpy as np
import matplotlib.pyplot as plt
nuclide = 'Am244'
transport_trigger_steps = [
    2, 4, 7, 8, 9, 15, 17, 22, 24, 25, 26, 30, 32, 35, 37, 38, 40, 42,
    48, 49, 54, 55, 57, 58, 59, 62, 63, 66, 68, 69, 70, 71, 75, 79, 80,
    83, 84, 87, 88, 89, 91, 93, 96
]

cumulative_intervals = range(0, 101)
differential_intervals = range(0, 100)
res_1 = openmc.deplete.Results('depletion_results_0tolerance_1.h5')
res_2 = openmc.deplete.Results('depletion_results_0tolerance_2.h5')
segment_1 = res_1.get_atoms('1', nuclide, nuc_units= 'atom/cm3')[1]
segment_2 = res_2.get_atoms('1', nuclide, nuc_units= 'atom/cm3')[1]
coupled_concentration = np.hstack((segment_1, segment_2[1:]))

fig, ax = plt.subplots(figsize=(8, 5), dpi= 1000)

plt.plot(burnup, coupled_concentration[1:])

for x in transport_trigger_steps:
    if x == transport_trigger_steps[0]:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7, label= 'Transport triggered')
    else:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7)
#plt.xlim(39.35, 40.35)
plt.xlabel('Burnup (MWd/kg)')
plt.ylabel('atoms/cm3')
plt.title(nuclide)
plt.show()