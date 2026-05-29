from IPython.core.pylabtools import figsize

import openmc.deplete as deplete
import numpy as np
import matplotlib.pyplot as plt
from math import ceil


def find_max(list1, list2):
    merged_list = []

    for i, j in zip(list1, list2):
        merged_list.append(abs(i))
        merged_list.append(abs(j))
    print(merged_list)
    return max(merged_list)


COUPLED_RESULTS_FILE = 'depletion_results_sfr_coupled.h5'

ADAPTIVE_RESULTS_FILE = 'depletion_results_sfr_adaptive.h5'

INDEPENDENT_RESULTS_FILE = 'depletion_results_sfr_independent#.h5'


ACTINIDES = ["U234","U235","U236","U238","U239","Np237","Np239",
             "Pu238","Pu239","Pu240","Pu241","Pu242","Am241","Am242", 'Am242_m1',
             "Am243","Am244","Cm242","Cm243","Cm244","Cm245","Cm246"]

FISSION_PRODUCTS = ["Kr85","Sr90","Y90","Zr93","Mo95","Mo97","Tc99","Tc99_m1","Ru101",
                    "Ru106","Rh103","Pd105","Pd107","Ag109","Te132","I129",
                    "I131","Xe131","Xe135","Cs133","Cs134","Cs135","Cs137",
                    "La139","Ce142","Nd143","Nd145","Pm147","Sm149","Sm151"]


print_ACTINIDES = ["²³⁴U", "²³⁵U", "²³⁶U", "²³⁸U", "²³⁹U", "²³⁷Np", "²³⁹Np",
                   "²³⁸Pu", "²³⁹Pu", "²⁴⁰Pu", "²⁴¹Pu", "²⁴²Pu", "²⁴¹Am", "²⁴²Am", "²⁴²ᵐAm",
                   "²⁴³Am", "²⁴⁴Am", "²⁴²Cm", "²⁴³Cm", "²⁴⁴Cm", "²⁴⁵Cm", "²⁴⁶Cm"]

print_FISSION_PRODUCTS = ["⁸⁵Kr", "⁹⁰Sr", "⁹⁰Y", "⁹³Zr", "⁹⁵Mo", "⁹⁷Mo", "⁹⁹Tc", "⁹⁹ᵐTc", "¹⁰¹Ru",
                          "¹⁰⁶Ru", "¹⁰³Rh", "¹⁰⁵Pd", "¹⁰⁷Pd", "¹⁰⁹Ag", "¹³²Te", "¹²⁹I",
                          "¹³¹I", "¹³¹Xe", "¹³⁵Xe", "¹³³Cs", "¹³⁴Cs", "¹³⁵Cs", "¹³⁷Cs",
                          "¹³⁹La", "¹⁴²Ce", "¹⁴³Nd", "¹⁴⁵Nd", "¹⁴⁷Pm", "¹⁴⁹Sm", "¹⁵¹Sm"]

def plot(coupled_file, adaptive_file, independent_file, nuclides):

    res_coupled = deplete.Results(coupled_file)
    res_adaptive = deplete.Results(adaptive_file)
    res_independent = deplete.Results(independent_file)

    print(res_coupled.get_mass('1', 'U233')[1][-12])

    reference_EOL = []
    adaptive_EOL = []
    independent_EOL = []

    step = len((res_coupled.get_mass('1', nuclides[0])[1])) - 1
    for nuc in nuclides:

        reference_EOL.append(res_coupled.get_mass('1', nuc)[1][-1])
        adaptive_EOL.append(res_adaptive.get_mass('1', nuc)[1][-1])
        independent_EOL.append(res_independent.get_mass('1', nuc)[1][-1])

    reference_EOL = np.array(reference_EOL)
    adaptive_EOL = np.array(adaptive_EOL)
    independent_EOL = np.array(independent_EOL)

    print(reference_EOL)
    print(adaptive_EOL)
    print(independent_EOL)

    adaptive_error = (adaptive_EOL - reference_EOL) / reference_EOL *100
    print(adaptive_error)
    independent_error = (independent_EOL - reference_EOL) / reference_EOL *100

    max_adaptive_error = adaptive_error[np.abs(adaptive_error).argmax()]
    max_independent_error = independent_error[np.abs(independent_error).argmax()]


    fig, ax = plt.subplots(figsize=(8, 5), dpi=1000)

    y = np.arange(len(nuclides))
    h = 0.4

    max_error = ceil(find_max(adaptive_error, independent_error) * 1.05)

    plt.axvline(x=max_adaptive_error, color='C0', alpha=0.75, linestyle='-', label=f'maximum adaptive error ({max_adaptive_error:.2f}%)')
    plt.axvline(x=max_independent_error, color='C1', linestyle='-', alpha=0.75, label=f'maximum independent error ({max_independent_error:.2f}%)')

    ax.barh(y, adaptive_error, tick_label=print_ACTINIDES, color='C0',
            height= -h, label='Adaptive',zorder=10, align='edge')
    ax.barh(y - h , independent_error, tick_label=print_ACTINIDES, color='C1',
            height= -h, label='Independent', zorder=10, align='edge')

    """default_ticks = ax.get_xticks()

    extra_ticks = [max_adaptive_error, max_independent_error]

    all_ticks = np.sort(np.unique(np.concatenate([default_ticks, extra_ticks])))

    ax.set_xticks(all_ticks)"""

    N = len(nuclides)
    ax.set_ylim(N - 0.8, - 1)
    print(max_error)
    ax.set_xlim(- max_error, max_error)

    ax.set_xlabel('Error %')
    ax.legend(loc='best', fontsize='small')

    ax.grid(True)

    plt.tight_layout()
    plt.show()

plot(coupled_file=COUPLED_RESULTS_FILE, adaptive_file=ADAPTIVE_RESULTS_FILE,
     independent_file=INDEPENDENT_RESULTS_FILE, nuclides=ACTINIDES)