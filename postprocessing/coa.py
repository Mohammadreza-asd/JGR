import os
import sys
sys.path.append('/scratch/post-processing/general')
import numpy as np
import pickle
import matplotlib.pyplot as plt

rho_a    = 1.024

""" -------------------------------------------------------------- load data ----------------------------------------------------------- """
loadDir  = '/scratch/projects/paper2/post-processing/data'
loadName = 'data_tww_ana'
f = open(loadDir + '/' + loadName, 'rb')
data = pickle.load(f)
f.close()

### COARE3.0
U10_ref = np.array([0.935, 1.851, 2.882, 3.924, 5.000, 5.939, 6.821, 7.645, 8.458, 9.053, 9.924])
ttt_ref  = np.array([1.192, 5.049, 10.31, 17.67, 29.24, 43.27, 60.10, 80.43, 101.8, 121.8, 153.4])*1.0e-3


""" -------------------------------------------------------------- process data ----------------------------------------------------------- """
U10_010 = np.zeros(8)
ttt_010 = np.zeros(8)
for i in range(8):
    U10_010[i] = np.sqrt(np.sum(data['010']['U10'].T[i]**2.0))
    ttt_010[i] = np.sqrt(np.sum(data['010']['ttt'].T[i]**2.0))

U10_100 = np.zeros(9)
ttt_100 = np.zeros(9)
for i in range(9):
    U10_100[i] = np.sqrt(np.sum(data['100']['U10'].T[i]**2.0))
    ttt_100[i] = np.sqrt(np.sum(data['100']['ttt'].T[i]**2.0))
    
U10_000 = np.zeros(10)
ttt_000 = np.zeros(10)
for i in range(10):
    U10_000[i] = np.sqrt(np.sum(data['000']['U10'].T[i]**2.0))
    ttt_000[i] = np.sqrt(np.sum(data['000']['ttt'].T[i]**2.0))
    
U10_001 = np.zeros(10)
ttt_001 = np.zeros(10)
for i in range(10):
    U10_001[i] = np.sqrt(np.sum(data['001']['U10'].T[i]**2.0))
    ttt_001[i] = np.sqrt(np.sum(data['001']['ttt'].T[i]**2.0))

""" ---------------------------------------------------------------- plot -------------------------------------------------------------- """
### ttt-U10
fig, ax = plt.subplots(figsize=(12,5))

ax.plot(U10_ref, ttt_ref*rho_a, label='COARE3.0', linewidth=2.0, marker='', linestyle='-', color='k')
ax.plot(U10_010, ttt_010*rho_a, label=r'$a=10.0$', linewidth=2.0, linestyle='', color='white', \
        marker='^', markersize=10, markeredgecolor='k', mfc='none')
ax.plot(U10_100, ttt_100*rho_a, label=r'$a=100.0$', linewidth=2.0, linestyle='', color='white', \
        marker='s', markersize=10, markeredgecolor='k', mfc='none')
ax.plot(U10_001, ttt_001*rho_a, label=r'$a=\infty$', linewidth=2.0, linestyle='', color='white', \
        marker='o', markersize=10, markeredgecolor='k', mfc='none')
# ax.plot(U10_000, ttt_000, label=r'$\tau_{ww}=0$', linewidth=2.0, linestyle='', color='white', \
#         marker='d', markersize=10, markeredgecolor='k', mfc='none')
ax.set_xlabel(r"$\mathrm{U_{10}}$ ($\mathrm{m/s}$)", fontsize=24)
ax.set_ylabel(r'$\mathrm{\tau_{tot}}$ ($\mathrm{N/m^2}$)', fontsize=24)
ax.set_xlim(0.0, 10)
ax.set_ylim(0.0, 0.6)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.06,0.66), loc=6, borderaxespad=0, fontsize=22)
ax.tick_params(axis='both', which='major', labelsize=24)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
saveName = 'coa.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()