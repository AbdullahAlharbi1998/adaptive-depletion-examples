import openmc.deplete
import matplotlib.pyplot as plt
import h5py
import numpy as np

from depletion.simulation_directory.pwr.pwr_burnup_steps import burnup

TRACKED_NUCLIDES_DICT = {'Ac225': 'placeholder', 'Ac226': 'placeholder', 'Ac227': 'placeholder', 'Ag107': 'placeholder', 'Ag109': 'placeholder', 'Ag110_m1': 'placeholder', 'Ag111': 'placeholder', 'Al27': 'placeholder', 'Am240': 'placeholder', 'Am241': 'placeholder', 'Am242': 'placeholder', 'Am242_m1': 'placeholder', 'Am243': 'placeholder', 'Am244': 'placeholder', 'Am244_m1': 'placeholder', 'Ar36': 'placeholder', 'Ar38': 'placeholder', 'Ar40': 'placeholder', 'As74': 'placeholder', 'As75': 'placeholder', 'Au197': 'placeholder', 'B10': 'placeholder', 'B11': 'placeholder', 'Ba130': 'placeholder', 'Ba132': 'placeholder', 'Ba133': 'placeholder', 'Ba134': 'placeholder', 'Ba135': 'placeholder', 'Ba136': 'placeholder', 'Ba137': 'placeholder', 'Ba138': 'placeholder', 'Ba140': 'placeholder', 'Be7': 'placeholder', 'Be9': 'placeholder', 'Bi209': 'placeholder', 'Bk245': 'placeholder', 'Bk246': 'placeholder', 'Bk247': 'placeholder', 'Bk248': 'placeholder', 'Bk249': 'placeholder', 'Bk250': 'placeholder', 'Br79': 'placeholder', 'Br81': 'placeholder', 'Ca40': 'placeholder', 'Ca42': 'placeholder', 'Ca43': 'placeholder', 'Ca44': 'placeholder', 'Ca46': 'placeholder', 'Ca48': 'placeholder', 'Cd106': 'placeholder', 'Cd108': 'placeholder', 'Cd110': 'placeholder', 'Cd111': 'placeholder', 'Cd112': 'placeholder', 'Cd113': 'placeholder', 'Cd114': 'placeholder', 'Cd115_m1': 'placeholder', 'Cd116': 'placeholder', 'Ce136': 'placeholder', 'Ce138': 'placeholder', 'Ce139': 'placeholder', 'Ce140': 'placeholder', 'Ce141': 'placeholder', 'Ce142': 'placeholder', 'Ce143': 'placeholder', 'Ce144': 'placeholder', 'Cf246': 'placeholder', 'Cf248': 'placeholder', 'Cf249': 'placeholder', 'Cf250': 'placeholder', 'Cf251': 'placeholder', 'Cf252': 'placeholder', 'Cf253': 'placeholder', 'Cf254': 'placeholder', 'Cl35': 'placeholder', 'Cl37': 'placeholder', 'Cm240': 'placeholder', 'Cm241': 'placeholder', 'Cm242': 'placeholder', 'Cm243': 'placeholder', 'Cm244': 'placeholder', 'Cm245': 'placeholder', 'Cm246': 'placeholder', 'Cm247': 'placeholder', 'Cm248': 'placeholder', 'Cm249': 'placeholder', 'Cm250': 'placeholder', 'Co58': 'placeholder', 'Co58_m1': 'placeholder', 'Co59': 'placeholder', 'Cr50': 'placeholder', 'Cr52': 'placeholder', 'Cr53': 'placeholder', 'Cr54': 'placeholder', 'Cs133': 'placeholder', 'Cs134': 'placeholder', 'Cs135': 'placeholder', 'Cs136': 'placeholder', 'Cs137': 'placeholder', 'Cu63': 'placeholder', 'Cu65': 'placeholder', 'Dy156': 'placeholder', 'Dy158': 'placeholder', 'Dy160': 'placeholder', 'Dy161': 'placeholder', 'Dy162': 'placeholder', 'Dy163': 'placeholder', 'Dy164': 'placeholder', 'Er162': 'placeholder', 'Er164': 'placeholder', 'Er166': 'placeholder', 'Er167': 'placeholder', 'Er168': 'placeholder', 'Er170': 'placeholder', 'Es251': 'placeholder', 'Es252': 'placeholder', 'Es253': 'placeholder', 'Es254': 'placeholder', 'Es254_m1': 'placeholder', 'Es255': 'placeholder', 'Eu151': 'placeholder', 'Eu152': 'placeholder', 'Eu153': 'placeholder', 'Eu154': 'placeholder', 'Eu155': 'placeholder', 'Eu156': 'placeholder', 'Eu157': 'placeholder', 'F19': 'placeholder', 'Fe54': 'placeholder', 'Fe56': 'placeholder', 'Fe57': 'placeholder', 'Fe58': 'placeholder', 'Fm255': 'placeholder', 'Ga69': 'placeholder', 'Ga71': 'placeholder', 'Gd152': 'placeholder', 'Gd153': 'placeholder', 'Gd154': 'placeholder', 'Gd155': 'placeholder', 'Gd156': 'placeholder', 'Gd157': 'placeholder', 'Gd158': 'placeholder', 'Gd160': 'placeholder', 'Ge70': 'placeholder', 'Ge72': 'placeholder', 'Ge73': 'placeholder', 'Ge74': 'placeholder', 'Ge76': 'placeholder', 'H1': 'placeholder', 'H2': 'placeholder', 'H3': 'placeholder', 'He3': 'placeholder', 'He4': 'placeholder', 'Hf174': 'placeholder', 'Hf176': 'placeholder', 'Hf177': 'placeholder', 'Hf178': 'placeholder', 'Hf179': 'placeholder', 'Hf180': 'placeholder', 'Hg196': 'placeholder', 'Hg198': 'placeholder', 'Hg199': 'placeholder', 'Hg200': 'placeholder', 'Hg201': 'placeholder', 'Hg202': 'placeholder', 'Hg204': 'placeholder', 'Ho165': 'placeholder', 'Ho166_m1': 'placeholder', 'I127': 'placeholder', 'I129': 'placeholder', 'I130': 'placeholder', 'I131': 'placeholder', 'I135': 'placeholder', 'In113': 'placeholder', 'In115': 'placeholder', 'Ir191': 'placeholder', 'Ir193': 'placeholder', 'K39': 'placeholder', 'K40': 'placeholder', 'K41': 'placeholder', 'Kr78': 'placeholder', 'Kr80': 'placeholder', 'Kr82': 'placeholder', 'Kr83': 'placeholder', 'Kr84': 'placeholder', 'Kr85': 'placeholder', 'Kr86': 'placeholder', 'La138': 'placeholder', 'La139': 'placeholder', 'La140': 'placeholder', 'Li6': 'placeholder', 'Li7': 'placeholder', 'Lu175': 'placeholder', 'Lu176': 'placeholder', 'Mg24': 'placeholder', 'Mg25': 'placeholder', 'Mg26': 'placeholder', 'Mn55': 'placeholder', 'Mo100': 'placeholder', 'Mo92': 'placeholder', 'Mo94': 'placeholder', 'Mo95': 'placeholder', 'Mo96': 'placeholder', 'Mo97': 'placeholder', 'Mo98': 'placeholder', 'Mo99': 'placeholder', 'N14': 'placeholder', 'N15': 'placeholder', 'Na22': 'placeholder', 'Na23': 'placeholder', 'Nb93': 'placeholder', 'Nb94': 'placeholder', 'Nb95': 'placeholder', 'Nd142': 'placeholder', 'Nd143': 'placeholder', 'Nd144': 'placeholder', 'Nd145': 'placeholder', 'Nd146': 'placeholder', 'Nd147': 'placeholder', 'Nd148': 'placeholder', 'Nd150': 'placeholder', 'Ni58': 'placeholder', 'Ni59': 'placeholder', 'Ni60': 'placeholder', 'Ni61': 'placeholder', 'Ni62': 'placeholder', 'Ni64': 'placeholder', 'Np234': 'placeholder', 'Np235': 'placeholder', 'Np236': 'placeholder', 'Np237': 'placeholder', 'Np238': 'placeholder', 'Np239': 'placeholder', 'O16': 'placeholder', 'O17': 'placeholder', 'P31': 'placeholder', 'Pa229': 'placeholder', 'Pa230': 'placeholder', 'Pa231': 'placeholder', 'Pa232': 'placeholder', 'Pa233': 'placeholder', 'Pb204': 'placeholder', 'Pb206': 'placeholder', 'Pb207': 'placeholder', 'Pb208': 'placeholder', 'Pd102': 'placeholder', 'Pd104': 'placeholder', 'Pd105': 'placeholder', 'Pd106': 'placeholder', 'Pd107': 'placeholder', 'Pd108': 'placeholder', 'Pd110': 'placeholder', 'Pm147': 'placeholder', 'Pm148': 'placeholder', 'Pm148_m1': 'placeholder', 'Pm149': 'placeholder', 'Pm151': 'placeholder', 'Pr141': 'placeholder', 'Pr142': 'placeholder', 'Pr143': 'placeholder', 'Pu236': 'placeholder', 'Pu237': 'placeholder', 'Pu238': 'placeholder', 'Pu239': 'placeholder', 'Pu240': 'placeholder', 'Pu241': 'placeholder', 'Pu242': 'placeholder', 'Pu243': 'placeholder', 'Pu244': 'placeholder', 'Pu246': 'placeholder', 'Ra223': 'placeholder', 'Ra224': 'placeholder', 'Ra225': 'placeholder', 'Ra226': 'placeholder', 'Rb85': 'placeholder', 'Rb86': 'placeholder', 'Rb87': 'placeholder', 'Re185': 'placeholder', 'Re187': 'placeholder', 'Rh103': 'placeholder', 'Rh105': 'placeholder', 'Ru100': 'placeholder', 'Ru101': 'placeholder', 'Ru102': 'placeholder', 'Ru103': 'placeholder', 'Ru104': 'placeholder', 'Ru105': 'placeholder', 'Ru106': 'placeholder', 'Ru96': 'placeholder', 'Ru98': 'placeholder', 'Ru99': 'placeholder', 'S32': 'placeholder', 'S33': 'placeholder', 'S34': 'placeholder', 'S36': 'placeholder', 'Sb121': 'placeholder', 'Sb123': 'placeholder', 'Sb124': 'placeholder', 'Sb125': 'placeholder', 'Sb126': 'placeholder', 'Sc45': 'placeholder', 'Se74': 'placeholder', 'Se76': 'placeholder', 'Se77': 'placeholder', 'Se78': 'placeholder', 'Se79': 'placeholder', 'Se80': 'placeholder', 'Se82': 'placeholder', 'Si28': 'placeholder', 'Si29': 'placeholder', 'Si30': 'placeholder', 'Sm144': 'placeholder', 'Sm147': 'placeholder', 'Sm148': 'placeholder', 'Sm149': 'placeholder', 'Sm150': 'placeholder', 'Sm151': 'placeholder', 'Sm152': 'placeholder', 'Sm153': 'placeholder', 'Sm154': 'placeholder', 'Sn112': 'placeholder', 'Sn113': 'placeholder', 'Sn114': 'placeholder', 'Sn115': 'placeholder', 'Sn116': 'placeholder', 'Sn117': 'placeholder', 'Sn118': 'placeholder', 'Sn119': 'placeholder', 'Sn120': 'placeholder', 'Sn122': 'placeholder', 'Sn123': 'placeholder', 'Sn124': 'placeholder', 'Sn125': 'placeholder', 'Sn126': 'placeholder', 'Sr84': 'placeholder', 'Sr86': 'placeholder', 'Sr87': 'placeholder', 'Sr88': 'placeholder', 'Sr89': 'placeholder', 'Sr90': 'placeholder', 'Ta180': 'placeholder', 'Ta181': 'placeholder', 'Ta182': 'placeholder', 'Tb159': 'placeholder', 'Tb160': 'placeholder', 'Tc99': 'placeholder', 'Te120': 'placeholder', 'Te122': 'placeholder', 'Te123': 'placeholder', 'Te124': 'placeholder', 'Te125': 'placeholder', 'Te126': 'placeholder', 'Te127_m1': 'placeholder', 'Te128': 'placeholder', 'Te129_m1': 'placeholder', 'Te130': 'placeholder', 'Te132': 'placeholder', 'Th227': 'placeholder', 'Th228': 'placeholder', 'Th229': 'placeholder', 'Th230': 'placeholder', 'Th231': 'placeholder', 'Th232': 'placeholder', 'Th233': 'placeholder', 'Th234': 'placeholder', 'Ti46': 'placeholder', 'Ti47': 'placeholder', 'Ti48': 'placeholder', 'Ti49': 'placeholder', 'Ti50': 'placeholder', 'Tl203': 'placeholder', 'Tl205': 'placeholder', 'Tm168': 'placeholder', 'Tm169': 'placeholder', 'Tm170': 'placeholder', 'U230': 'placeholder', 'U231': 'placeholder', 'U232': 'placeholder', 'U233': 'placeholder', 'U234': 'placeholder', 'U235': 'placeholder', 'U236': 'placeholder', 'U237': 'placeholder', 'U238': 'placeholder', 'U239': 'placeholder', 'U240': 'placeholder', 'U241': 'placeholder', 'V50': 'placeholder', 'V51': 'placeholder', 'W180': 'placeholder', 'W182': 'placeholder', 'W183': 'placeholder', 'W184': 'placeholder', 'W186': 'placeholder', 'Xe123': 'placeholder', 'Xe124': 'placeholder', 'Xe126': 'placeholder', 'Xe128': 'placeholder', 'Xe129': 'placeholder', 'Xe130': 'placeholder', 'Xe131': 'placeholder', 'Xe132': 'placeholder', 'Xe133': 'placeholder', 'Xe134': 'placeholder', 'Xe135': 'placeholder', 'Xe136': 'placeholder', 'Y89': 'placeholder', 'Y90': 'placeholder', 'Y91': 'placeholder', 'Zn64': 'placeholder', 'Zn65': 'placeholder', 'Zn66': 'placeholder', 'Zn67': 'placeholder', 'Zn68': 'placeholder', 'Zn70': 'placeholder', 'Zr90': 'placeholder', 'Zr91': 'placeholder', 'Zr92': 'placeholder', 'Zr93': 'placeholder', 'Zr94': 'placeholder', 'Zr95': 'placeholder', 'Zr96': 'placeholder'}
TRACKED_NUCLIDES_LIST = ['Ac225', 'Ac226', 'Ac227', 'Ag107', 'Ag109', 'Ag110_m1', 'Ag111', 'Al27', 'Am240', 'Am241', 'Am242', 'Am242_m1', 'Am243', 'Am244', 'Am244_m1', 'Ar36', 'Ar38', 'Ar40', 'As74', 'As75', 'Au197', 'B10', 'B11', 'Ba130', 'Ba132', 'Ba133', 'Ba134', 'Ba135', 'Ba136', 'Ba137', 'Ba138', 'Ba140', 'Be7', 'Be9', 'Bi209', 'Bk245', 'Bk246', 'Bk247', 'Bk248', 'Bk249', 'Bk250', 'Br79', 'Br81', 'Ca40', 'Ca42', 'Ca43', 'Ca44', 'Ca46', 'Ca48', 'Cd106', 'Cd108', 'Cd110', 'Cd111', 'Cd112', 'Cd113', 'Cd114', 'Cd115_m1', 'Cd116', 'Ce136', 'Ce138', 'Ce139', 'Ce140', 'Ce141', 'Ce142', 'Ce143', 'Ce144', 'Cf246', 'Cf248', 'Cf249', 'Cf250', 'Cf251', 'Cf252', 'Cf253', 'Cf254', 'Cl35', 'Cl37', 'Cm240', 'Cm241', 'Cm242', 'Cm243', 'Cm244', 'Cm245', 'Cm246', 'Cm247', 'Cm248', 'Cm249', 'Cm250', 'Co58', 'Co58_m1', 'Co59', 'Cr50', 'Cr52', 'Cr53', 'Cr54', 'Cs133', 'Cs134', 'Cs135', 'Cs136', 'Cs137', 'Cu63', 'Cu65', 'Dy156', 'Dy158', 'Dy160', 'Dy161', 'Dy162', 'Dy163', 'Dy164', 'Er162', 'Er164', 'Er166', 'Er167', 'Er168', 'Er170', 'Es251', 'Es252', 'Es253', 'Es254', 'Es254_m1', 'Es255', 'Eu151', 'Eu152', 'Eu153', 'Eu154', 'Eu155', 'Eu156', 'Eu157', 'F19', 'Fe54', 'Fe56', 'Fe57', 'Fe58', 'Fm255', 'Ga69', 'Ga71', 'Gd152', 'Gd153', 'Gd154', 'Gd155', 'Gd156', 'Gd157', 'Gd158', 'Gd160', 'Ge70', 'Ge72', 'Ge73', 'Ge74', 'Ge76', 'H1', 'H2', 'H3', 'He3', 'He4', 'Hf174', 'Hf176', 'Hf177', 'Hf178', 'Hf179', 'Hf180', 'Hg196', 'Hg198', 'Hg199', 'Hg200', 'Hg201', 'Hg202', 'Hg204', 'Ho165', 'Ho166_m1', 'I127', 'I129', 'I130', 'I131', 'I135', 'In113', 'In115', 'Ir191', 'Ir193', 'K39', 'K40', 'K41', 'Kr78', 'Kr80', 'Kr82', 'Kr83', 'Kr84', 'Kr85', 'Kr86', 'La138', 'La139', 'La140', 'Li6', 'Li7', 'Lu175', 'Lu176', 'Mg24', 'Mg25', 'Mg26', 'Mn55', 'Mo100', 'Mo92', 'Mo94', 'Mo95', 'Mo96', 'Mo97', 'Mo98', 'Mo99', 'N14', 'N15', 'Na22', 'Na23', 'Nb93', 'Nb94', 'Nb95', 'Nd142', 'Nd143', 'Nd144', 'Nd145', 'Nd146', 'Nd147', 'Nd148', 'Nd150', 'Ni58', 'Ni59', 'Ni60', 'Ni61', 'Ni62', 'Ni64', 'Np234', 'Np235', 'Np236', 'Np237', 'Np238', 'Np239', 'O16', 'O17', 'P31', 'Pa229', 'Pa230', 'Pa231', 'Pa232', 'Pa233', 'Pb204', 'Pb206', 'Pb207', 'Pb208', 'Pd102', 'Pd104', 'Pd105', 'Pd106', 'Pd107', 'Pd108', 'Pd110', 'Pm147', 'Pm148', 'Pm148_m1', 'Pm149', 'Pm151', 'Pr141', 'Pr142', 'Pr143', 'Pu236', 'Pu237', 'Pu238', 'Pu239', 'Pu240', 'Pu241', 'Pu242', 'Pu243', 'Pu244', 'Pu246', 'Ra223', 'Ra224', 'Ra225', 'Ra226', 'Rb85', 'Rb86', 'Rb87', 'Re185', 'Re187', 'Rh103', 'Rh105', 'Ru100', 'Ru101', 'Ru102', 'Ru103', 'Ru104', 'Ru105', 'Ru106', 'Ru96', 'Ru98', 'Ru99', 'S32', 'S33', 'S34', 'S36', 'Sb121', 'Sb123', 'Sb124', 'Sb125', 'Sb126', 'Sc45', 'Se74', 'Se76', 'Se77', 'Se78', 'Se79', 'Se80', 'Se82', 'Si28', 'Si29', 'Si30', 'Sm144', 'Sm147', 'Sm148', 'Sm149', 'Sm150', 'Sm151', 'Sm152', 'Sm153', 'Sm154', 'Sn112', 'Sn113', 'Sn114', 'Sn115', 'Sn116', 'Sn117', 'Sn118', 'Sn119', 'Sn120', 'Sn122', 'Sn123', 'Sn124', 'Sn125', 'Sn126', 'Sr84', 'Sr86', 'Sr87', 'Sr88', 'Sr89', 'Sr90', 'Ta180', 'Ta181', 'Ta182', 'Tb159', 'Tb160', 'Tc99', 'Te120', 'Te122', 'Te123', 'Te124', 'Te125', 'Te126', 'Te127_m1', 'Te128', 'Te129_m1', 'Te130', 'Te132', 'Th227', 'Th228', 'Th229', 'Th230', 'Th231', 'Th232', 'Th233', 'Th234', 'Ti46', 'Ti47', 'Ti48', 'Ti49', 'Ti50', 'Tl203', 'Tl205', 'Tm168', 'Tm169', 'Tm170', 'U230', 'U231', 'U232', 'U233', 'U234', 'U235', 'U236', 'U237', 'U238', 'U239', 'U240', 'U241', 'V50', 'V51', 'W180', 'W182', 'W183', 'W184', 'W186', 'Xe123', 'Xe124', 'Xe126', 'Xe128', 'Xe129', 'Xe130', 'Xe131', 'Xe132', 'Xe133', 'Xe134', 'Xe135', 'Xe136', 'Y89', 'Y90', 'Y91', 'Zn64', 'Zn65', 'Zn66', 'Zn67', 'Zn68', 'Zn70', 'Zr90', 'Zr91', 'Zr92', 'Zr93', 'Zr94', 'Zr95', 'Zr96']

