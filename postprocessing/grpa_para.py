#!/usr/bin/python3.8
import os
import sys
sys.path.append('/scratch/post-processing/general')
sys.path.append('/scratch/post-processing/palm/dataExt_L1')
sys.path.append('/scratch/post-processing/matplotlib')
import numpy as np
import pandas as pd
from netCDF4 import Dataset
import dataExt_palm
from dataExt_palm import *
from funcs_general import *
from fastplot import *
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import csv


""" --------------------------------------------------------- parameter -------------------------------------------------------- """
prjDir = "/scratch/projects/paper2/data/JGR-Ocean-2023JC020722"


""" --------------------------------------------------------- read data -------------------------------------------------------- """
### P2_A_0
jobName  = 'P2_A_0'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')

P2_A_0 = {}
P2_A_0['H'] = zSeq
P2_A_0['time'] = tSeq
P2_A_0['u'] = uSeq
P2_A_0['v'] = vSeq
P2_A_0['pt'] = ptSeq
P2_A_0['km'] = kmSeq
P2_A_0['wursv'] = wursvSeq
P2_A_0['wusgs'] = wusgsSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_0['wm'] = wmSeq
P2_A_0['wd'] = wdSeq
P2_A_0['u2'] = u2Seq
P2_A_0['v2'] = v2Seq
P2_A_0['w2'] = w2Seq


