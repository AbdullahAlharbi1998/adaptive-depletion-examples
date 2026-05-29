import matplotlib.pyplot as plt
import numpy as np
import openmc.deplete

nuclide = 'U235'
segments = ['depletion_results_pwr_segment_1.h5', 'depletion_results_pwr_segment_2.h5',
            'depletion_results_pwr_segment_3.h5', 'depletion_results_pwr_segment_4.h5',
            'depletion_results_pwr_segment_5.h5', 'depletion_results_pwr_segment_6.h5',
            'depletion_results_pwr_segment_7.h5', 'depletion_results_pwr_segment_8.h5',
            'depletion_results_pwr_segment_9.h5', 'depletion_results_pwr_segment_10.h5',
            'depletion_results_pwr_segment_11.h5', 'depletion_results_pwr_segment_12.h5',
            'depletion_results_pwr_segment_13.h5', 'depletion_results_pwr_segment_14.h5',
            'depletion_results_pwr_segment_15.h5', 'depletion_results_pwr_segment_16.h5',
            'depletion_results_pwr_segment_17.h5', 'depletion_results_pwr_segment_18.h5',
            'depletion_results_pwr_segment_19.h5', 'depletion_results_pwr_segment_20.h5',
            'depletion_results_pwr_segment_21.h5', 'depletion_results_pwr_segment_22.h5',
            'depletion_results_pwr_segment_23.h5', 'depletion_results_pwr_segment_24.h5',
            'depletion_results_pwr_segment_25.h5', 'depletion_results_pwr_segment_26.h5',
            'depletion_results_pwr_segment_27.h5', 'depletion_results_pwr_segment_28.h5',
            'depletion_results_pwr_segment_29.h5', 'depletion_results_pwr_segment_30.h5',
            'depletion_results_pwr_segment_31.h5']

temp_results_collection = []
def get_isotope_evolution(isotope, files_collection):
    for segment in files_collection:
        if segment == files_collection[0]:
            result = openmc.deplete.Results(segment)
            temp_results_collection.append(result.get_mass('1', isotope)[1][:-1])

        elif segment == files_collection[-1]:
            result = openmc.deplete.Results(segment)
            temp_results_collection.append(result.get_mass('1', isotope)[1][1:])

        else:
            result = openmc.deplete.Results(segment)
            temp_results_collection.append(result.get_mass('1', isotope)[1][1:-1])

    results_collection = [item for sublist in temp_results_collection for item in sublist]
    return results_collection

results_collection = get_isotope_evolution(nuclide, segments)
results_2 = openmc.deplete.Results('depletion_results_pwr_coupled.h5')
concentration = results_2.get_mass('1', nuclide)[1]

print('adaptive concentrations: ', results_collection)
print('\ncoupled concentrations: ', concentration)
intervals = range(0,101)

errors = ((results_collection - concentration) / concentration) * 100
for i, error in enumerate(errors):
    print(f'{i}: {error}')

plt.plot(intervals, errors)
plt.title(nuclide)
plt.show()