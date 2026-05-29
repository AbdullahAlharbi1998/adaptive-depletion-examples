import openmc
import openmc.deplete

from pwr_model import pwr_model

res = openmc.deplete.Results('depletion_results_pwr_adaptive_case_1.h5')
"""
pwr_model.materials = res.export_to_materials(8)

pwr_model.run()
print('this is index 8 at 5 MWd/kg')
# 0.94308 +/- 0.00073
"""
pwr_model.materials = res.export_to_materials(14)

pwr_model.run()
print('this is index 14 at 10 MWd/kg')


pwr_model.materials = res.export_to_materials(23)

pwr_model.run()
print('this is index 21 at 17.5 MWd/kg')

pwr_model.materials = res.export_to_materials(49)

pwr_model.run()
print('this is index 49 at 25 MWd/kg')

pwr_model.materials = res.export_to_materials(68)

pwr_model.run()
print('this is index 68 at 36 MWd/kg')


# res = openmc.deplete.Results('depletion_results_0tolerance_2.h5')

pwr_model.materials = res.export_to_materials(81)

pwr_model.run()
print('this is index 81 at 40 MWd/kg')

pwr_model.materials = res.export_to_materials(-1)

pwr_model.run()
print('this is index 100 at 45 MWd/kg')
"""

res_coupled = openmc.deplete.Results('depletion_results_0tolerance_1.h5')
res_case1 = openmc.deplete.Results('depletion_results_pwr_adaptive_case_3.h5')
res_new = openmc.deplete.Results('depletion_results_pwr_1%.h5')

coupled_mean = res_coupled.get_reaction_rate('1', 'Pu239', 'fission')
case1_mean = res_case1.get_reaction_rate('1', 'Pu239', 'fission')
new_mean = res_new.get_reaction_rate('1', 'Pu239', 'fission')

print(f'coupled: {coupled_mean}\ncase1: {case1_mean}\nnew: {new_mean}')
"""