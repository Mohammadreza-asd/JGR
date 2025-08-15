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
### P2_B_0
jobName  = 'P2_A_0'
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

P2_B_0 = {}
P2_B_0['H'] = zSeq
P2_B_0['time'] = tSeq
P2_B_0['u'] = uSeq
P2_B_0['v'] = vSeq
P2_B_0['pt'] = ptSeq
P2_B_0['km'] = kmSeq
P2_B_0['wursv'] = wursvSeq
P2_B_0['wusgs'] = wusgsSeq
P2_B_0['wvrsv'] = wvrsvSeq
P2_B_0['wvsgs'] = wvsgsSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_B_0['wm'] = wmSeq
P2_B_0['wd'] = wdSeq
P2_B_0['u2'] = u2Seq
P2_B_0['v2'] = v2Seq
P2_B_0['w2'] = w2Seq


### P2_B_1
jobName  = 'P2_B_1'
outputDir = prjDir + '/groupB/' + jobName + '/OUTPUT'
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

P2_B_1 = {}
P2_B_1['H'] = zSeq
P2_B_1['time'] = tSeq
P2_B_1['u'] = uSeq
P2_B_1['v'] = vSeq
P2_B_1['pt'] = ptSeq
P2_B_1['km'] = kmSeq
P2_B_1['wursv'] = wursvSeq
P2_B_1['wusgs'] = wusgsSeq
P2_B_1['wvrsv'] = wvrsvSeq
P2_B_1['wvsgs'] = wvsgsSeq
P2_B_1['wusw'] = wuswSeq
P2_B_1['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_B_1['wm'] = wmSeq
P2_B_1['wd'] = wdSeq
P2_B_1['u2'] = u2Seq
P2_B_1['v2'] = v2Seq
P2_B_1['w2'] = w2Seq



### P2_B_2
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

P2_B_2 = {}
P2_B_2['H'] = zSeq
P2_B_2['time'] = tSeq
P2_B_2['u'] = uSeq
P2_B_2['v'] = vSeq
P2_B_2['pt'] = ptSeq
P2_B_2['km'] = kmSeq
P2_B_2['wursv'] = wursvSeq
P2_B_2['wusgs'] = wusgsSeq
P2_B_2['wvrsv'] = wvrsvSeq
P2_B_2['wvsgs'] = wvsgsSeq
P2_B_2['wusw'] = wuswSeq
P2_B_2['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_B_2['wm'] = wmSeq
P2_B_2['wd'] = wdSeq
P2_B_2['u2'] = u2Seq
P2_B_2['v2'] = v2Seq
P2_B_2['w2'] = w2Seq



### P2_B_3
jobName  = 'P2_B_3'
outputDir = prjDir + '/groupB/' + jobName + '/OUTPUT'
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

P2_B_3 = {}
P2_B_3['H'] = zSeq
P2_B_3['time'] = tSeq
P2_B_3['u'] = uSeq
P2_B_3['v'] = vSeq
P2_B_3['pt'] = ptSeq
P2_B_3['km'] = kmSeq
P2_B_3['wursv'] = wursvSeq
P2_B_3['wusgs'] = wusgsSeq
P2_B_3['wvrsv'] = wvrsvSeq
P2_B_3['wvsgs'] = wvsgsSeq
P2_B_3['wusw'] = wuswSeq
P2_B_3['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_B_3['wm'] = wmSeq
P2_B_3['wd'] = wdSeq
P2_B_3['u2'] = u2Seq
P2_B_3['v2'] = v2Seq
P2_B_3['w2'] = w2Seq


### P2_B_4
jobName  = 'P2_B_4'
outputDir = prjDir + '/groupB/' + jobName + '/OUTPUT'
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

P2_B_4 = {}
P2_B_4['H'] = zSeq
P2_B_4['time'] = tSeq
P2_B_4['u'] = uSeq
P2_B_4['v'] = vSeq
P2_B_4['pt'] = ptSeq
P2_B_4['km'] = kmSeq
P2_B_4['wursv'] = wursvSeq
P2_B_4['wusgs'] = wusgsSeq
P2_B_4['wvrsv'] = wvrsvSeq
P2_B_4['wvsgs'] = wvsgsSeq
P2_B_4['wusw'] = wuswSeq
P2_B_4['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_B_4['wm'] = wmSeq
P2_B_4['wd'] = wdSeq
P2_B_4['u2'] = u2Seq
P2_B_4['v2'] = v2Seq
P2_B_4['w2'] = w2Seq


""" -------------------------------------------------------- calculation -------------------------------------------------------- """
### SWB0
f = interp1d(P2_B_0['H'], P2_B_0['wm'][-1])
U10 = f(10.0); print(U10)
us  = ((P2_B_0['wursv'][-1,0]+P2_B_0['wusgs'][-1,0])**2.0 + \
      (P2_B_0['wvrsv'][-1,0]+P2_B_0['wvsgs'][-1,0])**2.0)**0.25; print(us)
age = 14.1/us; print(age)

### SWB1
f = interp1d(P2_B_1['H'], P2_B_1['wm'][-1])
U10 = f(10.0); print(U10)
tsw = (P2_B_1['wusw'][-1,0]**2.0 + P2_B_1['wvsw'][-1,0]**2.0)**0.5; print(tsw)
us  = ((P2_B_1['wursv'][-1,0]+P2_B_1['wusgs'][-1,0]+P2_B_1['wusw'][-1,0])**2.0 + \
      (P2_B_1['wvrsv'][-1,0]+P2_B_1['wvsgs'][-1,0]+P2_B_1['wvsw'][-1,0])**2.0)**0.25; print(us)
age = 14.1/us; print(age)
    
### SWB2
f = interp1d(P2_B_2['H'], P2_B_2['wm'][-1])
U10 = f(10.0); print(U10)
tsw = (P2_B_2['wusw'][-1,0]**2.0 + P2_B_2['wvsw'][-1,0]**2.0)**0.5; print(tsw)
us  = ((P2_B_2['wursv'][-1,0]+P2_B_2['wusgs'][-1,0]+P2_B_2['wusw'][-1,0])**2.0 + \
      (P2_B_2['wvrsv'][-1,0]+P2_B_2['wvsgs'][-1,0]+P2_B_2['wvsw'][-1,0])**2.0)**0.25; print(us)
age = 14.1/us; print(age)

### SWB3
f = interp1d(P2_B_3['H'], P2_B_3['wm'][-1])
U10 = f(10.0); print(U10)
tsw = (P2_B_3['wusw'][-1,0]**2.0 + P2_B_3['wvsw'][-1,0]**2.0)**0.5; print(tsw)
us  = ((P2_B_3['wursv'][-1,0]+P2_B_3['wusgs'][-1,0]+P2_B_3['wusw'][-1,0])**2.0 + \
      (P2_B_3['wvrsv'][-1,0]+P2_B_3['wvsgs'][-1,0]+P2_B_3['wvsw'][-1,0])**2.0)**0.25; print(us)
age = 14.1/us; print(age)

### SWB4
f = interp1d(P2_B_3['H'], P2_B_4['wm'][-1])
U10 = f(10.0); print(U10)
tsw = (P2_B_4['wusw'][-1,0]**2.0 + P2_B_4['wvsw'][-1,0]**2.0)**0.5; print(tsw)
us  = ((P2_B_4['wursv'][-1,0]+P2_B_4['wusgs'][-1,0]+P2_B_4['wusw'][-1,0])**2.0 + \
      (P2_B_4['wvrsv'][-1,0]+P2_B_4['wvsgs'][-1,0]+P2_B_4['wvsw'][-1,0])**2.0)**0.25; print(us)
age = 14.1/us; print(age)


""" --------------------------------------------------------- reference data -------------------------------------------------------- """
""" Jiang, 2016 """
Jiang = {}
### grp A
# create data set
Jiang['B'] = {}
# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_wm_pr_grpB.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['B']['wm'] = data[:,0].reshape(5,12)
Jiang['B']['wmH']  = data[:,1].reshape(5,12)
# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_w2_pr_grpB.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['B']['w2'] = data[:,0].reshape(5,12)
Jiang['B']['w2H']  = data[:,1].reshape(5,12)


""" --------------------------------------------------------- plotting -------------------------------------------------------- """
Ug = 3.0
zi = 300.0


fig, axs = plt.subplots(2, 2, sharey=True)
fig.set_size_inches(12, 12)
fig.suptitle('')
### subplot0
axs[0,0].plot(Jiang['B']['wm'][0]  , Jiang['B']['wmH'][0], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='k')
axs[0,0].plot(Jiang['B']['wm'][1]  , Jiang['B']['wmH'][1], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='r')
axs[0,0].plot(Jiang['B']['wm'][2]  , Jiang['B']['wmH'][2], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='b')
axs[0,0].plot(Jiang['B']['wm'][3]  , Jiang['B']['wmH'][3], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='g')
axs[0,0].plot(Jiang['B']['wm'][4]  , Jiang['B']['wmH'][4], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='m')
axs[0,0].plot(P2_B_0['u'][-1]/Ug, P2_B_0['H']/zi, label='GA0', linewidth=2.0, marker='', linestyle='-', color='k')
axs[0,0].plot(P2_B_1['u'][-1]/Ug, P2_B_1['H']/zi, label='GA1', linewidth=2.0, marker='', linestyle='-', color='r')
axs[0,0].plot(P2_B_2['u'][-1]/Ug, P2_B_2['H']/zi, label='GA2', linewidth=2.0, marker='', linestyle='-', color='b')
axs[0,0].plot(P2_B_3['u'][-1]/Ug, P2_B_3['H']/zi, label='GA3', linewidth=2.0, marker='', linestyle='-', color='g')
axs[0,0].plot(P2_B_4['u'][-1]/Ug, P2_B_4['H']/zi, label='GA4', linewidth=2.0, marker='', linestyle='-', color='m')
axs[0,0].set_xlabel(r"$\mathrm{\overline{u}/U_g}$", fontsize=24)
axs[0,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[0,0].set_xlim(0.4, 2.0)
axs[0,0].set_ylim(0.0, 1.0)
axs[0,0].set_xticks(np.linspace(0.4,2.0,5))
axs[0,0].set_xticklabels(np.round(np.linspace(0.4,2.0,5),2), rotation=0)
axs[0,0].set_yticks(np.linspace(0,1.0,6))
axs[0,0].set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
axs[0,0].tick_params(axis='both', which='major', labelsize=24)
axs[0,0].grid()
axs[0,0].text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=axs[0,0].transAxes)

### subplot1
axs[0,1].plot(P2_B_0['wd'][-1][1:], P2_B_0['H'][1:]/zi, label='P2_B_0', linewidth=2.0, marker='', linestyle='-', color='k')
axs[0,1].plot(P2_B_1['wd'][-1][1:], P2_B_1['H'][1:]/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
axs[0,1].plot(P2_B_2['wd'][-1][1:], P2_B_2['H'][1:]/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
axs[0,1].plot(P2_B_3['wd'][-1][1:], P2_B_3['H'][1:]/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
axs[0,1].plot(P2_B_4['wd'][-1][1:], P2_B_4['H'][1:]/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
axs[0,1].set_xlabel(r"$\mathrm{\overline{\Theta}}$ ($\degree$)", fontsize=24)
axs[0,1].set_xlim(250.0, 300.0)
axs[0,1].set_xticks(np.linspace(250,300,6))
axs[0,1].tick_params(axis='both', which='major', labelsize=24)
axs[0,1].grid()
axs[0,1].text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=axs[0,1].transAxes)

### subplot2
axs[1,0].plot(P2_B_0['u2'][-1] + P2_B_0['v2'][-1], P2_B_0['H']/zi, label='P2_B_0', linewidth=2.0, marker='', linestyle='-', color='k')
axs[1,0].plot(P2_B_1['u2'][-1] + P2_B_1['v2'][-1], P2_B_1['H']/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
axs[1,0].plot(P2_B_2['u2'][-1] + P2_B_2['v2'][-1], P2_B_2['H']/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
axs[1,0].plot(P2_B_3['u2'][-1] + P2_B_3['v2'][-1], P2_B_3['H']/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
axs[1,0].plot(P2_B_4['u2'][-1] + P2_B_4['v2'][-1], P2_B_4['H']/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
axs[1,0].set_xlabel(r"$\mathrm{\overline{u'u'} + \overline{v'v'}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
axs[1,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[1,0].set_xscale('log')
axs[1,0].set_xlim(0.0001,10.0)
axs[1,0].set_ylim(0.0,1.0)
axs[1,0].set_xticks(np.geomspace(0.0001,10,6))
axs[1,0].set_yticks(np.linspace(0,1.0,6))
axs[1,0].tick_params(axis='both', which='major', labelsize=24)
axs[1,0].grid()
axs[1,0].text(0.05, 0.9, 'c', color='k', fontsize=32, weight='bold', transform=axs[1,0].transAxes)

### subplot3
axs[1,1].plot(Jiang['B']['w2'][0]  , Jiang['B']['w2H'][0], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='k')
axs[1,1].plot(Jiang['B']['w2'][1]  , Jiang['B']['w2H'][1], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='r')
axs[1,1].plot(Jiang['B']['w2'][2]  , Jiang['B']['w2H'][2], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='b')
axs[1,1].plot(Jiang['B']['w2'][3]  , Jiang['B']['w2H'][3], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='g')
axs[1,1].plot(Jiang['B']['w2'][4]  , Jiang['B']['w2H'][4], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='m')
axs[1,1].plot(P2_B_0['w2'][-1], P2_B_0['H']/zi, label='P2_B_0', linewidth=2.0, marker='', linestyle='-', color='k')
axs[1,1].plot(P2_B_1['w2'][-1], P2_B_1['H']/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
axs[1,1].plot(P2_B_2['w2'][-1], P2_B_2['H']/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
axs[1,1].plot(P2_B_3['w2'][-1], P2_B_3['H']/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
axs[1,1].plot(P2_B_4['w2'][-1], P2_B_4['H']/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
axs[1,1].set_xlabel(r"$\mathrm{\overline{w'w'}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
axs[1,1].set_xscale('log')
axs[1,1].set_xlim(0.0001,10.0)
axs[1,1].set_xticks(np.geomspace(0.0001,10,6))
axs[1,1].tick_params(axis='both', which='major', labelsize=24)
axs[1,1].grid()
axs[1,1].text(0.05, 0.9, 'd', color='k', fontsize=32, weight='bold', transform=axs[1,1].transAxes)


### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GB0'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GB1'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GB2'),
           Line2D([0], [0], color='g', linestyle='-', lw=2, label='GB3'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GB4')]
first_legend = axs[1,1].legend(handles=legends, loc="upper right", fontsize=24)

fig.tight_layout() # adjust the layout
saveName = 'grpb_wmpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()