### P2_A_1
jobName  = 'P2_A_1'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_A_1 = {}
P2_A_1['H'] = zSeq
P2_A_1['time'] = tSeq
P2_A_1['u'] = uSeq
P2_A_1['v'] = vSeq
P2_A_1['pt'] = ptSeq
P2_A_1['km'] = kmSeq
P2_A_1['wursv'] = wursvSeq
P2_A_1['wusgs'] = wusgsSeq
P2_A_1['wusw'] = wuswSeq
P2_A_1['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_1['wm'] = wmSeq
P2_A_1['wd'] = wdSeq
P2_A_1['u2'] = u2Seq
P2_A_1['v2'] = v2Seq
P2_A_1['w2'] = w2Seq


### P2_A_2
jobName  = 'P2_A_2'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_A_2 = {}
P2_A_2['H'] = zSeq
P2_A_2['time'] = tSeq
P2_A_2['u'] = uSeq
P2_A_2['v'] = vSeq
P2_A_2['pt'] = ptSeq
P2_A_2['km'] = kmSeq
P2_A_2['wursv'] = wursvSeq
P2_A_2['wusgs'] = wusgsSeq
P2_A_2['wusw'] = wuswSeq
P2_A_2['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_2['wm'] = wmSeq
P2_A_2['wd'] = wdSeq
P2_A_2['u2'] = u2Seq
P2_A_2['v2'] = v2Seq
P2_A_2['w2'] = w2Seq


### P2_A_3
jobName  = 'P2_A_3'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_A_3 = {}
P2_A_3['H'] = zSeq
P2_A_3['time'] = tSeq
P2_A_3['u'] = uSeq
P2_A_3['v'] = vSeq
P2_A_3['pt'] = ptSeq
P2_A_3['km'] = kmSeq
P2_A_3['wursv'] = wursvSeq
P2_A_3['wusgs'] = wusgsSeq
P2_A_3['wusw'] = wuswSeq
P2_A_3['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_3['wm'] = wmSeq
P2_A_3['wd'] = wdSeq
P2_A_3['u2'] = u2Seq
P2_A_3['v2'] = v2Seq
P2_A_3['w2'] = w2Seq

### P2_A_4
jobName  = 'P2_A_4'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_A_4 = {}
P2_A_4['H'] = zSeq
P2_A_4['time'] = tSeq
P2_A_4['u'] = uSeq
P2_A_4['v'] = vSeq
P2_A_4['pt'] = ptSeq
P2_A_4['km'] = kmSeq
P2_A_4['wursv'] = wursvSeq
P2_A_4['wusgs'] = wusgsSeq
P2_A_4['wusw'] = wuswSeq
P2_A_4['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_4['wm'] = wmSeq
P2_A_4['wd'] = wdSeq
P2_A_4['u2'] = u2Seq
P2_A_4['v2'] = v2Seq
P2_A_4['w2'] = w2Seq


""" --------------------------------------------------------- reference data -------------------------------------------------------- """
""" Jiang, 2016 """
Jiang = {}
### grp A
# create data set
Jiang['A'] = {}

# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_wm_pr_grpA.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['A']['wm'] = data[:,0].reshape(5,12)
Jiang['A']['wmH']  = data[:,1].reshape(5,12)

# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_ttx_pr_grpA.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['A']['ttx']  = data[:,0].reshape(5,12)
Jiang['A']['ttxH'] = data[:,1].reshape(5,12)

# sfl data
Jiang['A']['ustrb'] = np.array([0.084, 0.124, 0.150, 0.160, 0.170])
Jiang['A']['cd']    = np.array([1.4, -0.15, -0.54, -1.2, -2.3]) * 1.0e-3
Jiang['A']['beta']  = np.array([0.0, 0.0828, 0.0465, 0.0251, 0.0132]) * 1.225 / 1000.0


""" --------------------------------------------------------- processing data -------------------------------------------------------- """
### FLAT
FLAT = {}
FLAT['ustrb'] =  np.sqrt(-P2_A_0['wursv'][-1,0]-P2_A_0['wusgs'][-1,0])
FLAT['ustot'] =  np.sqrt(-P2_A_0['wursv'][-1,0]-P2_A_0['wusgs'][-1,0])
f     = interp1d(P2_A_0['H'], P2_A_0['wm'][-1], kind='cubic', fill_value='extrapolate', axis=0)
FLAT['u10']   =  f(10)
FLAT['cd']    =  np.sign(FLAT['ustot']) * np.square(FLAT['ustot']) / np.square(FLAT['u10'])


### SWA1
SWA1 = {}
SWA1['ustrb']   =  np.array([np.sqrt(-P2_A_1['wursv'][-1,0]-P2_A_1['wusgs'][-1,0])])
SWA1['ustot']   =  np.array([np.sqrt(-P2_A_1['wursv'][-1,0]-P2_A_1['wusgs'][-1,0]-P2_A_1['wusw'][-1,0])])
SWA1['beta']    =  np.array([0.0150])

f     = interp1d(P2_A_1['H'], P2_A_1['wm'][-1], kind='cubic', fill_value='extrapolate', axis=0)
SWA1['u10']     =  np.array([f(10)])
SWA1['cd']      =  (np.sign(SWA1['ustot']) * np.square(SWA1['ustot'])) / np.square(SWA1['u10'])



### SWA2
SWA2 = {}
SWA2['ustrb']   =  np.array([np.sqrt(-P2_A_2['wursv'][-1,0]-P2_A_2['wusgs'][-1,0])])
SWA2['ustot']   =  np.array([-np.sqrt(P2_A_2['wursv'][-1,0]+P2_A_2['wusgs'][-1,0]+P2_A_2['wusw'][-1,0])])
SWA2['beta']    =  np.array([0.0350])

f     = interp1d(P2_A_2['H'], P2_A_2['wm'][-1], kind='cubic', fill_value='extrapolate', axis=0)
SWA2['u10']     =  np.array([f(10)])
SWA2['cd']      =  (np.sign(SWA2['ustot']) * np.square(SWA2['ustot'])) / np.square(SWA2['u10'])


### SWA3
SWA3 = {}
SWA3['ustrb']   =  np.array([np.sqrt(-P2_A_3['wursv'][-1,0]-P2_A_3['wusgs'][-1,0])])
SWA3['ustot']   =  np.array([-np.sqrt(P2_A_3['wursv'][-1,0]+P2_A_3['wusgs'][-1,0]+P2_A_3['wusw'][-1,0])])
SWA3['beta']    =  np.array([0.0264])

f     = interp1d(P2_A_3['H'], P2_A_3['wm'][-1], kind='cubic', fill_value='extrapolate', axis=0)
SWA3['u10']     =  np.array([f(10)])
SWA3['cd']      =  (np.sign(SWA3['ustot']) * np.square(SWA3['ustot'])) / np.square(SWA3['u10'])


### SWA4
SWA4 = {}
SWA4['ustrb']   =  np.array([np.sqrt(-P2_A_4['wursv'][-1,0]-P2_A_4['wusgs'][-1,0])])
SWA4['ustot']   =  np.array([-np.sqrt(P2_A_4['wursv'][-1,0]+P2_A_4['wusgs'][-1,0]+P2_A_4['wusw'][-1,0])])
SWA4['beta']    =  np.array([0.0143])

f     = interp1d(P2_A_4['H'], P2_A_4['wm'][-1], kind='cubic', fill_value='extrapolate', axis=0)
SWA4['u10']     =  np.array([f(10)])
SWA4['cd']      =  (np.sign(SWA4['ustot']) * np.square(SWA4['ustot'])) / np.square(SWA4['u10'])


### wave parameters
wa  = np.array([[0.5093, 1.0186, 2.0372, 4.0744]]).T
wl  = np.array([[32, 64, 128, 256]]).T
wn  = 2.0*np.pi / wl
omg = np.sqrt(wn*9.81)
wc  = omg / wn

### plotting data
ustrb = np.array([SWA1['ustrb'], SWA2['ustrb'], SWA3['ustrb'], SWA4['ustrb']])
ustot = np.array([SWA1['ustot'], SWA2['ustot'], SWA3['ustot'], SWA4['ustot']])
cd    = np.array([SWA1['cd'], SWA2['cd'], SWA3['cd'], SWA4['cd']])
beta  = np.array([SWA1['beta'], SWA2['beta'], SWA3['beta'], SWA4['beta']]) * 1.225 / 1000.0
betaA = 16.0*0.008*omg**3.0*wa / 9.81 * 1.225 / 1000.0
# cbeta = beta*np.square(wc) / (omg*np.sign(ustot)*np.square(ustot)) * 1000.0 / 1.225
cbeta = -beta*np.square(wc) / (omg*np.square(ustot)) * 1000.0 / 1.225



""" -------------------------------------------------------------- plot ------------------------------------------------------------- """
fig, (ax0, ax1, ax2, ax3) = plt.subplots(1, 4) # sharey=True
fig.set_size_inches(18, 7.8)
fig.suptitle('')

### subplot0
ax0.plot(Jiang['A']['ustrb'], np.append(0, wl), linestyle='', markersize=12.0, marker='x', color='r', mew=2)
ax0.plot(FLAT['ustrb'], 0, linestyle='', markersize=12.0, marker='o', color='r', markerfacecolor='none', mew=2)
ax0.plot(ustrb[:,0], wl, linestyle='', markersize=12.0, marker='o', color='r', markerfacecolor='none', mew=2)
ax0.plot(FLAT['ustot'], 0, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax0.plot(ustot[:,0], wl, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax0.set_xlabel(r"$\mathrm{u_*}$ ($\mathrm{m/s}$)", fontsize=24)
ax0.set_ylabel(r'$\mathrm{\lambda}$ (m)', fontsize=24)
ax0.set_xlim(-0.2,0.2)
ax0.set_ylim(-20.0,280)
ax0.set_xticks(np.linspace(-0.2,0.2,5))
ax0.set_yticks(np.linspace(0,250,6))
ax0.set_yticklabels(np.round(np.linspace(0,250,6),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=24)
ax0.grid()
ax0.text(0.05, 0.04, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)
### Legend
legends0 = [Line2D([], [], color='r', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_{*,t}$'),
            Line2D([], [], color='r', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$u_{*,t}$, Jiang'),
            Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_*$')]
ax0.legend(handles=legends0, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.3), bbox_transform=ax0.transAxes, fontsize=24)

### subplot1
ax1.plot(Jiang['A']['cd']*1e3, np.append(0, wl), linestyle='', markersize=12.0, marker='x', color='k', mew=2)
ax1.plot(FLAT['cd']*1e3, 0, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax1.plot(cd[:,0]*1e3, wl, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax1.set_xlabel(r"$\mathrm{C_d} \times 10^{3}$", fontsize=24)
# ax1.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax1.set_xlim(-2.6, 1.6)
ax1.set_ylim(-20.0,280.0)
ax1.set_xticks(np.linspace(-2.6,1.6,4))
ax1.set_yticks(np.linspace(0,250,6))
ax1.set_yticklabels([])
ax1.ticklabel_format(style='sci', axis='x', scilimits=(0,0))
ax1.tick_params(axis='both', which='major', labelsize=24)
ax1.grid()
ax1.text(0.05, 0.04, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)
### Legend
legends1 = [Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$C_d$'),
           Line2D([], [], color='k', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$C_d$, Jiang')]
ax1.legend(handles=legends1, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.24), bbox_transform=ax1.transAxes, fontsize=24)

### subplot2
ax2.plot(-Jiang['A']['beta'][1:]*1e4, wl, linestyle='', markersize=12.0, marker='x', color='k', mew=2)
ax2.plot(-beta[:,0]*1e4, wl, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
# ax2.plot(betaA, wl, linestyle='', markersize=12.0, marker='+', color='k', markerfacecolor='none', mew=2)
ax2.set_xlabel(r"$\mathrm{\beta^d} \times 10^{-4}$", fontsize=24)
ax2.set_xlim(-1.2,0.0)
ax2.set_ylim(-20.0,280.0)
ax2.set_xticks(np.linspace(-1.2,0.0,4))
ax2.set_yticks(np.linspace(0,250,6))
ax2.set_yticklabels([])
ax2.tick_params(axis='both', which='major', labelsize=24)
ax2.grid()
ax2.text(0.05, 0.04, 'c', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)
### legend
legends2 = [Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$'),
           # Line2D([], [], color='k', linestyle='', marker='+', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$, Ardhuin'),
           Line2D([], [], color='k', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$, Jiang')]
ax2.legend(handles=legends2, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.24), bbox_transform=ax2.transAxes, fontsize=24)

### subplot3
ax3.plot(cbeta[:,0]/1e2, wl, linestyle='', markersize=12.0, marker='s', color='k', markerfacecolor='none', mew=2)
ax3.set_xlabel(r"$\mathrm{C^d_\beta} \times 10^{-2}$", fontsize=24, color='k')
ax3.set_xlim(-20,-0)
ax3.set_ylim(-20.0,280.0)
ax3.set_xticks(np.linspace(-20,-0,5))
ax3.set_yticks(np.linspace(0,250,6))
ax3.set_yticklabels([])
ax3.tick_params(axis='both', which='major', labelsize=24)
ax3.grid()
ax3.text(0.05, 0.04, 'd', color='k', fontsize=32, weight='bold', transform=ax3.transAxes)

fig.tight_layout() # adjust the layout
saveName = 'grpa_para.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()


