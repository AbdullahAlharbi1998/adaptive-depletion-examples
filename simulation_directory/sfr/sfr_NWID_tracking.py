import matplotlib.pyplot as plt
import numpy as np

# ---------- Raw Data ----------

# Burnup values for steps 1-100 (MWd/kg)
burnup_steps = np.array([
    3.35822092e-02, 2.93621170e-01, 2.99919204e-01, 3.03152193e-01,
    3.09560172e-01, 3.10703500e-01, 3.10741474e-01, 3.32060800e-01,
    8.57859324e-01, 9.04404526e-01, 9.15127002e-01, 9.23971065e-01,
    9.66872704e-01, 9.66877680e-01, 1.28799292e+00, 4.56231206e+00,
    4.56358813e+00, 4.75387742e+00, 4.75820081e+00, 4.78456183e+00,
    4.78544148e+00, 4.78544148e+00, 4.92047540e+00, 5.41215860e+00,
    1.03626371e+01, 1.03627632e+01, 1.10455356e+01, 1.10786438e+01,
    1.12571211e+01, 1.13541769e+01, 1.15718904e+01, 1.15719203e+01,
    1.15719231e+01, 1.15727228e+01, 1.15727311e+01, 1.16348619e+01,
    1.79123306e+01, 1.79844777e+01, 1.79998350e+01, 1.79998703e+01,
    3.18054495e+01, 3.18054495e+01, 3.24953478e+01, 3.26752750e+01,
    3.28442994e+01, 3.31877943e+01, 3.57687555e+01, 3.58005087e+01,
    3.58030639e+01, 3.58524749e+01, 3.58605168e+01, 5.10962646e+01,
    6.74568775e+01, 6.75052700e+01, 7.03195370e+01, 7.03750206e+01,
    7.08586957e+01, 7.08588409e+01, 7.08590158e+01, 7.10646649e+01,
    7.10711000e+01, 7.38500169e+01, 7.38500169e+01, 7.40015093e+01,
    7.40022832e+01, 8.11362182e+01, 8.13149151e+01, 8.13151676e+01,
    8.13157272e+01, 8.13163323e+01, 9.30431938e+01, 9.30431991e+01,
    9.30743772e+01, 9.35589393e+01, 9.36590579e+01, 9.36610266e+01,
    9.36676829e+01, 9.67261361e+01, 9.67261784e+01, 9.67287167e+01,
    9.68644184e+01, 9.68647509e+01, 9.68647509e+01, 9.87654717e+01,
    1.19226844e+02, 1.19230964e+02, 1.19231169e+02, 1.19231260e+02,
    1.19237970e+02, 1.19475870e+02, 1.19497315e+02, 1.19497391e+02,
    1.19513284e+02, 1.19744487e+02, 1.19747579e+02, 1.19754307e+02,
    1.19757822e+02, 1.31193185e+02, 1.31228714e+02, 1.31228879e+02
])

# Prepend BOL burnup = 0
burnup_full = np.concatenate(([0.0], burnup_steps))  # 101 values: BOL + steps 1-100

# Independent NWID (%) — BOL + steps 1-100
nwid_independent = [
    0.000, 0.026, 0.200, 0.201, 0.173, 0.149, 0.127, 0.127, 0.139, 0.441,
    0.160, 0.169, 0.175, 0.107, 0.107, 0.311, 0.777, 0.748, 0.842, 0.843,
    0.858, 0.818, 0.469, 0.487, 0.788, 2.461, 2.449, 2.496, 2.502, 2.415,
    1.110, 1.243, 1.243, 1.243, 1.243, 1.242, 1.149, 2.892, 1.742, 1.740,
    1.740, 4.252, 3.094, 3.452, 3.175, 3.184, 3.398, 4.103, 4.118, 4.119,
    4.042, 4.049, 6.351, 8.101, 6.824, 7.255, 7.251, 7.528, 7.524, 7.520,
    7.624, 7.627, 8.440, 8.293, 7.417, 7.416, 9.075, 9.045, 9.036, 8.995,
    8.994, 10.455, 10.453, 10.459, 10.587, 10.612, 10.611, 10.398, 10.523,
    10.516, 10.517, 10.527, 10.519, 10.362, 10.472, 14.019, 13.983, 13.957,
    13.952, 13.560, 12.361, 12.378, 12.377, 12.388, 12.520, 12.490, 12.493,
    12.475, 14.584, 14.597, 14.589
]

