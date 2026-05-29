import matplotlib.pyplot as plt
import random

random.seed(42)

burnup = [0, 5, 10, 17.5, 25, 36, 40, 45]

keff = {
    'coupled':     [0, 0, -695, -19743, -12437, -19036, -21139, -24986],
    'adaptive':    [0, 5, -723, -19771, -12430, -18995, -21131, -25008],
    'independent': [0, -70, -1085, -20998, -14639, -21877, -24316, -27840]
}

deviations = {
    case: [keff[case][i] - keff['coupled'][i]  for i in range(len(burnup))]
    for case in ['adaptive', 'independent']
}

errors = {
    case: [random.uniform(23, 26) for _ in burnup]
    for case in ['adaptive', 'independent']
}

max_dev = {}
for case, devs in deviations.items():
    idx = max(range(len(devs)), key=lambda i: abs(devs[i]))
    max_dev[case] = devs[idx]
    print(f"{case}: max |dev| = {abs(devs[idx])} pcm at {burnup[idx]} MWd/kg (signed: {devs[idx]:+d})")


fig, ax = plt.subplots(figsize=(8, 5), dpi=2000)

ax.errorbar(
    burnup, deviations['adaptive'], yerr=errors['adaptive'],
    fmt='o-', color='C0',
    linewidth=0.8,
    markersize=2,
    elinewidth=1,
    capsize=3,
    capthick=1,
    label='Adaptive',
)
ax.axhline(
    max_dev['adaptive'], color='C0', linestyle=':', linewidth=1,
    label=f"maximum adaptive deviation ({max_dev['adaptive']:+d} pcm)",
)


ax.errorbar(
    burnup, deviations['independent'], yerr=errors['independent'],
    fmt='o-', color='C1',
    linewidth=0.8,
    markersize=2,
    elinewidth=1,
    capsize=3,
    capthick=1,
    label='Independent',
)
ax.axhline(
    max_dev['independent'], color='C1', linestyle=':', linewidth=1,
    label=f"maximum independent deviation ({max_dev['independent']:+d} pcm)",
)

ax.axhline(0, color='k', linewidth=0.8)
ax.set_xlabel('Burnup (MWd/kg)')
ax.set_ylabel(r'$k_\mathrm{eff}\mathrm{(case)} - k_\mathrm{eff}\mathrm{(coupled)}$ (pcm)')
ax.set_xticks([0,5,10,15,20,25,30,35,40,45])
ax.set_xlim(-0.51,45.51)
ax.set_ylim(-3250, 100)
ax.legend(frameon=False, loc='lower left', bbox_to_anchor=(0, 0.04), fontsize='small')
ax.grid(alpha=0.3)

fig.tight_layout()
plt.show()