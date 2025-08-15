import os
import sys
sys.path.append('/scratch/post-processing/general')
import numpy as np
import pickle
import matplotlib.pyplot as plt
from funcs_general import calc_zSeq


""" ---------------------------------------------------------- parameters ---------------------------------------------------------- """
g        = 9.81
nu       = 1.4e-5
kappa    = 0.4
alphacha = 0.012
rho_a    = 1.024
rho_w    = 1000.0
s        = rho_a/rho_w

""" -------------------------------------------------------------- function ----------------------------------------------------------- """
### decay function over z
def dcz(z, k):
    return np.exp(-1.0*k*z) / z

def dcz_itg(z1, z2, k):
    z  = np.geomspace(z1, z2, 101)
    itg = 0.0
    for i in range(100):
        itg = itg + 0.5 * (dcz(z[i], k) + dcz(z[i+1], k)) * (z[i+1] - z[i])
    return itg

### tww profile
def wm_cfl(z, ttot, tww0, tsw0, kg, kd, pr):
    us  = np.sum(ttot**2.0)**0.25
    z_0 = alphacha * us**2.0 / g
    z_e = z_0 + 0.1*nu/us

    if pr:
        a = dcz_itg(z_e, z, kg)
    else:
        a = 0.0
    b = dcz_itg(z_e, z, kd)
    c = np.log(z/z_e)
    return - (tww0 * a + tsw0 * b - ttot * c) / (kappa * us)


""" -------------------------------------------------------------- load data ----------------------------------------------------------- """
loadDir  = '/scratch/projects/paper2/post-processing/data'
loadName = 'data_tww_ana'
f = open(loadDir + '/' + loadName, 'rb')
data = pickle.load(f)
f.close()