# Adaptive NWID (%) — BOL + steps 1-100
nwid_adaptive = [
    0.000, 0.026, 0.200, 0.201, 0.173, 0.149, 0.127, 0.127, 0.139, 0.441,
    0.160, 0.168, 0.175, 0.106, 0.106, 0.310, 0.774, 0.744, 0.839, 0.840,
    0.855, 0.815, 0.464, 0.483, 0.784, 2.456, 0.013, 0.089, 0.089, 0.214,
    1.613, 0.134, 0.134, 0.134, 0.134, 0.134, 0.050, 1.801, 1.286, 0.016,
    0.016, 2.549, 1.303, 0.363, 0.161, 0.234, 0.437, 1.076, 0.016, 0.017,
    0.078, 0.073, 2.302, 1.777, 1.457, 0.510, 0.508, 0.782, 0.778, 0.774,
    0.879, 0.882, 1.696, 0.164, 1.235, 0.003, 1.709, 0.059, 0.069, 0.114,
    0.115, 1.413, 0.003, 0.004, 0.138, 0.164, 0.164, 0.160, 0.486, 0.494,
    0.493, 0.503, 0.511, 0.686, 0.859, 3.694, 0.043, 0.073, 0.079, 0.535,
    2.089, 0.019, 0.017, 0.029, 0.173, 0.141, 0.145, 0.128, 2.346, 0.015,
    0.008
]

# Steps that triggered a transport (1-indexed step numbers)
transport_trigger_steps = [25, 30, 37, 38, 41, 42, 47, 52, 53, 54,
                           62, 64, 66, 71, 85, 90, 98]

# ---------- Build Adaptive Sawtooth Arrays ----------

adaptive_burnup_plot = []
adaptive_nwid_plot = []

for i in range(len(burnup_full)):
    step_number = i  # i=0 is BOL, i=1 is step 1, etc.

    adaptive_burnup_plot.append(burnup_full[i])
    adaptive_nwid_plot.append(nwid_adaptive[i])

    # If this step triggered transport, insert a reset point
    if step_number in transport_trigger_steps:
        tiny_offset = 1e-6
        adaptive_burnup_plot.append(burnup_full[i] + tiny_offset)
        adaptive_nwid_plot.append(0.0)

# ---------- Plot ----------

fig, ax = plt.subplots(figsize=(8, 5), dpi= 2000)


ax.plot(adaptive_burnup_plot, adaptive_nwid_plot, color='tab:blue',
        linewidth=1.2, linestyle='-', label='Adaptive (gets re-coupled)')

ax.plot(burnup_full, nwid_independent, color='C1', linewidth=1.2,
        linestyle='-', label='Independent (never re-coupled)')

# Vertical lines at transport trigger burnup locations
for idx_line, step in enumerate(transport_trigger_steps):
    bu_trigger = burnup_full[step]
    if idx_line == 0:
        ax.axvline(x=bu_trigger, color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7, label='Transport triggered')
    else:
        ax.axvline(x=bu_trigger, color='black', linewidth=0.7,
                   linestyle='--', alpha=0.7)
ax.axhline(y=1, color='red', linewidth=0.7,
                   linestyle='--', alpha=0.7, label='NWID tolerance threshold (1%)')

ax.set_xlabel('Burnup (MWd/kg)', fontsize=12)
ax.set_ylabel('NWID (%)', fontsize=12)
ax.legend(fontsize=10, loc='upper left')
ax.tick_params(axis='both', labelsize=11)
ax.set_xticks([0,15,30,45,60,75,87,102,117,132])
ax.set_xlim(-0.5,132.5)
ax.set_ylim(bottom=0)

fig.tight_layout()
plt.show()