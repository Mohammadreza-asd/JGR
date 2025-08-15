import os
import sys
sys.path.append('/scratch/post-processing/general')
sys.path.append('/scratch/post-processing/palm/dataExt_L1')
sys.path.append('/scratch/post-processing/matplotlib')
import numpy as np
import pandas as pd
from netCDF4 import Dataset
import pickle
import dataExt_palm
from dataExt_palm import *
from funcs_general import *
from fastplot import *
from scipy.interpolate import interp1d
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D


""" --------------------------------------------------------- read data -------------------------------------------------------- """
def read_data(jobName, outputDir, fn, wave=True):
    clist = [f".{i:03d}" for i in range(fn)]
    tSeq,  zSeq, uSeq       = prdataExt_palm(outputDir, jobName, clist, 'u')
    tSeq,  zSeq, vSeq       = prdataExt_palm(outputDir, jobName, clist, 'v')
    tSeq,  zSeq, kmSeq      = prdataExt_palm(outputDir, jobName, clist, 'km')
    # tSeq, zSeq, pSeq       = prdataExt_palm(outputDir, jobName, clist, 'p')
    tSeq,  zSeq, ptSeq      = prdataExt_palm(outputDir, jobName, clist, 'theta')
    tSeq, zwSeq, wursvSeq   = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
    tSeq, zwSeq, wusgsSeq   = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
    tSeq, zwSeq, wvrsvSeq   = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
    tSeq, zwSeq, wvsgsSeq   = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
    tSeq,  zSeq, u2Seq      = prdataExt_palm(outputDir, jobName, clist, 'u*2')
    tSeq,  zSeq, v2Seq      = prdataExt_palm(outputDir, jobName, clist, 'v*2')
    tSeq,  zSeq, w2Seq      = prdataExt_palm(outputDir, jobName, clist, 'w*2')
    tSeq, zwSeq, tkersvSeq  = prdataExt_palm(outputDir, jobName, clist, 'e*')
    tSeq, zwSeq, tkesgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'e')
    if wave:
        tSeq, zwSeq, twwxSeq    = prdataExt_palm(outputDir, jobName, clist, 'mflx_ww')
        tSeq, zwSeq, tswxSeq    = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
        tSeq, zwSeq, twwySeq    = prdataExt_palm(outputDir, jobName, clist, 'mfly_ww')
        tSeq, zwSeq, tswySeq    = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')
    
    data = {}
    data['t'] = tSeq
    data['z'] = zSeq
    data['zw'] = zwSeq
    data['u'] = uSeq
    data['v'] = vSeq
    data['pt'] = ptSeq
    data['km'] = kmSeq
    data['wursv'] = wursvSeq
    data['wusgs'] = wusgsSeq
    data['wvrsv'] = wvrsvSeq
    data['wvsgs'] = wvsgsSeq
    if wave:
        data['twwx'] = twwxSeq
        data['tswx'] = tswxSeq
        data['twwy'] = twwySeq
        data['tswy'] = tswySeq
    data['ttbx'] = wursvSeq + wusgsSeq
    data['ttby'] = wvrsvSeq + wvsgsSeq
    if wave:
        data['tttx'] = wursvSeq + wusgsSeq + tswxSeq
        data['ttty'] = wvrsvSeq + wvsgsSeq + tswySeq
    else:
        data['tttx'] = wursvSeq + wusgsSeq
        data['ttty'] = wvrsvSeq + wvsgsSeq
    data['wm'], data['wd'] = calc_uv(uSeq, vSeq)
    data['u2'] = u2Seq
    data['v2'] = v2Seq
    data['w2'] = w2Seq
    data['tkersv'] = tkersvSeq
    data['tkesgs'] = tkesgsSeq
    return data


""" ww1 """
jobName = 'P2_ww1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww1/OUTPUT'
fn = 2
ww1 = read_data(jobName, outputDir, fn)


""" ww2 """
jobName = 'P2_ww2'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww2/OUTPUT'
fn = 3
ww2 = read_data(jobName, outputDir, fn)


""" ww3 """
jobName = 'P2_ww3'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww3/OUTPUT'
fn = 5
ww3 = read_data(jobName, outputDir, fn)


""" ww4 """
jobName = 'P2_ww4'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww4/OUTPUT'
fn = 4
ww4 = read_data(jobName, outputDir, fn)


""" ww5 """
jobName = 'P2_ww5'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww5/OUTPUT'
fn = 4
ww5 = read_data(jobName, outputDir, fn)


""" ww6 """
jobName = 'P2_ww6'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupE/P2_ww6/OUTPUT'
fn = 4
ww6 = read_data(jobName, outputDir, fn)




""" --------------------------------------------------------- processing data -------------------------------------------------------- """
tInd = -1

