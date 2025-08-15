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



""" --------------------------------------------------------- reference data -------------------------------------------------------- """
""" Jiang, 2016 """
Jiang = {}
### grp A
# create data set
Jiang['B'] = {}
# Read the .csv file
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_ttx_pr_grpB.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['B']['ttx']  = data[:,0].reshape(5,12)
Jiang['B']['ttxH'] = data[:,1].reshape(5,12)


""" ------------------------------------------------------------ plotting -------------------------------------------------------- """
Ug = 3.0
zi = 300.0

tInd = -1
fig, (ax0, ax1, ax2) = plt.subplots(1, 3) # sharey=True
fig.set_size_inches(15, 7)
fig.suptitle('')

### subplot0
ax0.plot(P2_B_1['wusw'][tInd], P2_B_1['H']/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax0.plot(P2_B_2['wusw'][tInd], P2_B_2['H']/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax0.plot(P2_B_3['wusw'][tInd], P2_B_3['H']/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax0.plot(P2_B_4['wusw'][tInd], P2_B_4['H']/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax0.set_xlabel(r"$\mathrm{\overline{\tilde w \tilde u}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
ax0.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax0.set_xlim(-0.04,0.12)
ax0.set_ylim(0.0,0.2)
ax0.set_xticks(np.linspace(-0.04,0.12,5))
ax0.set_yticks(np.linspace(0,0.2,6))
ax0.set_yticklabels(np.round(np.linspace(0.0,0.2,6),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=22)
ax0.grid()
ax0.text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)

### subplot1
ax1.plot(Jiang['B']['ttx'][0]  , Jiang['B']['ttxH'][0], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='k')
ax1.plot(Jiang['B']['ttx'][1]  , Jiang['B']['ttxH'][1], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='r')
ax1.plot(Jiang['B']['ttx'][2]  , Jiang['B']['ttxH'][2], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='b')
ax1.plot(Jiang['B']['ttx'][3]  , Jiang['B']['ttxH'][3], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='g')
ax1.plot(Jiang['B']['ttx'][4]  , Jiang['B']['ttxH'][4], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='m')
ax1.plot(P2_B_0['wursv'][tInd]+P2_B_0['wusgs'][tInd], P2_B_0['H']/zi, label='P2_B_0', linewidth=2.0, marker='', linestyle='-', color='k')
ax1.plot(P2_B_1['wursv'][tInd]+P2_B_1['wusgs'][tInd], P2_B_1['H']/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax1.plot(P2_B_2['wursv'][tInd]+P2_B_2['wusgs'][tInd], P2_B_2['H']/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax1.plot(P2_B_3['wursv'][tInd]+P2_B_3['wusgs'][tInd], P2_B_3['H']/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax1.plot(P2_B_4['wursv'][tInd]+P2_B_4['wusgs'][tInd], P2_B_4['H']/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax1.set_xlabel(r"$\mathrm{\overline{w'u'}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
ax1.set_xlim(-0.06,0.06)
ax1.set_ylim(0.0,1.0)
ax1.set_xticks(np.linspace(-0.06,0.06,5))
ax1.set_yticks(np.linspace(0,1.0,6))
ax1.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax1.tick_params(axis='both', which='major', labelsize=22)
ax1.grid()
ax1.text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)

### subplot2
ax2.plot(P2_B_0['wursv'][tInd]+P2_B_0['wusgs'][tInd], P2_B_0['H']/zi, label='P2_B_0', linewidth=1.0, marker='', linestyle='-', color='k')
ax2.plot(P2_B_1['wursv'][tInd]+P2_B_1['wusgs'][tInd]+P2_B_1['wusw'][tInd], P2_B_1['H']/zi, label='P2_B_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax2.plot(P2_B_2['wursv'][tInd]+P2_B_2['wusgs'][tInd]+P2_B_2['wusw'][tInd], P2_B_2['H']/zi, label='P2_B_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax2.plot(P2_B_3['wursv'][tInd]+P2_B_3['wusgs'][tInd]+P2_B_3['wusw'][tInd], P2_B_3['H']/zi, label='P2_B_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax2.plot(P2_B_4['wursv'][tInd]+P2_B_4['wusgs'][tInd]+P2_B_4['wusw'][tInd], P2_B_4['H']/zi, label='P2_B_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax2.set_xlabel(r"$\mathrm{\overline{w'u'}+\overline{\tilde w \tilde u}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
ax2.set_xlim(-0.03,0.09)
ax2.set_ylim(0.0,1.0)
ax2.set_xticks(np.linspace(-0.03,0.09,5))
ax2.tick_params(axis='both', which='major', labelsize=22)
ax2.grid()
ax2.text(0.05, 0.9, 'c', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GB0'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GB1'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GB2'),
           Line2D([0], [0], color='g', linestyle='-', lw=2, label='GB3'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GB4')]
first_legend = ax0.legend(handles=legends, loc="upper right", fontsize=24)

ax2.set_title('')
fig.tight_layout() # adjust the layout
saveName = 'grpb_mflpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()