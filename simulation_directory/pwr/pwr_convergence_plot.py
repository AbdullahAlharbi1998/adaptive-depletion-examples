import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.stats import alpha

burnup = np.array([0, 5, 10, 17.5, 25, 36, 40, 45])


Keff = {'0% (≈ Coupled)':       np.array([0, 0, -695, -19743, -12437, -19036, -21139, -24986]),
       '1%':        np.array([0, 5, -723, -19771, -12430, -18995, -21131, -25008]),
       '3%':        np.array([0, 21, -607, -19800, -12554, -18926, -21269, -25070]),
       '6%':        np.array([0, 35, -912, -20180, -12841, -19371, -21581, -25266]),
       '10%':       np.array([0, 56, -1009, -20500, -13397, -18282, -21990, -24502]),
       r'$\infty$ (≈ Independent)': np.array([0, 70, -1085, -20998, -14639, -21877, -24316, -27840])
}

ref = np.abs(Keff['0% (≈ Coupled)']).copy()
for tol in Keff:
    Keff[tol] = abs(np.abs(Keff[tol]) - ref)


fig, ax = plt.subplots(dpi=2000)
for i, (tol, k) in enumerate(Keff.items()):
       if i == 0:
              color = 'black'
       else:
              color = None

       pchip = PchipInterpolator(burnup, k)
       x_smooth = np.linspace(burnup.min(), burnup.max(), 100)
       y_smooth = pchip(x_smooth)
       ax.plot(x_smooth, y_smooth, label=tol, linestyle='-', color=color)

leg = ax.legend(title='NWID tolerance\n', alignment='left', title_fontsize=10, fontsize=10)
ax.set_xlabel('Burnup (MWd/kg)')
ax.set_ylabel(r'$\left|k_\mathrm{eff}\mathrm{(case)} - k_\mathrm{eff}\mathrm{(coupled)}\right|$ (pcm)')
ax.set_xticks([0,5,10,15,20,25,30,35,40,45])
ax.set_yticks([0, 100, 200, 300, 400, 500, 600, 700, 800, 900])
ax.set_xlim(-0.1,45.1)
ax.set_ylim(-15, 975)
#plt.ylim(-1000, 500)
leg.get_title().set_linespacing(0.5)
plt.grid(True, alpha=0.33)
fig.tight_layout()
plt.show()