""" ---------------------------------------------------------------- plot -------------------------------------------------------------- """
z, zw = calc_zSeq(160, 0.5, 2.0, 1.024, 16.0)
fig, ax = plt.subplots(figsize=(12,5))
### U10 = 3.0
ws_010 = np.zeros((z.size,2))
ttot = data['010']['ttt'].T[2]
tww0 = data['010']['tww'].T[2]
tsw0 = data['010']['tsw'].T[2]
kg   = data['010']['k'].T[2,0]
kd   = data['010']['k'].T[2,1]
for zInd in range(1,z.size):
    ws_010[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_010[:,0]**2.0+ws_010[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle=':', color='k')

ws_100 = np.zeros((z.size,2))
ttot = data['100']['ttt'].T[2]
tww0 = data['100']['tww'].T[2]
tsw0 = data['100']['tsw'].T[2]
kg   = data['100']['k'].T[2,0]
kd   = data['100']['k'].T[2,1]
for zInd in range(1,z.size):
    ws_100[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_100[:,0]**2.0+ws_100[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='--', color='k')

# ws_000 = np.zeros((z.size,2))
# ttot = data['000']['ttt'].T[2]
# tww0 = data['000']['tww'].T[2]
# tsw0 = data['000']['tsw'].T[2]
# kg   = data['000']['k'].T[2,0]
# kd   = data['000']['k'].T[2,1]
# for zInd in range(1,z.size):
#     ws_000[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
# ax.plot(np.sqrt(ws_000[:,0]**2.0+ws_000[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='-.', color='k')

ws_001 = np.zeros((z.size,2))
ttot = data['001']['ttt'].T[2]
tww0 = data['001']['tww'].T[2]
tsw0 = data['001']['tsw'].T[2]
kg   = data['001']['k'].T[2,0]
kd   = data['001']['k'].T[2,1]
for zInd in range(1,z.size):
    ws_001[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws_001[:,0]**2.0+ws_001[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='-', color='k')

### U10 = 5.0
ws_010 = np.zeros((z.size,2))
ttot = data['010']['ttt'].T[4]
tww0 = data['010']['tww'].T[4]
tsw0 = data['010']['tsw'].T[4]
kg   = data['010']['k'].T[4,0]
kd   = data['010']['k'].T[4,1]
for zInd in range(1,z.size):
    ws_010[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_010[:,0]**2.0+ws_010[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle=':', color='k')

ws_100 = np.zeros((z.size,2))
ttot = data['100']['ttt'].T[4]
tww0 = data['100']['tww'].T[4]
tsw0 = data['100']['tsw'].T[4]
kg   = data['100']['k'].T[4,0]
kd   = data['100']['k'].T[4,1]
for zInd in range(1,z.size):
    ws_100[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_100[:,0]**2.0+ws_100[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='--', color='k')

# ws_000 = np.zeros((z.size,2))
# ttot = data['000']['ttt'].T[4]
# tww0 = data['000']['tww'].T[4]
# tsw0 = data['000']['tsw'].T[4]
# kg   = data['000']['k'].T[4,0]
# kd   = data['000']['k'].T[4,1]
# for zInd in range(1,z.size):
#     ws_000[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
# ax.plot(np.sqrt(ws_000[:,0]**2.0+ws_000[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='-.', color='k')

ws_001 = np.zeros((z.size,2))
ttot = data['001']['ttt'].T[4]
tww0 = data['001']['tww'].T[4]
tsw0 = data['001']['tsw'].T[4]
kg   = data['001']['k'].T[4,0]
kd   = data['001']['k'].T[4,1]
for zInd in range(1,z.size):
    ws_001[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws_001[:,0]**2.0+ws_001[:,1]**2.0), z, label='', linewidth=2.0, marker='', linestyle='-', color='k')

### U10 = 8.0
ws_010 = np.zeros((z.size,2))
ttot = data['010']['ttt'].T[7]
tww0 = data['010']['tww'].T[7]
tsw0 = data['010']['tsw'].T[7]
kg   = data['010']['k'].T[7,0]
kd   = data['010']['k'].T[7,1]
for zInd in range(1,z.size):
    ws_010[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_010[:,0]**2.0+ws_010[:,1]**2.0), z, label=r'$a = 10$', linewidth=2.0, marker='', linestyle=':', color='k')

ws_100 = np.zeros((z.size,2))
ttot = data['100']['ttt'].T[7]
tww0 = data['100']['tww'].T[7]
tsw0 = data['100']['tsw'].T[7]
kg   = data['100']['k'].T[7,0]
kd   = data['100']['k'].T[7,1]
for zInd in range(1,z.size):
    ws_100[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, True)
ax.plot(np.sqrt(ws_100[:,0]**2.0+ws_100[:,1]**2.0), z, label=r'$a = 100$', linewidth=2.0, marker='', linestyle='--', color='k')

ws_001 = np.zeros((z.size,2))
ttot = data['001']['ttt'].T[7]
tww0 = data['001']['tww'].T[7]
tsw0 = data['001']['tsw'].T[7]
kg   = data['001']['k'].T[7,0]
kd   = data['001']['k'].T[7,1]
for zInd in range(1,z.size):
    ws_001[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws_001[:,0]**2.0+ws_001[:,1]**2.0), z, label=r'$a = \infty$', linewidth=2.0, marker='', linestyle='-', color='k')


# ws_000 = np.zeros((z.size,2))
# ttot = data['000']['ttt'].T[7]
# tww0 = data['000']['tww'].T[7]
# tsw0 = data['000']['tsw'].T[7]
# kg   = data['000']['k'].T[7,0]
# kd   = data['000']['k'].T[7,1]
# for zInd in range(1,z.size):
#     ws_000[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
# ax.plot(np.sqrt(ws_000[:,0]**2.0+ws_000[:,1]**2.0), z, label=r'$\tau_{ww} = 0$', linewidth=2.0, marker='', linestyle='-.', color='k')


ax.set_xlabel(r"$\mathrm{U}$ (m/s)", fontsize=24)
ax.set_ylabel(r'$\mathrm{z}$ ($\mathrm{m}$)', fontsize=24)
ax.set_xlim(0.0, 10.0)
ax.set_ylim(0.0, 40.0)
ax.tick_params(axis='both', which='major', labelsize=24)
ax.legend(bbox_to_anchor=(0.02,0.76), loc=6, borderaxespad=0, fontsize=24)
ax.grid()
ax.set_title('')
fig.tight_layout()
saveName = 'adiff.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()