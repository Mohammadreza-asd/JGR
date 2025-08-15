import os
import sys
sys.path.append('/scratch/post-processing/general')
import numpy as np
import pickle
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import root
from funcs_general import calc_zSeq
from matplotlib.lines import Line2D

""" ---------------------------------------------------------- parameters ---------------------------------------------------------- """
g        = 9.81
nu       = 1.4e-5
kappa    = 0.4
alphacha = 0.012
rho_a    = 1.024
rho_w    = 1000.0
s        = rho_a/rho_w

omgn  = 101
omg_st, omg_en = (1.0e-2, 50.0)


""" ---------------------------------------------------------- functions ---------------------------------------------------------- """
def wspc_dns(omg, U10=20.0, cp=24.0):
    
    alpha = 0.006*(U10/cp)**0.55
    gamma = 1.7 + 6.0*np.log(U10/cp)
    sigma = 0.08*(1.0 + 4.0*(U10/cp)**3.0)
    omg_p = 9.81/cp
    
    r = np.exp(-(1.5 * omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns_fmax = alpha * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * np.exp(-0.4**4.0) * gamma**r * np.exp(-0.01*(2.5*omg_p)**3.0)
    
    r = np.exp(-(omg - omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns1 = alpha * (g**2.0) / omg**4.0 / omg_p * np.exp(-(omg_p/omg)**4.0) * gamma**r * np.exp(-0.01*omg**3.0)

    dns2 = dns_fmax * (omg / 2.5 / omg_p)**(-5.0)
    return np.where(omg<=2.5*omg_p, dns1, dns2)


def try_cbtd(cbtd, us):
    wspc = wspc_dns(omg)
    tsw = 0.0; tsw_ = 0.0
    for i in range(omgcn-1):
        y1   = betad[i] / s * wspc[i] * omg[i]
        y1_  = cbtd * omg[i] * (us*omg[i]/g)**2.0 * wspc[i] * omg[i]
        y2   = betad[i+1] / s * wspc[i+1] * omg[i+1]
        y2_  = cbtd * omg[i+1] * (us*omg[i+1]/g)**2.0 * wspc[i] * omg[i]
        tsw  = tsw  + 0.5 * (y1  + y2 ) * (omg[i+1] - omg[i])
        tsw_ = tsw_ + 0.5 * (y1_ + y2_) * (omg[i+1] - omg[i])
    return tsw, tsw_

""" ---------------------------------------------------------- Calculation ---------------------------------------------------------- """
""" wind sea """
betagL = {}
cbtgL  = {}

### U10 = 3.0
U10   = 3.0
z_e   = 2.563e-05
us    = 9.292e-2

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betag = np.zeros(omgn)
for i in range(omgcn,omgn):
    lgl      = np.min([np.log(omg[i]**2.0/g*z_e) + kappa/(us/g*omg[i]), 0.0])
    cbeta[i] = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
    betag[i] = s * cbeta[i] * omg[i] * (us*omg[i]/g)**2.0
    print(lgl, cbeta[i], betag[i])
cbtgL['00']  = cbeta
betagL['00'] = betag


### U10 = 5.0
U10   = 5.0
z_e   = 4.022e-05
us    = 0.160

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betag = np.zeros(omgn)
for i in range(omgcn,omgn):
    lgl      = np.min([np.log(omg[i]**2.0/g*z_e) + kappa/(us/g*omg[i]), 0.0])
    cbeta[i] = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
    betag[i] = s * cbeta[i] * omg[i] * (us*omg[i]/g)**2.0
cbtgL['01']  = cbeta
betagL['01'] = betag


### U10 = 8.0
U10   = 8.0
z_e   = 9.869e-05
us    = 0.277

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betag = np.zeros(omgn)
for i in range(omgcn,omgn):
    lgl      = np.min([np.log(omg[i]**2.0/g*z_e) + kappa/(us/g*omg[i]), 0.0])
    cbeta[i] = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
    betag[i] = s * cbeta[i] * omg[i] * (us*omg[i]/g)**2.0
    print(omg[i], lgl, cbeta[i], betag[i])
cbtgL['02']  = cbeta
betagL['02'] = betag


""" swell """
betadL = {}
cbtdL  = {}

### U10 = 3.0, no cbt
U10   = 3.0
us    = 0.216
spv   = 3.892

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    f_e      = 0.8*(0.008+(0.015-0.018)*us/spv)
    betad[i] = -16.0*s*f_e*omg[i]**2.0*spv/g
    cbeta[i] = betad[i]/s/omg[i]/(us*omg[i]/g)**2.0
betadL['03'] = betad
cbtdL['03']  = cbeta

try_cbtd(-59.7, us)



### U10 = 3.0, cbt = -30.0
U10   = 3.0
us    = 6.088e-02
spv   = 3.882

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    betad[i] = -30.0*s*omg[i]*(us*omg[i]/g)**2.0
betadL['04'] = betad

### U10 = 5.0, no cbt
U10   = 5.0
us    = 0.198
spv   = 3.857

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    f_e      = 0.8*(0.008+(0.015-0.018)*us/spv)
    betad[i] = -16.0*s*f_e*omg[i]**2.0*spv/g
    cbeta[i] = betad[i]/s/omg[i]/(us*omg[i]/g)**2.0
betadL['05'] = betad
cbtdL['05']  = cbeta

try_cbtd(-87.5, us)


### U10 = 5.0, cbt = -30.0
U10   = 5.0
us    = 0.113
spv   = 3.772

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    betad[i] = -30.0*s*omg[i]*(us*omg[i]/g)**2.0
betadL['06'] = betad

### U10 = 8.0, no cbt
U10   = 8.0
us    = 0.111
spv   = 3.531

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

cbeta = np.zeros(omgn)
betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    f_e      = 0.8*(0.008+(0.015-0.018)*us/spv)
    betad[i] = -16.0*s*f_e*omg[i]**2.0*spv/g
    cbeta[i] = betad[i]/s/omg[i]/(us*omg[i]/g)**2.0
betadL['07'] = betad
cbtdL['07']  = cbeta

try_cbtd(-318.0, us)


### U10 = 8.0, cbt = -30.0
U10   = 8.0
us    = 0.216
spv   = 3.531

omg_c = g/U10

omg   = np.geomspace(omg_st, omg_en, omgn)
omgcn = np.argmax(omg > omg_c)

betad = np.zeros(omgn)
for i in range(0,omgcn-1):
    betad[i] = -30.0*s*omg[i]*(us*omg[i]/g)**2.0
betadL['08'] = betad


""" -------------------------------------------------------------- plot (single) -------------------------------------------------------------- """
""" cbeta spectrum """
fig, ax = plt.subplots(figsize=(8,6))
ax.plot(omg, cbtgL['00'], label=r'$\mathrm{U_{10} = 3.0}$ m/s', linewidth=2.0, marker='', linestyle=':', color='k')
ax.plot(omg, cbtgL['01'], label=r'$\mathrm{U_{10} = 5.0}$ m/s', linewidth=2.0, marker='', linestyle='--', color='k')
ax.plot(omg, cbtgL['02'], label=r'$\mathrm{U_{10} = 8.0}$ m/s', linewidth=2.0, marker='', linestyle='-', color='k')
ax.hlines(32.0, 0, 50, color='grey')
ax.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
ax.set_ylabel(r'$\mathrm{C^g_\beta}$', fontsize=24)
ax.set_xlim(0.0, 50)
ax.set_ylim(0.0, 60)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.50,0.8), loc=6, borderaxespad=0, fontsize=18)
ax.tick_params(axis='both', which='major', labelsize=24)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
# saveName = 'fig12.png'
# saveDir = '/scratch/projects/paper2/fig'
# if not os.path.exists(saveDir):
#     os.makedirs(saveDir)
# plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()


""" -------------------------------------------------------------- plot (group) -------------------------------------------------------------- """
fig, (ax0, ax1) = plt.subplots(1, 2) # sharey=True
fig.set_size_inches(14, 7)
fig.suptitle('')

### subplot0
ax0.plot(omg, betagL['00'], label=r'$\mathrm{U_{10} = 3.0}$ m/s', linewidth=2.0, marker='', linestyle=':', color='k')
ax0.plot(omg, betagL['01'], label=r'$\mathrm{U_{10} = 5.0}$ m/s', linewidth=2.0, marker='', linestyle='--', color='k')
ax0.plot(omg, betagL['02'], label=r'$\mathrm{U_{10} = 8.0}$ m/s', linewidth=2.0, marker='', linestyle='-', color='k')
# ax0.vlines(3.27, 0.0, 1000.0, linewidth=1.0, linestyle='-', color='k')
# ax0.vlines(1.96, 0.0, 1000.0, linewidth=1.0, linestyle='--', color='k')
# ax0.vlines(0.98, 0.0, 1000.0, linewidth=1.0, linestyle='-.', color='k')
ax0.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
ax0.set_ylabel(r'$\mathrm{\beta^g}$', fontsize=24)
ax0.set_xlim(0.0,50.0)
ax0.set_ylim(0.0,5.0)
# ax0.set_xticks(np.linspace(0.0,100.0,5))
# ax0.set_yticks(np.linspace(0.0,8.0,5))
# ax0.set_yticklabels(np.round(np.linspace(0.0,8.0,5),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=24)
ax0.legend(bbox_to_anchor=(0.45,0.86), loc=6, borderaxespad=0, fontsize=20)
ax0.grid()
ax0.text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)

ax01 = ax0.twinx()
ax01.plot(omg, cbtgL['00'], label=r'$\mathrm{U_{10} = 3.0}$ m/s', linewidth=2.0, marker='', linestyle=':', color='b')
ax01.plot(omg, cbtgL['01'], label=r'$\mathrm{U_{10} = 5.0}$ m/s', linewidth=2.0, marker='', linestyle='--', color='b')
ax01.plot(omg, cbtgL['02'], label=r'$\mathrm{U_{10} = 10.0}$ m/s', linewidth=2.0, marker='', linestyle='-', color='b')
ax01.hlines(32.0, 0, 50, color='b')
ax01.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
ax01.set_ylabel(r'$\mathrm{C^g_\beta}$', fontsize=24, color='b')
ax01.set_xlim(0.0,50.0)
ax01.set_ylim(0.0,50.0)
# ax01.set_xticks(np.linspace(0.0,100,5))
ax01.tick_params(axis='both', which='major', labelsize=24)
# ax01.ticklabel_format(style='sci', axis='x', scilimits=(0,0))
ax01.tick_params('y', colors='b')

## subplot1
ax1.plot(omg, betadL['03']*1.0e04, label=r'$\mathrm{U_{10} = 3.0}$ m/s', linewidth=2.0, marker='', linestyle=':', color='k')
ax1.plot(omg, betadL['05']*1.0e04, label=r'$\mathrm{U_{10} = 5.0}$ m/s', linewidth=2.0, marker='', linestyle='--', color='k')
ax1.plot(omg, betadL['07']*1.0e04, label=r'$\mathrm{U_{10} = 8.0}$ m/s', linewidth=2.0, marker='', linestyle='-', color='k')
ax1.plot(omg, betadL['04']*1.0e04, label=r'$\mathrm{U_{10} = 3.0}$ m/s', linewidth=2.0, marker='', linestyle=':', color='b')
ax1.plot(omg, betadL['06']*1.0e04, label=r'$\mathrm{U_{10} = 5.0}$ m/s', linewidth=2.0, marker='', linestyle='--', color='b')
ax1.plot(omg, betadL['08']*1.0e04, label=r'$\mathrm{U_{10} = 8.0}$ m/s', linewidth=2.0, marker='', linestyle='-', color='b')
ax1.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
ax1.set_ylabel(r'$\mathrm{\beta^d \times 10^4}$', fontsize=24)
ax1.set_xlim(0.0,3.0)
ax1.set_ylim(-4.0,1.0)
# ax1.set_xticks(np.linspace(0.0,100.0,5))
# ax1.set_yticks(np.linspace(0.0,0.04,5))
# ax1.set_yticklabels(np.round(np.linspace(0.0,0.04,5),2), rotation=0)
ax1.tick_params(axis='both', which='major', labelsize=24)
# ax1.legend(bbox_to_anchor=(0.4,0.4), loc=6, borderaxespad=0, fontsize=24)
ax1.grid()
ax1.text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)

# ax11 = ax1.twinx()
# ax11.hlines(-59.7 , 0.0, 3.0, linewidth=2.0, linestyle=':', color='b')
# ax11.hlines(-81.5 , 0.0, 3.0, linewidth=2.0, linestyle='--', color='b')
# ax11.hlines(-318.0, 0.0, 3.0, linewidth=2.0, linestyle='-', color='b')
# ax11.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
# ax11.set_ylabel(r'$\mathrm{C^g_\beta}$', fontsize=24, color='b')
# ax11.set_xlim(0.0,3.0)
# ax11.set_ylim(-360.0,0.0)
# # ax11.set_yscale('log')
# # ax11.set_xticks(np.linspace(0.0,100,5))
# ax11.tick_params(axis='both', which='major', labelsize=24)
# # ax11.ticklabel_format(style='sci', axis='x', scilimits=(0,0))
# ax11.tick_params('y', colors='b')

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='Eq. (25)'),
            Line2D([0], [0], color='b', linestyle='-', lw=2, label='Eq. (24)')]
first_legend = ax1.legend(handles=legends, loc="lower left", fontsize=22)

fig.tight_layout() # adjust the layout
saveName = 'cmpbeta.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()