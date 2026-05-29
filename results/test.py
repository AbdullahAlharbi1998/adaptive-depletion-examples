import matplotlib.pyplot as plt
import numpy as np

import openmc.deplete

res_1 = openmc.deplete.Results('depletion_results_0tolerance_1.h5')
res_2 = openmc.deplete.Results('depletion_results_0tolerance_2.h5')
res_3 = openmc.deplete.Results('depletion_results_pwr_coupled.h5')

coupled_concentration = res_3.get_mass('1', 'U233')[1]
segment_1 = res_1.get_mass('1', 'U233')[1]
segment_2 = res_2.get_mass('1', 'U233')[1]

independent_concentration = np.hstack((segment_1, segment_2[1:]))
intervals = range(1, 102)

print(coupled_concentration)
print(independent_concentration)

difference = ((independent_concentration - coupled_concentration) / coupled_concentration) * 100

plt.plot(intervals, difference)
plt.ylim(-5, 5)
plt.grid(True)
plt.show()