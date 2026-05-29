import openmc
import openmc.deplete

from sfr_model import sfr_model

"""
COUPLED_RESULTS_FILE = 'depletion_results_sfr_coupled.h5'

ADAPTIVE_RESULTS_FILE = 'depletion_results_sfr_1%.h5'

INDEPENDENT_RESULTS_FILE = 'depletion_results_sfr_independent#.h5'
"""

res = openmc.deplete.Results('depletion_results_sfr_6%.h5')
"""
sfr_model.materials = res.export_to_materials(40)

sfr_model.run()
print('this is index(40) at 18 MWd/kg')

sfr_model.materials = res.export_to_materials(51)

sfr_model.run()
print('this is index(51) at 36 MWd/kg')

sfr_model.materials = res.export_to_materials(52)

sfr_model.run()
print('this is index(52) at 51 MWd/kg')

sfr_model.materials = res.export_to_materials(61)

sfr_model.run()
print('this is index(61) at 71 MWd/kg')

sfr_model.materials = res.export_to_materials(73)

sfr_model.run()
print('this is index(73) at 93 MWd/kg')


sfr_model.materials = res.export_to_materials(85)

sfr_model.run()
print('this is index(85) at 119 MWd/kg')
"""
sfr_model.materials = res.export_to_materials(-1)

sfr_model.run()
print('this is index(100) at 131 MWd/kg')