### GD1
GD1 = {}
GD1['ustrb']   =  np.array([np.sqrt(-ww1['ttbx'][tInd,0])])
GD1['ustot']   =  np.array([np.sqrt(-ww1['tttx'][tInd,0])])
GD1['beta']    =  np.array([-7.36*1e-5])
f = interp1d(ww1['z'], ww1['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD1['u10']     = np.array([f(10)])
GD1['cd']      = (np.sign(GD1['ustot']) * np.square(GD1['ustot'])) / np.square(GD1['u10'])
GD1['cbeta']   = np.array([-1.71*1e2])

### GD2
GD2 = {}
GD2['ustrb']   =  np.array([np.sqrt(-ww2['ttbx'][tInd,0])])
GD2['ustot']   =  np.array([np.sqrt(-ww2['tttx'][tInd,0])])
GD2['beta']    =  np.array([-7.47*1e-5])
f = interp1d(ww2['z'], ww2['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD2['u10']     = np.array([f(10)])
GD2['cd']      = (np.sign(GD2['ustot']) * np.square(GD2['ustot'])) / np.square(GD2['u10'])
GD2['cbeta']   = np.array([-1.04*1e2])

### GD3
GD3 = {}
GD3['ustrb']   =  np.array([np.sqrt(-ww3['ttbx'][tInd,0])])
GD3['ustot']   =  np.array([np.sqrt(-ww3['tttx'][tInd,0])])
GD3['beta']    =  np.array([-7.63*1e-5])
f = interp1d(ww3['z'], ww3['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD3['u10']     = np.array([f(10)])
GD3['cd']      = (np.sign(GD3['ustot']) * np.square(GD3['ustot'])) / np.square(GD3['u10'])
GD3['cbeta']   = np.array([-0.6*1e2])

### GD4
GD4 = {}
GD4['ustrb']   =  np.array([np.sqrt(-ww4['ttbx'][tInd,0])])
GD4['ustot']   =  np.array([np.sqrt(-ww4['tttx'][tInd,0])])
GD4['beta']    =  np.array([-7.72*1e-5])
f = interp1d(ww4['z'], ww4['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD4['u10']     = np.array([f(10)])
GD4['cd']      = (np.sign(GD4['ustot']) * np.square(GD4['ustot'])) / np.square(GD4['u10'])
GD4['cbeta']   = np.array([-0.46*1e2])

### GD5
GD5 = {}
GD5['ustrb']   =  np.array([np.sqrt(-ww5['ttbx'][tInd,0])])
GD5['ustot']   =  np.array([np.sqrt(-ww5['tttx'][tInd,0])])
GD5['beta']    =  np.array([-7.77*1e-5])
f = interp1d(ww5['z'], ww5['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD5['u10']     = np.array([f(10)])
GD5['cd']      = (np.sign(GD5['ustot']) * np.square(GD5['ustot'])) / np.square(GD5['u10'])
GD5['cbeta']   = np.array([-0.41*1e2])


### GD6
GD6 = {}
GD6['ustrb']   =  np.array([np.sqrt(-ww6['ttbx'][tInd,0])])
GD6['ustot']   =  np.array([np.sqrt(-ww6['tttx'][tInd,0])])
GD6['beta']    =  np.array([-7.67*1e-5])
f = interp1d(ww6['z'], ww6['wm'][tInd], kind='linear', fill_value='extrapolate', axis=0)
GD6['u10']     = np.array([f(10)])
GD6['cd']      = (np.sign(GD6['ustot']) * np.square(GD6['ustot'])) / np.square(GD6['u10'])
GD6['cbeta']   = np.array([-0.53*1e2])


### plotting data
ddr   = np.array([0.0, 45.0, 90.0, 135.0, 180.0, -90.0])
ustrb = np.array([GD1['ustrb'], GD2['ustrb'], GD3['ustrb'], GD4['ustrb'], GD5['ustrb'], GD6['ustrb']])
ustot = np.array([GD1['ustot'], GD2['ustot'], GD3['ustot'], GD4['ustot'], GD5['ustot'], GD6['ustot']])
cd    = np.array([GD1['cd'], GD2['cd'], GD3['cd'], GD4['cd'], GD5['cd'], GD6['cd']])
beta  = np.array([GD1['beta'], GD2['beta'], GD3['beta'], GD4['beta'], GD5['beta'], GD6['beta']])
# betaA = 16.0*0.008*omg**3.0*wa / 9.81 * 1.225 / 1000.0
# cbeta = beta*np.square(wc) / (omg*np.sign(ustot)*np.square(ustot)) * 1000.0 / 1.225
cbeta  = np.array([GD1['cbeta'], GD2['cbeta'], GD3['cbeta'], GD4['cbeta'], GD5['cbeta'], GD6['cbeta']])



""" -------------------------------------------------------------- plot ------------------------------------------------------------- """
fig, (ax0, ax1, ax2, ax3) = plt.subplots(1, 4) # sharey=True
fig.set_size_inches(18, 7.6)
fig.suptitle('')

### subplot0
ax0.plot(ustrb[:,0], ddr, linestyle='', markersize=12.0, marker='o', color='r', markerfacecolor='none', mew=2)
ax0.plot(ustot[:,0], ddr, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax0.set_xlabel(r"$\mathrm{u_*}$ (m/s)", fontsize=24)
ax0.set_ylabel(r"$\mathrm{\Delta \overline{\Theta}}$ ($\degree$)", fontsize=24)
ax0.set_xlim(0.05,0.2)
ax0.set_ylim(-100.0,200.0)
ax0.set_xticks(np.linspace(0.05,0.2,4))
ax0.set_yticks(np.linspace(-90.0,180.0,7))
ax0.set_yticklabels(np.round(np.linspace(-90.0,180.0,7),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=20)
ax0.grid()
ax0.text(0.05, 0.05, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)
### Legend
legends0 = [Line2D([], [], color='r', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_{*,t}$'),
            Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_*$')]
ax0.legend(handles=legends0, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
            bbox_to_anchor=(0.5, 1.2), bbox_transform=ax0.transAxes, fontsize=24)


### subplot1
ax1.plot(cd[:,0]*1e3, ddr, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax1.set_xlabel(r"$\mathrm{C_d} \times 10^3$", fontsize=24)
# ax1.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax1.set_xlim(-0.4,3.6)
ax1.set_ylim(-100.0,200.0)
ax1.set_xticks(np.linspace( 0.0,3.0,4))
ax1.set_yticks(np.linspace(-90.0,180.0,7))
ax1.set_yticklabels([])
ax1.tick_params(axis='both', which='major', labelsize=20)
ax1.grid()
ax1.text(0.05, 0.05, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)
# ### Legend
# legends1 = [Line2D([], [], color='k', linestyle='', marker='o', markerfacecolor='none', mew=2, label=r'$C_d$'),
#            Line2D([], [], color='k', linestyle='', marker='x', markerfacecolor='none', mew=2, label=r'$C_d$, Jiang')]
# ax1.legend(handles=legends1, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
#            bbox_to_anchor=(0.5, 1.15), bbox_transform=ax1.transAxes, fontsize=24)
    
### subplot2
ax2.plot(beta[:,0]*1e4, ddr, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
# ax2.plot(betaA*1e5, Ug, linestyle='', markersize=12.0, marker='+', color='k', markerfacecolor='none', mew=2)
ax2.set_xlabel(r"$\mathrm{\beta^d} \times 10^4$", fontsize=24)
ax2.set_xlim(-0.82,-0.7)
ax2.set_ylim(-100.0,200.0)
ax2.set_xticks(np.linspace(-0.8,-0.72,3))
ax2.set_yticks(np.linspace(-90.0,180.0,7))
ax2.set_yticklabels([])
ax2.tick_params(axis='both', which='major', labelsize=20)
ax2.grid()
ax2.text(0.05, 0.05, 'c', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)
# ### legend
# legends2 = [Line2D([], [], color='k', linestyle='', marker='o', markerfacecolor='none', mew=2, label=r'$\beta^d$'),
#            # Line2D([], [], color='k', linestyle='', marker='+', markerfacecolor='none', mew=2, label=r'$\beta^d$, Ardhuin'),
#            Line2D([], [], color='k', linestyle='', marker='x', markerfacecolor='none', mew=2, label=r'$\beta^d$, Jiang')]
# ax2.legend(handles=legends2, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
#            bbox_to_anchor=(0.5, 1.15), bbox_transform=ax2.transAxes, fontsize=24)

### subplot3
ax3.plot(cbeta[:,0]/1e2, ddr, linestyle='', markersize=12.0, marker='s', color='k', markerfacecolor='none', mew=2)
ax3.set_xlabel(r"$\mathrm{C^d_\beta} \times 10^{-2}$", fontsize=24, color='k')
ax3.set_xlim(-2.0,-0.2)
ax3.set_ylim(-100.0,200.0)
ax3.set_xticks(np.linspace(-2.0,-0.2,4))
ax3.set_yticks(np.linspace(-90.0,180.0,7))
ax3.set_yticklabels([])
ax3.tick_params('x', colors='k', labelsize=20)
ax3.grid()
ax3.text(0.05, 0.05, 'd', color='k', fontsize=32, weight='bold', transform=ax3.transAxes)

fig.tight_layout() # adjust the layout
saveName = 'grpe_para.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()