transport_trigger_steps = [
    2, 4, 7, 8, 9, 15, 17, 22, 24, 25, 26, 30, 32, 35, 37, 38, 40, 42,
    48, 49, 54, 55, 57, 58, 59, 62, 63, 66, 68, 69, 70, 71, 75, 79, 80,
    83, 84, 87, 88, 89, 91, 93, 96
]

nuclide = 'Xe135'
cumulative_intervals = range(0, 101)
differential_intervals = range(0, 100)
res_1 = openmc.deplete.Results('depletion_results_0tolerance_1.h5')
res_2 = openmc.deplete.Results('depletion_results_0tolerance_2.h5')
segment_1 = res_1.get_mass('1', nuclide)[1]
segment_2 = res_2.get_mass('1', nuclide)[1]
coupled_concentration = np.hstack((segment_1, segment_2[1:]))
diff_coupled_concentration = np.diff(coupled_concentration)
'''
results = openmc.deplete.Results(filename='depletion_results_sfr_coupled.h5')

intervals = range(1, 69)

coupled_times = results.get_mass(mat='1', nuc=nuclide)[0]

coupled_concentration = results.get_mass(mat='1', nuc=nuclide)[1]

coupled_concentration -= coupled_concentration[0]
print(coupled_concentration[:13])

'''

