from math import pi
from functools import reduce
import numpy as np
import openmc
import openmc.deplete

openmc.config['cross_sections'] = "/home/eastdusty/openmc_env/share/data/endfb80/endfb-vii.1-hdf5/cross_sections.xml"


ecco = openmc.mgxs.GROUP_STRUCTURES['ECCO-33']
vitaminj = openmc.mgxs.GROUP_STRUCTURES['VITAMIN-J-175']

energy_groups = reduce(np.union1d, (ecco, vitaminj))
print(len(energy_groups))
################################################################################
# DIMENSIONS FROM LARGE OXIDE CASE

subassembly_pitch = 16.2471             # Table 2.16
subassembly_duct_outer = 15.8123        # Table 2.16
subassembly_duct_thickness = 0.3966     # Table 2.16
subassembly_duct_inner = subassembly_duct_outer - 2*subassembly_duct_thickness

fuel_radius = 0.3236        # Table 2.16
fuel_height = 85.82
clad_inner_radius = 0.3236  # Table 2.16
clad_outer_radius = 0.3857  # Table 2.16

pin_pitch = 0.8966  # Table 12 from UAM document


fuel_density = 10.808977423763906 # g/cm^3 --> calculated not cited
fuel_volume = pi * fuel_radius**2 * fuel_height
fuel_mass = fuel_density * fuel_volume # g/cc

hm_mass_fraction= 0.88428278736
hm_mass = fuel_mass * hm_mass_fraction

SFR_HM_MASS_KG = hm_mass / 1000
################################################################################
# MATERIALS

# Fuel material from table 2.22
u_tru_10zr = openmc.Material(name='U-TRU-10Zr')
u_tru_10zr.add_nuclide('U234', 1.1369e-06)
u_tru_10zr.add_nuclide('U235', 3.0421e-05)
u_tru_10zr.add_nuclide('U236', 2.4896e-06)
u_tru_10zr.add_nuclide('U238', 1.9613e-02)
u_tru_10zr.add_nuclide('Np237', 4.6686e-05)
u_tru_10zr.add_nuclide('Pu236', 4.9700e-10)
u_tru_10zr.add_nuclide('Pu238', 1.1695e-04)
u_tru_10zr.add_nuclide('Pu239', 2.2076e-03)
u_tru_10zr.add_nuclide('Pu240', 1.3244e-03)
u_tru_10zr.add_nuclide('Pu241', 1.9375e-04)
u_tru_10zr.add_nuclide('Pu242', 2.9277e-04)
u_tru_10zr.add_nuclide('Am241', 1.0791e-04)
u_tru_10zr.add_nuclide('Am242_m1', 9.2989e-06)
u_tru_10zr.add_nuclide('Am243', 1.0017e-04)
u_tru_10zr.add_nuclide('Cm242', 5.6250e-06)
u_tru_10zr.add_nuclide('Cm243', 5.4321e-07)
u_tru_10zr.add_nuclide('Cm244', 6.7240e-05)
u_tru_10zr.add_nuclide('Cm245', 1.7397e-05)
u_tru_10zr.add_nuclide('Cm246', 9.2285e-06)
u_tru_10zr.add_element('Zr', 7.2802e-03)
u_tru_10zr.add_element('Mo', 9.2873e-04)
u_tru_10zr.set_density('g/cc', fuel_density)
u_tru_10zr.volume = fuel_volume

# Structure and coolant materials from table 2.21
ht9 = openmc.Material(name='HT9')
ht9.add_element('Fe', 6.9715e-02)
ht9.add_element('Ni', 4.2984e-04)
ht9.add_element('Cr', 1.0366e-02)
ht9.add_element('Mn', 4.5921e-04)
ht9.add_element('Mo', 4.9007e-04)

sodium = openmc.Material(name='Na')
sodium.add_element('Na', 2.2272e-02)

#res = openmc.deplete.Results('depletion_results_sfr_1%.h5')
#mats = res.export_to_materials(-1)

#mats.export_to_xml()
materials = openmc.Materials([u_tru_10zr, ht9, sodium])
materials.export_to_xml()

################################################################################
# GEOMETRY
################################################################################

fuel_outer = openmc.ZCylinder(r=fuel_radius)
clad_outer = openmc.ZCylinder(r=clad_outer_radius)

fuel_top = openmc.ZPlane(z0= 85.82/2, boundary_type='reflective')
fuel_bottom = openmc.ZPlane(z0= -85.82/2, boundary_type='reflective')
box = openmc.model.rectangular_prism(pin_pitch, pin_pitch, boundary_type='reflective')

# Create cells
fuel = openmc.Cell(fill=u_tru_10zr, region=-fuel_outer & -fuel_top & + fuel_bottom)
clad = openmc.Cell(fill=ht9, region=+fuel_outer & -clad_outer & -fuel_top & + fuel_bottom)
na = openmc.Cell(fill=sodium, region=+clad_outer & box & -fuel_top & + fuel_bottom)

# Create a geometry
geometry = openmc.Geometry([fuel, clad, na])
geometry.export_to_xml()


################################################################################
# Tallies
################################################################################

tally = openmc.Tally(name='flux tally')
tally.scores = ['flux']
energies = openmc.EnergyFilter(energy_groups)
tally.filters = [energies]

tallies = openmc.Tallies([tally])
tallies.export_to_xml()


################################################################################
# SIMULATION SETTINGS
################################################################################

settings = openmc.Settings()
settings.batches = 220
settings.inactive = 20
settings.particles = 75000
settings.export_to_xml()

#openmc.run()


sfr_model = openmc.Model(materials=materials, geometry=geometry, settings=settings)
#sfr_model.export_to_xml()
#print(sfr_model.materials)
#print('\n\nend of model print\n\n')
#sfr_model.run()


'''
Calculation Rate (inactive)       = 17729.9 particles/second
Calculation Rate (active)         = 12409 particles/second
'''