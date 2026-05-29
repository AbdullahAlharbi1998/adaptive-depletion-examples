import numpy as np

import openmc.deplete
import matplotlib.pyplot as plt
import h5py

NUCLIDES = ["U234","U235","U236","U238","U239","Np237", "Np239","Pu238",
             "Pu239","Pu240","Pu241","Pu242","Am241","Am242","Am242_m1",
             "Am243","Am244","Cm242","Cm243","Cm244","Cm245","Cm246",
             "Kr85","Sr90","Y90","Zr93","Mo95","Mo97","Tc99","Ru101",
             "Ru106","Rh103","Pd105","Pd107","Ag109","Te132","I129",
             "I131","Xe131","Xe135","Cs133","Cs134","Cs135","Cs137",
             "La139","Ce142","Nd143","Nd145","Pm147","Sm149","Sm151"]

res_1 = openmc.deplete.Results('depletion_results_pwr_coupled.h5')
res_2 = openmc.deplete.Results('depletion_results_pwr_independent.h5')
'''
res_3 = openmc.deplete.Results('depletion_results_pwr_independent.h5')
coupled = res_3.get_mass('1', 'Pu239')[1][0:12]
adaptive = res_1.get_mass('1', 'Pu239')[1][0:12]
independent = res_2.get_mass('1', 'Pu239')[1][0:12]
print(coupled)
print(adaptive)
print(independent)
'''

intervals = range(1, 102)
errors = np.zeros(101)
total_mass = np.zeros(101)

with h5py.File('depletion_results_pwr_adaptive_case_1.h5', "r") as f:
    transport_trigger_steps = f["adaptive/transport_trigger_steps"][:]

length = 0

for nuc in NUCLIDES:
    total_mass += abs((res_1.get_mass(mat='1', nuc=nuc)[1] -
                   res_1.get_mass(mat='1', nuc=nuc)[1][0]))
    print(total_mass)

for nuc in NUCLIDES:

    length += 1
    coupled_concentration = res_1.get_mass(mat='1', nuc=nuc)[1]
    adaptive_concentration = res_2.get_mass(mat='1', nuc=nuc)[1]

    coupled_concentration -= coupled_concentration[0]
    adaptive_concentration -= adaptive_concentration[0]

    errors += (coupled_concentration - adaptive_concentration) / coupled_concentration
    print(errors)

errors /= length

plt.plot(intervals, errors *100, linewidth=1, color='blue')

plt.grid(True)

plt.ylim(-10,10)
plt.xlim(0,100)
plt.xlabel('depletion step')
plt.ylabel('Average error per nuclide(%)')

print(f'transport_trigger_steps: {transport_trigger_steps}')

for x in transport_trigger_steps:
    plt.axvline(x, color='red', linewidth=1)
plt.show()
'''
errors = [
  0.00000000e+00, -7.16016507e-06, -5.44027987e-03, -5.43431586e-03,
 -5.27035107e-03, -5.31293703e-03, -5.29829975e-03, -5.32900603e-03,
 -4.98905563e-03,  3.61755764e-02,  3.60926688e-02,  3.61173433e-02,
  3.53582063e-02,  3.53206873e-02,  3.46103899e-02,  3.16021577e-02,
  3.15755211e-02,  3.53955506e-02,  3.54664215e-02,  3.74366937e-02,
  3.74368465e-02,  3.68315840e-02,  3.69418162e-02,  3.69437181e-02,
  3.81444287e-02,  3.79468043e-02,  1.25766789e-01,  1.24116661e-01,
  1.20857569e-01,  1.18876403e-01,  1.18819497e-01,  1.18772890e-01,
  1.08889638e-01,  1.08811723e-01,  1.07957670e-01,  1.07953143e-01,
  1.07948482e-01,  1.07373063e-01,  1.07241415e-01,  1.07238061e-01,
  1.07067191e-01,  1.07067068e-01,  1.06329319e-01,  1.06178102e-01,
  1.06149967e-01,  1.05029417e-01,  1.05135315e-01,  1.04291333e-01,
  5.93177746e-04,  2.57886326e-02,  2.53926268e-02,  2.52406277e-02,
  3.07694382e-02,  3.08833881e-02, -1.03979878e-01, -1.03283271e-01,
 -1.02735373e-01, -9.57525595e-02, -7.42876610e-02, -7.20490315e-02,
 -7.20395550e-02, -7.20181343e-02, -7.12530743e-02, -4.97202603e-02,
 -4.97147925e-02, -4.96577548e-02,  6.30224794e-02,  6.27269191e-02,
  6.20292042e-02,  5.65328658e-02,  5.67380721e-02,  5.67425663e-02,
  5.72203338e-02,  5.72218588e-02,  5.77449398e-02,  6.19513611e-02,
  6.19923132e-02,  6.19938204e-02,  5.97377382e-02,  5.71232735e-02,
  5.94580998e-02,  5.86835387e-02,  5.86224595e-02,  5.90089996e-02,
  5.92187199e-02,  5.78056958e-02,  5.77899809e-02,  1.65433403e-02,
  1.89145842e-02,  2.02848783e-02,  2.03391631e-02,  2.01893126e-02,
  2.01849996e-02,  2.19611373e-02,  2.20270246e-02,  2.20454551e-02,
  3.45565872e-02,  3.46644946e-02,  3.64481891e-02,  3.71662614e-02,
  3.71659418e-02]
'''