'''
plt.figure(figsize=(6, 4), dpi=1000)
#plt.title('adaptive/independent relative concentrations (Hf178 at 1MW)')
plt.xlim(0,103)
plt.plot(intervals, coupled_concentration, linewidth= 1)
plt.xlabel('depletion step')
plt.ylabel('grams (gained or lost)')

for x in transport_trigger_steps:
    plt.axvline(x, color='black', linewidth=0.5)
plt.show()
'''



results = openmc.deplete.Results('depletion_results_pwr_independent.h5')

independent_times = results.get_mass(mat='1', nuc=nuclide)[0]
independent_concentration = results.get_mass(mat='1', nuc=nuclide)[1]

# print(f'fraction: {independent_concentration[-1] / independent_concentration[0]}')

# independent_concentration -= independent_concentration[0]
cumulative_independent_errors = ((independent_concentration - coupled_concentration) / coupled_concentration) * 100
cumulative_independent_errors = np.nan_to_num(cumulative_independent_errors, nan=0.0)
#cumulative_independent_errors[:41] = cumulative_adaptive_errors[:41]

independent_concentration = np.diff(independent_concentration)
differential_independent_errors = ((independent_concentration - diff_coupled_concentration) / diff_coupled_concentration) * 100
differential_independent_errors = np.nan_to_num(differential_independent_errors, nan=0.0)

