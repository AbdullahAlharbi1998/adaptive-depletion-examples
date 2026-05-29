import random
import numpy as np
import math
import openmc
from functools import reduce
from openmc import mgxs
import matplotlib.pyplot as plt
from sfr_model import SFR_HM_MASS_KG

#############################################
####  create timesteps and power levels  ####
#############################################

minutes_timesteps = [] # hours
hours_timesteps = []
days_timesteps = []

low_power = []
high_power = []

for i in range(30):
    t = random.uniform(0,60*60)
    minutes_timesteps.append(t)

for i in range(37):
    t = random.uniform(0,60*60*24)
    hours_timesteps.append(t)

for i in range(30):
    t = random.uniform(0,60 * 60 * 24 * 30.437)
    days_timesteps.append(t)


for i in range(40):
    percent_power = random.uniform(0, 0.01)
    low_power.append(percent_power)

for i in range(53):
    percent_power = random.uniform(0.01,1)
    high_power.append(percent_power)


shutdowns = [0, 0, 0, 0, 0]
# power = power + shutdowns

power = low_power + high_power

random.shuffle(power)

power.insert(20, 0)
power.insert(40, 0)
power.insert(60, 0)
power.insert(80, 0)

pulses_timesteps = [0.1, 0.05, 0.1]
pulses_powers = [10000, 15000, 20000]

power.insert(10, pulses_powers[0])
power.insert(50, pulses_powers[1])
power.insert(90, pulses_powers[2])

timesteps = minutes_timesteps + hours_timesteps + days_timesteps

random.shuffle(timesteps)
timesteps.insert(10, pulses_timesteps[0])
timesteps.insert(50, pulses_timesteps[1])
timesteps.insert(90, pulses_timesteps[2])
# random.shuffle(power)

#print(timesteps)
#print(power)

timesteps = np.array(timesteps)
power = (250000) * np.array(power)

print('\ntimesteps=\n', timesteps)
print('power=\n', power)

integral = (power * timesteps) / (86400.0 * SFR_HM_MASS_KG * 1000000) # MWd/kg(heavy metal)
burnup = []
collection = 0
for mwd in integral:
    collection +=mwd
    burnup.append(collection)

intervals = np.arange(100)

print('total burnup=',burnup[-1])
plt.figure(figsize=(6, 4))
plt.plot(intervals, burnup)
plt.xlabel('depletion step')
plt.ylabel('MWd/kg(heavy metal)')
plt.grid(True)
plt.show()