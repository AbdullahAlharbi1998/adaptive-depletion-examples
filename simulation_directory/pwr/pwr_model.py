import openmc
import openmc.deplete
from math import pi
import numpy as np
from functools import reduce

magnox = openmc.mgxs.GROUP_STRUCTURES['MPACT-69']
shem = openmc.mgxs.GROUP_STRUCTURES['SHEM-361']
casmo = openmc.mgxs.GROUP_STRUCTURES['CASMO-70']

energy_groups = reduce(np.union1d, (magnox, shem, casmo))

openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"
###############################################################################
#                              Define materials
###############################################################################

# Instantiate some Materials and register the appropriate Nuclides
uo2 = openmc.Material(material_id=1, name='UO2 fuel at 2.4% wt enrichment')
uo2.set_density('g/cm3', 10.29769)
uo2.add_element('U', 1., enrichment=2.4)
uo2.add_element('O', 2.)

helium = openmc.Material(material_id=2, name='Helium for gap')
helium.set_density('g/cm3', 0.001598)
helium.add_element('He', 2.4044e-4)

zircaloy = openmc.Material(material_id=3, name='Zircaloy 4')
zircaloy.set_density('g/cm3', 6.55)
zircaloy.add_element('Sn', 0.014  , 'wo')
zircaloy.add_element('Fe', 0.00165, 'wo')
zircaloy.add_element('Cr', 0.001  , 'wo')
zircaloy.add_element('Zr', 0.98335, 'wo')

borated_water = openmc.Material(material_id=4, name='Borated water')
borated_water.set_density('g/cm3', 0.740582)
borated_water.add_element('B', 4.0e-5)
borated_water.add_element('H', 5.0e-2)
borated_water.add_element('O', 2.4e-2)
borated_water.add_s_alpha_beta('c_H_in_H2O')
'''
res = openmc.deplete.Results('depletion_results_0tolerance_2.h5')
mats = res.export_to_materials(-1)
'''

materials = openmc.Materials([uo2, helium, zircaloy, borated_water])
materials.export_to_xml()
###############################################################################
#                             Create geometry
###############################################################################

# Create surfaces
fuel_or = openmc.ZCylinder(r=0.39218, name='Fuel OR')
clad_ir = openmc.ZCylinder(r=0.40005, name='Clad IR')
clad_or = openmc.ZCylinder(r=0.45720, name='Clad OR')
fuel_top = openmc.ZPlane(z0= 365.76/2, boundary_type='reflective')
fuel_bottom = openmc.ZPlane(z0= -365.76/2, boundary_type='reflective')
pitch = 1.25984
box = openmc.model.rectangular_prism(pitch, pitch, boundary_type='reflective')

# Create cells
fuel = openmc.Cell(fill=uo2, region=-fuel_or & -fuel_top & + fuel_bottom)
gap = openmc.Cell(fill=helium, region=+fuel_or & -clad_ir & -fuel_top & + fuel_bottom)
clad = openmc.Cell(fill=zircaloy, region=+clad_ir & -clad_or & -fuel_top & + fuel_bottom)
water = openmc.Cell(fill=borated_water, region=+clad_or & box & -fuel_top & + fuel_bottom)

# Create a geometry
geometry = openmc.Geometry([fuel, gap, clad, water])
geometry.export_to_xml()

###############################################################################
#                     Set volumes of depletable materials
###############################################################################

# Since this is a 2D model, use area instead of volume
uo2.volume = pi * 365.76 * fuel_or.r**2 # cm^3
uo2_density = 10.29769 # g/cm^3

uo2_mass = uo2_density * uo2.volume # grams
hm_fraction = 0.8815019444200001

hm_mass = uo2_mass * hm_fraction # grams

PWR_HM_MASS_KG = hm_mass / 1000


###############################################################################
#                     Flux tally
###############################################################################
"""
tally = openmc.Tally(name='flux tally')
tally.scores = ['flux']
energies = openmc.EnergyFilter(energy_groups)
tally.filters = [energies]

tallies = openmc.Tallies([tally])
tallies.export_to_xml()
"""
###############################################################################
#                     Transport calculation settings
###############################################################################
# Instantiate a Settings object, set all runtime parameters, and export to XML
settings = openmc.Settings()

settings.batches = 220
settings.inactive = 20
settings.particles = 5000

# Create an initial uniform spatial source distribution over fissionable zones
settings.source = openmc.source.Source(space=openmc.stats.Point())
settings.export_to_xml()

#openmc.run()

pwr_model = openmc.Model(materials=materials, geometry=geometry, settings=settings)
"""
results = openmc.deplete.Results('depletion_results_pwr_adaptive_case_3.h5')
materials = results.export_to_materials(-1)
pwr_model.materials = materials
"""
pwr_model.export_to_xml()


#pwr_model.run()

'''
res = openmc.deplete.Results('depletion_results_pwr_coupled.h5')

times, k = res.get_keff()

print(times, k)
res = openmc.deplete.Results('depletion_results_pwr_adaptive_case_1.h5')

mats = res.export_to_materials(-1)

pwr_model.materials = mats
pwr_model.export_to_xml()
pwr_model.run()

partial  =  0.80031
adaptive =  0.80304
coupled  =  0.79817
'''