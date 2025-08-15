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


""" -------------------------------------------------------------- input data ----------------------------------------------------------- """
data = {}

### U10 = 3.0, no cbeta
data_00 = {}

ttot = np.array([-4.643e-02, 1.323e-03])
tww0 = np.array([ 5.001e-02, 3.074e-03])
tsw0 = np.array([-6.992e-02, 0.0      ])
kg   = 227.7
kd   = 3.677e-02

data_00['ttt'] = ttot
data_00['tww'] = tww0
data_00['tsw'] = tsw0
data_00['kg']  = kg
data_00['kd']  = kd


### U10 = 3.0, cbeta = -30
data_01 = {}

ttot = np.array([ 3.637e-03, 7.177e-04])
tww0 = np.array([ 2.505e-03, 3.141e-04])
tsw0 = np.array([-2.144e-03, 0.0      ])
kg   = 192.0
kd   = 3.671e-02

data_01['ttt'] = ttot
data_01['tww'] = tww0
data_01['tsw'] = tsw0
data_01['kg']  = kg
data_01['kd']  = kd

### U10 = 5.0, no cbeta
data_02 = {}

ttot = np.array([-2.818e-02, 1.633e-06])
tww0 = np.array([ 3.360e-02, 2.019e-06])
tsw0 = np.array([-5.686e-02, 0.0      ])
kg   = 227.7
kd   = 3.677e-02

data_02['ttt'] = ttot
data_02['tww'] = tww0
data_02['tsw'] = tsw0
data_02['kg']  = kg
data_02['kd']  = kd

### U10 = 5.0, cbeta = -30
data_03 = {}

ttot = np.array([ 1.256e-02, 2.310e-03])
tww0 = np.array([ 1.314e-02, 1.732e-03])
tsw0 = np.array([-5.097e-03, 0.0      ])
kg   = 69.14
kd   = 3.579e-02

data_03['ttt'] = ttot
data_03['tww'] = tww0
data_03['tsw'] = tsw0
data_03['kg']  = kg
data_03['kd']  = kd

### U10 = 8.0, no cbt
data_04 = {}

ttot = np.array([-1.239e-02, 6.765e-04])
tww0 = np.array([ 1.280e-02, 3.129e-04])
tsw0 = np.array([-4.104e-02, 0.0      ])
kg   = 29.5
kd   = 3.33e-02

data_04['ttt'] = ttot
data_04['tww'] = tww0
data_04['tsw'] = tsw0
data_04['kg']  = kg
data_04['kd']  = kd

### U10 = 8.0, cbeta = -30
data_05 = {}

ttot = np.array([ 4.502e-02, 1.300e-02])
tww0 = np.array([ 5.923e-02, 1.364e-02])
tsw0 = np.array([-1.171e-02, 0.0      ])
kg   = 29.5
kd   = 3.33e-02

data_05['ttt'] = ttot
data_05['tww'] = tww0
data_05['tsw'] = tsw0
data_05['kg']  = kg
data_05['kd']  = kd


data['00'] = data_00
data['01'] = data_01
data['02'] = data_02
data['03'] = data_03
data['04'] = data_04
data['05'] = data_05

""" ---------------------------------------------------------------- plot -------------------------------------------------------------- """
z, zw = calc_zSeq(160, 0.5, 2.0, 1.024, 16.0)
fig, ax = plt.subplots(figsize=(12,5))

ws = np.zeros((z.size,2))
ttot = data['00']['ttt']
tww0 = data['00']['tww']
tsw0 = data['00']['tsw']
kg   = data['00']['kg']
kd   = data['00']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'$\beta^d$ by Eq. (25)', linewidth=2.0, marker='', linestyle='-', color='k')

ws = np.zeros((z.size,2))
ttot = data['01']['ttt']
tww0 = data['01']['tww']
tsw0 = data['01']['tsw']
kg   = data['01']['kg']
kd   = data['01']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'$\beta^d$ by Eq. (24)', linewidth=2.0, marker='', linestyle='--', color='k')

ws = np.zeros((z.size,2))
ttot = data['02']['ttt']
tww0 = data['02']['tww']
tsw0 = data['02']['tsw']
kg   = data['02']['kg']
kd   = data['02']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'', linewidth=2.0, marker='', linestyle='-', color='k')

ws = np.zeros((z.size,2))
ttot = data['03']['ttt']
tww0 = data['03']['tww']
tsw0 = data['03']['tsw']
kg   = data['03']['kg']
kd   = data['03']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'', linewidth=2.0, marker='', linestyle='--', color='k')

ws = np.zeros((z.size,2))
ttot = data['04']['ttt']
tww0 = data['04']['tww']
tsw0 = data['04']['tsw']
kg   = data['04']['kg']
kd   = data['04']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'', linewidth=2.0, marker='', linestyle='-', color='k')

ws = np.zeros((z.size,2))
ttot = data['05']['ttt']
tww0 = data['05']['tww']
tsw0 = data['05']['tsw']
kg   = data['05']['kg']
kd   = data['05']['kd']
for zInd in range(1,z.size):
    ws[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0, kg, kd, False)
ax.plot(np.sqrt(ws[:,0]**2.0+ws[:,1]**2.0), z, label=r'', linewidth=2.0, marker='', linestyle='--', color='k')


ax.set_xlabel(r"$\mathrm{U}$ (m/s)", fontsize=24)
ax.set_ylabel(r'$\mathrm{z}$ ($\mathrm{m}$)', fontsize=24)
ax.set_xlim(0.0, 10.0)
ax.set_ylim(0.0, 40.0)
ax.tick_params(axis='both', which='major', labelsize=24)
ax.legend(bbox_to_anchor=(0.01,0.32), loc=6, borderaxespad=0, fontsize=20)
ax.grid()
ax.set_title('')
fig.tight_layout()
# saveName = 'betaddiff.jpg'
# saveDir = '/scratch/projects/paper2/fig'
# if not os.path.exists(saveDir):
#     os.makedirs(saveDir)
# plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()