# print(independent_concentration[:13])

plt.figure(figsize=(6, 4), dpi=2000)
plt.title(f'{nuclide} cumulative error')
plt.grid(True, alpha=0.5)
# plt.xlim(0, 45)
plt.xlabel('Burnup [MWd/kg]')
plt.ylabel('Mass error (%) relative to coupled mode')


#plt.xlim(0,45)
#plt.xticks([5,10,15,20,25,30,35,40,45])


results = openmc.deplete.Results('depletion_results_pwr_adaptive_1%.h5')


adaptive_times = results.get_mass(mat='1', nuc=nuclide)[0]
adaptive_concentration = results.get_mass(mat='1', nuc=nuclide)[1]

# print(f'fraction: {independent_concentration[-1] / independent_concentration[0]}')

# adaptive_concentration -= adaptive_concentration[0]
# print(adaptive_concentration[:13])
'''
plt.plot(intervals, adaptive_concentration, linewidth= 1)
plt.show()
'''

cumulative_adaptive_errors = ((adaptive_concentration - coupled_concentration) / coupled_concentration) * 100
cumulative_adaptive_errors = np.nan_to_num(cumulative_adaptive_errors, nan=0.0)
print(cumulative_adaptive_errors)
# cumulative_adaptive_errors[:30] = cumulative_independent_errors[:30]
adaptive_concentration = np.diff(adaptive_concentration)
differential_adaptive_errors = ((adaptive_concentration - diff_coupled_concentration) / diff_coupled_concentration) * 100
differential_adaptive_errors = np.nan_to_num(differential_adaptive_errors, nan=0.0)
# print((deviations / mean) * 100)


