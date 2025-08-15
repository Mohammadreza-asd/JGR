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
### P2_C_0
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

P2_C_0 = {}
P2_C_0['H'] = zSeq
P2_C_0['time'] = tSeq
P2_C_0['u'] = uSeq
P2_C_0['v'] = vSeq
P2_C_0['pt'] = ptSeq
P2_C_0['km'] = kmSeq
P2_C_0['wursv'] = wursvSeq
P2_C_0['wusgs'] = wusgsSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_0['wm'] = wmSeq
P2_C_0['wd'] = wdSeq
P2_C_0['u2'] = u2Seq
P2_C_0['v2'] = v2Seq
P2_C_0['w2'] = w2Seq


### P2_C_2
jobName  = 'P2_A_3'
outputDir = prjDir + '/groupA/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_C_2 = {}
P2_C_2['H'] = zSeq
P2_C_2['time'] = tSeq
P2_C_2['u'] = uSeq
P2_C_2['v'] = vSeq
P2_C_2['pt'] = ptSeq
P2_C_2['km'] = kmSeq
P2_C_2['wursv'] = wursvSeq
P2_C_2['wusgs'] = wusgsSeq
P2_C_2['wvrsv'] = wvrsvSeq
P2_C_2['wvsgs'] = wvsgsSeq
P2_C_2['wusw'] = wuswSeq
P2_C_2['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_2['wm'] = wmSeq
P2_C_2['wd'] = wdSeq
P2_C_2['u2'] = u2Seq
P2_C_2['v2'] = v2Seq
P2_C_2['w2'] = w2Seq


### P2_C_3
jobName  = 'P2_C_3'
outputDir = prjDir + '/groupC/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(1)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_C_3 = {}
P2_C_3['H'] = zSeq
P2_C_3['time'] = tSeq
P2_C_3['u'] = uSeq
P2_C_3['v'] = vSeq
P2_C_3['pt'] = ptSeq
P2_C_3['km'] = kmSeq
P2_C_3['wursv'] = wursvSeq
P2_C_3['wusgs'] = wusgsSeq
P2_C_3['wvrsv'] = wvrsvSeq
P2_C_3['wvsgs'] = wvsgsSeq
P2_C_3['wusw'] = wuswSeq
P2_C_3['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_3['wm'] = wmSeq
P2_C_3['wd'] = wdSeq
P2_C_3['u2'] = u2Seq
P2_C_3['v2'] = v2Seq
P2_C_3['w2'] = w2Seq


### P2_C_4
jobName  = 'P2_C_4'
outputDir = prjDir + '/groupC/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(3)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_C_4 = {}
P2_C_4['H'] = zSeq
P2_C_4['time'] = tSeq
P2_C_4['u'] = uSeq
P2_C_4['v'] = vSeq
P2_C_4['pt'] = ptSeq
P2_C_4['km'] = kmSeq
P2_C_4['wursv'] = wursvSeq
P2_C_4['wusgs'] = wusgsSeq
P2_C_4['wvrsv'] = wvrsvSeq
P2_C_4['wvsgs'] = wvsgsSeq
P2_C_4['wusw'] = wuswSeq
P2_C_4['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_4['wm'] = wmSeq
P2_C_4['wd'] = wdSeq
P2_C_4['u2'] = u2Seq
P2_C_4['v2'] = v2Seq
P2_C_4['w2'] = w2Seq


### P2_C_5
jobName  = 'P2_C_5'
outputDir = prjDir + '/groupC/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(2)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_C_5 = {}
P2_C_5['H'] = zSeq
P2_C_5['time'] = tSeq
P2_C_5['u'] = uSeq
P2_C_5['v'] = vSeq
P2_C_5['pt'] = ptSeq
P2_C_5['km'] = kmSeq
P2_C_5['wursv'] = wursvSeq
P2_C_5['wusgs'] = wusgsSeq
P2_C_5['wvrsv'] = wvrsvSeq
P2_C_5['wvsgs'] = wvsgsSeq
P2_C_5['wusw'] = wuswSeq
P2_C_5['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_5['wm'] = wmSeq
P2_C_5['wd'] = wdSeq
P2_C_5['u2'] = u2Seq
P2_C_5['v2'] = v2Seq
P2_C_5['w2'] = w2Seq


### P2_C_6
jobName  = 'P2_C_6'
outputDir = prjDir + '/groupC/' + jobName + '/OUTPUT'
clist = [f".{i:03d}" for i in range(2)]
tSeq, zSeq, uSeq  = prdataExt_palm(outputDir, jobName, clist, 'u')
tSeq, zSeq, vSeq  = prdataExt_palm(outputDir, jobName, clist, 'v')
tSeq, zSeq, ptSeq  = prdataExt_palm(outputDir, jobName, clist, 'theta')
tSeq, zSeq, kmSeq  = prdataExt_palm(outputDir, jobName, clist, 'km')
tSeq, zSeq, wursvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*u*')
tSeq, zSeq, wusgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"u"')
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
tSeq, zSeq, u2Seq  = prdataExt_palm(outputDir, jobName, clist, 'u*2')
tSeq, zSeq, v2Seq  = prdataExt_palm(outputDir, jobName, clist, 'v*2')
tSeq, zSeq, w2Seq  = prdataExt_palm(outputDir, jobName, clist, 'w*2')
tSeq, zSeq, wuswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mflx_sw')
tSeq, zSeq, wvswSeq  = prdataExt_palm(outputDir, jobName, clist, 'mfly_sw')

P2_C_6 = {}
P2_C_6['H'] = zSeq
P2_C_6['time'] = tSeq
P2_C_6['u'] = uSeq
P2_C_6['v'] = vSeq
P2_C_6['pt'] = ptSeq
P2_C_6['km'] = kmSeq
P2_C_6['wursv'] = wursvSeq
P2_C_6['wusgs'] = wusgsSeq
P2_C_6['wvrsv'] = wvrsvSeq
P2_C_6['wvsgs'] = wvsgsSeq
P2_C_6['wusw'] = wuswSeq
P2_C_6['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_C_6['wm'] = wmSeq
P2_C_6['wd'] = wdSeq
P2_C_6['u2'] = u2Seq
P2_C_6['v2'] = v2Seq
P2_C_6['w2'] = w2Seq



""" --------------------------------------------------------- reference data -------------------------------------------------------- """
""" Jiang, 2016 """
Jiang = {}
### grp A
# create data set
Jiang['C'] = {}

# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_wm_pr_grpC.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['C']['wm'] = data[:,0].reshape(6,12)
Jiang['C']['wmH']  = data[:,1].reshape(6,12)

# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_ttx_pr_grpC.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['C']['ttx']  = data[:,0].reshape(6,12)
Jiang['C']['ttxH'] = data[:,1].reshape(6,12)

# sfl data
Jiang['C']['ustrb'] = np.array([0.160, 0.164, 0.240, 0.140, 0.144])
Jiang['C']['cd']    = np.array([-1.2, -0.28, 1.4, 292, 22]) * 1.0e-3
Jiang['C']['beta']  = np.array([0.0257, 0.0228, 0.0013, 0.0573, 0.066]) * 1.225 / 1000.0


""" --------------------------------------------------------- processing data -------------------------------------------------------- """
### SWC1
SWC1 = {}
SWC1['ustrb']   =  np.array([ np.sqrt(-P2_C_2['wursv'][-1,0]-P2_C_2['wusgs'][-1,0])])
SWC1['ustot']   =  np.array([-np.sqrt(P2_C_2['wursv'][-1,0]+P2_C_2['wusgs'][-1,0]+P2_C_2['wusw'][-1,0])])
SWC1['beta']    =  np.array([0.0210])

f     = interp1d(P2_C_2['H'], P2_C_2['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
SWC1['u10']     =  np.array([f(10)])
SWC1['cd']      =  (np.sign(SWC1['ustot']) * np.square(SWC1['ustot'])) / np.square(SWC1['u10'])



### SWC2
SWC2 = {}
SWC2['ustrb']   =  np.array([np.sqrt(-P2_C_3['wursv'][-1,0]-P2_C_3['wusgs'][-1,0])])
SWC2['ustot']   =  np.array([-np.sqrt(P2_C_3['wursv'][-1,0]+P2_C_3['wusgs'][-1,0]+P2_C_3['wusw'][-1,0])])
SWC2['beta']    =  np.array([0.0112])

f     = interp1d(P2_C_3['H'], P2_C_3['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
SWC2['u10']     =  np.array([f(10)])
SWC2['cd']      =  (np.sign(SWC2['ustot']) * np.square(SWC2['ustot'])) / np.square(SWC2['u10'])


### SWC3
SWC3 = {}
SWC3['ustrb']   =  np.array([ np.sqrt(-P2_C_4['wursv'][-1,0]-P2_C_4['wusgs'][-1,0])])
SWC3['ustot']   =  np.array([ np.sqrt(-P2_C_4['wursv'][-1,0]-P2_C_4['wusgs'][-1,0]-P2_C_4['wusw'][-1,0])])
SWC3['beta']    =  np.array([0.0015])

f     = interp1d(P2_C_4['H'], P2_C_4['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
SWC3['u10']     =  np.array([f(10)])
SWC3['cd']      =  (np.sign(SWC3['ustot']) * np.square(SWC3['ustot'])) / np.square(SWC3['u10'])


### SWC4
SWC4 = {}
SWC4['ustrb']   =  np.array([-np.sqrt(P2_C_5['wursv'][-1,0]+P2_C_5['wusgs'][-1,0])])
SWC4['ustot']   =  np.array([np.sqrt(-P2_C_5['wursv'][-1,0]-P2_C_5['wusgs'][-1,0]-P2_C_5['wusw'][-1,0])])
SWC4['beta']    =  np.array([0.0402])

f     = interp1d(P2_C_5['H'], P2_C_5['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
SWC4['u10']     =  np.array([f(10)])
SWC4['cd']      =  (np.sign(SWC4['ustot']) * np.square(SWC4['ustot'])) / np.square(SWC4['u10'])


### SWC5
SWC5 = {}
SWC5['ustrb']   =  np.array([-np.sqrt(P2_C_6['wursv'][-1,0]+P2_C_6['wusgs'][-1,0])])
SWC5['ustot']   =  np.array([np.sqrt(-P2_C_6['wursv'][-1,0]-P2_C_6['wusgs'][-1,0]-P2_C_6['wusw'][-1,0])])
SWC5['beta']    =  np.array([0.082])

f     = interp1d(P2_C_6['H'], P2_C_6['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
SWC5['u10']     =  np.array([f(10)])
SWC5['cd']      =  (np.sign(SWC5['ustot']) * np.square(SWC5['ustot'])) / np.square(SWC5['u10'])


### wave parameters
Ug  = np.array([[3.0, 5.0, 10.0, -3.0, -5.0]]).T
wa  = np.array([[2.0372, 2.0372, 2.0372, 2.0372, 2.0372]]).T
wl  = np.array([[128, 128, 128, 128, 128]]).T
wn  = 2.0*np.pi / wl
omg = np.sqrt(wn*9.81)
wc  = omg / wn
wg  = wc / Ug


### plotting data
ustrb = np.array([SWC1['ustrb'], SWC2['ustrb'], SWC3['ustrb'], SWC4['ustrb'], SWC5['ustrb']])
ustot = np.array([SWC1['ustot'], SWC2['ustot'], SWC3['ustot'], SWC4['ustot'], SWC5['ustot']])
cd    = np.array([SWC1['cd'], SWC2['cd'], SWC3['cd'], SWC4['cd'], SWC5['cd']])
beta  = np.array([SWC1['beta'], SWC2['beta'], SWC3['beta'], SWC4['beta'], SWC5['beta']]) * 1.225 / 1000.0
betaA = 16.0*0.008*omg**3.0*wa / 9.81 * 1.225 / 1000.0
# cbeta = beta*np.square(wc) / (omg*np.sign(ustot)*np.square(ustot)) * 1000.0 / 1.225
cbeta = -beta*np.square(wc) / (omg*np.square(ustot)) * 1000.0 / 1.225



""" -------------------------------------------------------------- plot ------------------------------------------------------------- """
fig, (ax0, ax1, ax2, ax3) = plt.subplots(1, 4) # sharey=True
fig.set_size_inches(18, 7.8)
fig.suptitle('')

### subplot0
ax0.plot(Jiang['C']['ustrb'], Ug, linestyle='', markersize=12.0, marker='x', color='r', mew=2)
ax0.plot(ustrb[:,0], Ug, linestyle='', markersize=12.0, marker='o', color='r', markerfacecolor='none', mew=2)
ax0.plot(ustot[:,0], Ug, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax0.set_xlabel(r"$\mathrm{u_*}$ (m/s)", fontsize=24)
ax0.set_ylabel(r"$\mathrm{U_g}$ (m/s)", fontsize=24)
ax0.set_xlim(-0.4,0.4)
ax0.set_ylim(-8.0,12.0)
ax0.set_xticks(np.linspace(-0.4,0.4,5))
ax0.set_yticks(np.linspace(-8.0,12.0,6))
ax0.set_yticklabels(np.round(np.linspace(-8.0,12.0,6),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=24)
ax0.grid()
ax0.text(0.05, 0.05, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)
### Legend
legends0 = [Line2D([], [], color='r', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_{*,t}$'),
            Line2D([], [], color='r', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$u_{*,t}$, Jiang'),
            Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$u_*$')]
ax0.legend(handles=legends0, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.3), bbox_transform=ax0.transAxes, fontsize=24)

### subplot1
ax1.plot(Jiang['C']['cd']*1e3, Ug, linestyle='', markersize=12.0, marker='x', color='k', mew=2)
ax1.plot(cd[:,0]*1e3, Ug, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
ax1.set_xlabel(r"$\mathrm{C_d} \times 10^3$", fontsize=24)
# ax1.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax1.set_xlim(-4,28)
ax1.set_ylim(-8.0,12.0)
ax1.set_xticks(np.linspace(-0.0,24,5))
ax1.set_yticks(np.linspace(-8.0,12.0,6))
ax1.set_yticklabels([])
ax1.tick_params(axis='both', which='major', labelsize=24)
ax1.grid()
ax1.text(0.05, 0.05, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)
### Legend
legends1 = [Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$C_d$'),
            Line2D([], [], color='k', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$C_d$, Jiang')]
ax1.legend(handles=legends1, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.24), bbox_transform=ax1.transAxes, fontsize=24)
    
### subplot2
ax2.plot(-Jiang['C']['beta']*1e4, Ug, linestyle='', markersize=12.0, marker='x', color='k', mew=2)
ax2.plot(-beta[:,0]*1e4, Ug, linestyle='', markersize=12.0, marker='o', color='k', markerfacecolor='none', mew=2)
# ax2.plot(betaA*1e5, Ug, linestyle='', markersize=12.0, marker='+', color='k', markerfacecolor='none', mew=2)
ax2.set_xlabel(r"$\mathrm{\beta^d} \times 10^4$", fontsize=24)
ax2.set_xlim(-1.2,0.1)
ax2.set_ylim(-8.0,12.0)
ax2.set_xticks(np.linspace(-1.2,0.0,4))
ax2.set_yticks(np.linspace(-8.0,12.0,6))
ax2.set_yticklabels([])
ax2.tick_params(axis='both', which='major', labelsize=24)
ax2.grid()
ax2.text(0.05, 0.05, 'c', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)
### legend
legends2 = [Line2D([], [], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$'),
           # Line2D([], [], color='k', linestyle='', marker='+', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$, Ardhuin'),
            Line2D([], [], color='k', linestyle='', marker='x', markersize=12, markerfacecolor='none', mew=2, label=r'$\beta^d$, Jiang')]
ax2.legend(handles=legends2, loc="upper center", ncol=2, columnspacing=0.002, handletextpad=0.002, \
           bbox_to_anchor=(0.5, 1.24), bbox_transform=ax2.transAxes, fontsize=24)

### subplot3
ax3.plot(cbeta[:,0]/1e2, Ug, linestyle='', markersize=12.0, marker='s', color='k', markerfacecolor='none', mew=2)
ax3.set_xlabel(r"$\mathrm{C^d_\beta} \times 10^{-2}$", fontsize=24, color='k')
ax3.set_xlim(-9,3)
ax3.set_ylim(-8.0,12.0)
ax3.set_xticks(np.linspace(-9,3,4))
ax3.set_yticks(np.linspace(-8,12.0,6))
ax3.set_yticklabels([])
ax3.tick_params('x', colors='k', labelsize=24)
ax3.grid()
ax3.text(0.05, 0.05, 'd', color='k', fontsize=32, weight='bold', transform=ax3.transAxes)

fig.tight_layout() # adjust the layout
# saveName = 'grpc_para.jpg'
# saveDir = '/scratch/projects/paper2/fig'
# if not os.path.exists(saveDir):
#     os.makedirs(saveDir)
# plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()