import openmc.deplete
import numpy as np

nuclide = 'Pu240'
coupled_res = openmc.deplete.Results('depletion_results_pwr_coupled.h5')

adaptive_res_1 = openmc.deplete.Results('depletion_results_pwr_segment_1.h5')
adaptive_res_2 = openmc.deplete.Results('depletion_results_pwr_segment_2.h5')
adaptive_res_3 = openmc.deplete.Results('depletion_results_pwr_segment_3.h5')
adaptive_res_4 = openmc.deplete.Results('depletion_results_pwr_segment_4.h5')
adaptive_res_5 = openmc.deplete.Results('depletion_results_pwr_segment_5.h5')
adaptive_res_6 = openmc.deplete.Results('depletion_results_pwr_segment_6.h5')
adaptive_res_7 = openmc.deplete.Results('depletion_results_pwr_segment_7.h5')
adaptive_res_8 = openmc.deplete.Results('depletion_results_pwr_segment_8.h5')
adaptive_res_9 = openmc.deplete.Results('depletion_results_pwr_segment_9.h5')
adaptive_res_10 = openmc.deplete.Results('depletion_results_pwr_segment_10.h5')
adaptive_res_11 = openmc.deplete.Results('depletion_results_pwr_segment_11.h5')
adaptive_res_12 = openmc.deplete.Results('depletion_results_pwr_segment_12.h5')
adaptive_res_13 = openmc.deplete.Results('depletion_results_pwr_segment_13.h5')
adaptive_res_14 = openmc.deplete.Results('depletion_results_pwr_segment_14.h5')
adaptive_res_15 = openmc.deplete.Results('depletion_results_pwr_segment_15.h5')
adaptive_res_16 = openmc.deplete.Results('depletion_results_pwr_segment_16.h5')

coupled = coupled_res.get_mass('1', nuclide)[1][0:67]

adaptive_concentration_1 = adaptive_res_1.get_mass('1', nuclide)[1][:-1]
adaptive_concentration_2 = adaptive_res_2.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_3 = adaptive_res_3.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_4 = adaptive_res_4.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_5 = adaptive_res_5.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_6 = adaptive_res_6.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_7 = adaptive_res_7.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_8 = adaptive_res_8.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_9 = adaptive_res_9.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_10 = adaptive_res_10.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_11 = adaptive_res_11.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_12 = adaptive_res_12.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_13 = adaptive_res_13.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_14 = adaptive_res_14.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_15 = adaptive_res_15.get_mass('1', nuclide)[1][1:-1]
adaptive_concentration_16 = adaptive_res_16.get_mass('1', nuclide)[1][1:-1]


adaptive = np.hstack([adaptive_concentration_1,
adaptive_concentration_2,
adaptive_concentration_3,
adaptive_concentration_4,
adaptive_concentration_5,
adaptive_concentration_6,
adaptive_concentration_7,
adaptive_concentration_8,
adaptive_concentration_9,
adaptive_concentration_10,
adaptive_concentration_11,
adaptive_concentration_12,
adaptive_concentration_13,
adaptive_concentration_14,
adaptive_concentration_15,
adaptive_concentration_16])

print(coupled)
print(adaptive)
'''
coupled= np.array(
[0.00000000e+00, 9.47525551e-07, 3.29606795e+00, 3.30065497e+00,
 3.36488650e+00, 3.36544656e+00, 3.37306509e+00, 3.37037323e+00,
 3.50981404e+00, 5.18627920e+00, 5.19427434e+00, 5.18913442e+00,
 5.34518813e+00, 5.35160492e+00, 5.48600040e+00, 7.60640599e+00,
 7.60392267e+00, 8.47506684e+00, 8.48249794e+00, 8.58958790e+00,
 8.58959856e+00, 8.43508855e+00, 8.48275030e+00, 8.48422533e+00,
 8.12016940e+00, 8.24946875e+00, 8.39212977e+00, 8.38520728e+00,
 8.57914021e+00, 8.66062125e+00, 8.67195692e+00, 8.68191644e+00,
 9.75445419e+00, 9.73759766e+00, 9.56787003e+00, 9.56975724e+00,
 9.57179015e+00, 9.30589832e+00, 9.35757448e+00, 9.36039631e+00,
 9.34341959e+00, 9.34347294e+00, 9.79279031e+00, 9.78628659e+00,
 9.78542400e+00, 9.72647428e+00, 9.73473892e+00, 9.69598117e+00,
 8.55933066e+00, 9.90217293e+00, 9.87975440e+00, 9.87241904e+00,
 9.96048305e+00, 9.96133901e+00, 8.19031622e+00, 8.21225078e+00,
 8.23583667e+00, 8.30047866e+00, 1.00165694e+01, 9.81342527e+00,
 9.81454294e+00, 9.81257621e+00, 9.88004468e+00, 1.04751667e+01,
 1.04750506e+01, 1.04459443e+01, 9.42152332e+00])

adaptive = np.array([
 0.00000000e+00, 9.45653356e-07, 3.29331996e+00, 3.29790346e+00,
 3.36206287e+00, 3.36266071e+00, 3.37027156e+00, 3.36849274e+00,
 3.50624406e+00, 5.17556613e+00, 5.18353799e+00, 5.17845083e+00,
 5.33391193e+00, 5.34033399e+00, 5.47445152e+00, 7.59386869e+00,
 7.59139773e+00, 8.45981964e+00, 8.46722849e+00, 8.57305804e+00,
 8.57306848e+00, 8.41844286e+00, 8.46517213e+00, 8.46661812e+00,
 8.10373890e+00, 8.22202200e+00, 8.34333031e+00, 8.33664587e+00,
 8.53035019e+00, 8.61201138e+00, 8.62332356e+00, 8.63326288e+00,
 9.70127965e+00, 9.68442098e+00, 9.51432380e+00, 9.51617411e+00,
 9.51816750e+00, 9.25203547e+00, 9.30105926e+00, 9.30373945e+00,
 9.28709451e+00, 9.28714500e+00, 9.71156440e+00, 9.70507582e+00,
 9.70421732e+00, 9.64546425e+00, 9.65366976e+00, 9.61508667e+00,
 8.47272355e+00, 9.80293263e+00, 9.78059071e+00, 9.77327493e+00,
 9.86062722e+00, 9.86147888e+00, 8.12201889e+00, 8.14396442e+00,
 8.16756338e+00, 8.23472927e+00, 9.92571644e+00, 9.72018067e+00,
 9.72125867e+00, 9.71925865e+00, 9.78461355e+00, 1.03618560e+01,
 1.03617402e+01, 1.03326987e+01, 9.33880292e+00])
'''
errors = ((adaptive - coupled) / coupled) * 100

print(errors)