plt.plot(burnup, cumulative_adaptive_errors[1:], label='adaptive mode', color='C0')


'''
with h5py.File('depletion_results_pwr_adaptive_case_3.h5', "r") as f:
    transport_trigger_steps = f["adaptive/transport_trigger_steps"][:]

print(f'transport_trigger_steps: {transport_trigger_steps}')


# transport_trigger_steps= [41, 53, 84]


'''
for x in transport_trigger_steps:
    if x == transport_trigger_steps[0]:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7, label= 'Transport triggered')
    else:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7)
#plt.title('adaptive/independent relative deviation (Hf178 at 1MW)')
plt.plot(burnup, cumulative_independent_errors[1:], label='independent mode', color='C1')
plt.legend(loc='lower left', fontsize='small')
plt.grid(True, alpha=0.5)
plt.xticks([5,10,15,20,25,30,35,40,45])
plt.xlim(-0.5,45)
plt.show()


plt.figure(figsize=(6, 4), dpi=1000)
#plt.xlim(0,100)
plt.xlabel('depletion step')
plt.ylabel('Differential mass error (%) relative to fully coupled mode')
#plt.step(differential_intervals, differential_adaptive_errors, label='adaptive mode')

for x in transport_trigger_steps:
    if x == transport_trigger_steps[0]:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7, label= 'Transport triggered')
    else:
        plt.axvline(burnup[x], color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7)

plt.step(burnup, differential_independent_errors, label='independent mode')
plt.title(f'differential error for {nuclide}')
plt.legend(loc='best', fontsize='small')
plt.xlim(39.35, 40.35)
# plt.ylim(-10,-30)
#plt.xticks([5,10,15,20,25,30,35,40,45])
# plt.grid(True)
# plt.xlim(0,45)

plt.show()