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
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/Refdata/Jiang2016_ttx_pr_grpA.csv'
data_org = pd.read_csv(file, header=None)
data = data_org.to_numpy(dtype=float)
Jiang['A']['ttx']  = data[:,0].reshape(5,12)
Jiang['A']['ttxH'] = data[:,1].reshape(5,12)


""" -------------------------------------------------------------- plot ------------------------------------------------------------- """
Ug = 3.0
zi = 300

tInd = -1

fig, (ax0, ax1, ax2) = plt.subplots(1, 3) # sharey=True
fig.set_size_inches(15, 7)
fig.suptitle('')

### subplot0
ax0.plot(P2_A_1['wusw'][tInd], P2_A_1['H']/zi, label='P2_A_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax0.plot(P2_A_2['wusw'][tInd], P2_A_2['H']/zi, label='P2_A_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax0.plot(P2_A_3['wusw'][tInd], P2_A_3['H']/zi, label='P2_A_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax0.plot(P2_A_4['wusw'][tInd], P2_A_4['H']/zi, label='P2_A_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax0.set_xlabel(r"$\mathrm{\overline{\tilde w \tilde u}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
ax0.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax0.set_xlim(-0.02,0.06)
ax0.set_ylim(0.0,0.2)
ax0.set_xticks(np.linspace(-0.02,0.06,5))
ax0.set_yticks(np.linspace(0,0.2,6))
ax0.set_yticklabels(np.round(np.linspace(0.0,0.2,6),2), rotation=0)
ax0.tick_params(axis='both', which='major', labelsize=22)
ax0.grid()
ax0.text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=ax0.transAxes)

### subplot1
ax1.plot(Jiang['A']['ttx'][0]  , Jiang['A']['ttxH'][0], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='k')
ax1.plot(Jiang['A']['ttx'][1]  , Jiang['A']['ttxH'][1], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='r')
ax1.plot(Jiang['A']['ttx'][2]  , Jiang['A']['ttxH'][2], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='b')
ax1.plot(Jiang['A']['ttx'][3]  , Jiang['A']['ttxH'][3], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='g')
ax1.plot(Jiang['A']['ttx'][4]  , Jiang['A']['ttxH'][4], label='Jiang 2016'   , linewidth=2.0, markersize=12, marker='x', linestyle='', color='m')
ax1.plot(P2_A_0['wursv'][tInd]+P2_A_0['wusgs'][tInd], P2_A_0['H']/zi, label='P2_A_0', linewidth=2.0, marker='', linestyle='-', color='k')
ax1.plot(P2_A_1['wursv'][tInd]+P2_A_1['wusgs'][tInd], P2_A_1['H']/zi, label='P2_A_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax1.plot(P2_A_2['wursv'][tInd]+P2_A_2['wusgs'][tInd], P2_A_2['H']/zi, label='P2_A_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax1.plot(P2_A_3['wursv'][tInd]+P2_A_3['wusgs'][tInd], P2_A_3['H']/zi, label='P2_A_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax1.plot(P2_A_4['wursv'][tInd]+P2_A_4['wusgs'][tInd], P2_A_4['H']/zi, label='P2_A_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax1.set_xlabel(r"$\mathrm{\overline{w'u'}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
# ax1.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax1.set_xlim(-0.02,0.02)
ax1.set_ylim(0.0,1.0)
ax1.set_xticks(np.linspace(-0.02,0.02,5))
ax1.set_yticks(np.linspace(0,1.0,6))
ax1.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax1.tick_params(axis='both', which='major', labelsize=22)
ax1.grid()
ax1.text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)

### subplot2
# # Tw is calculated with wrong kd in PALM, so fix it here
# P2_A_1['wusw'][tInd] = calc_tw(P2_A_1['H'], P2_A_1['wusw'][tInd,0], 0.1963*1.10)
# P2_A_2['wusw'][tInd] = calc_tw(P2_A_2['H'], P2_A_2['wusw'][tInd,0], 0.0982*1.28)
# P2_A_3['wusw'][tInd] = calc_tw(P2_A_3['H'], P2_A_3['wusw'][tInd,0], 0.0491*1.05)
# P2_A_4['wusw'][tInd] = calc_tw(P2_A_4['H'], P2_A_4['wusw'][tInd,0], 0.0245*1.04)
ax2.plot(P2_A_0['wursv'][tInd]+P2_A_0['wusgs'][tInd], P2_A_0['H']/zi, label='P2_A_0', linewidth=1.0, marker='', linestyle='-', color='k')
ax2.plot(P2_A_1['wursv'][tInd]+P2_A_1['wusgs'][tInd]+P2_A_1['wusw'][tInd], P2_A_1['H']/zi, label='P2_A_1', linewidth=2.0, marker='', linestyle='-', color='r')
ax2.plot(P2_A_2['wursv'][tInd]+P2_A_2['wusgs'][tInd]+P2_A_2['wusw'][tInd], P2_A_2['H']/zi, label='P2_A_2', linewidth=2.0, marker='', linestyle='-', color='b')
ax2.plot(P2_A_3['wursv'][tInd]+P2_A_3['wusgs'][tInd]+P2_A_3['wusw'][tInd], P2_A_3['H']/zi, label='P2_A_3', linewidth=2.0, marker='', linestyle='-', color='g')
ax2.plot(P2_A_4['wursv'][tInd]+P2_A_4['wusgs'][tInd]+P2_A_4['wusw'][tInd], P2_A_4['H']/zi, label='P2_A_4', linewidth=2.0, marker='', linestyle='-', color='m')
ax2.set_xlabel(r"$\mathrm{\overline{w'u'}+\overline{\tilde w \tilde u}}$ ($\mathrm{m^2 / s^2}$)", fontsize=24)
ax2.set_xlim(-0.02,0.04)
ax2.set_ylim(0.0,1.0)
ax2.set_xticks(np.linspace(-0.02,0.04,4))
# ax2.set_yticks(np.linspace(0,1.0,6))
ax2.tick_params(axis='both', which='major', labelsize=22)
ax2.grid()
ax2.text(0.05, 0.9, 'c', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)


### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GA0'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GA1'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GA2'),
           Line2D([0], [0], color='g', linestyle='-', lw=2, label='GA3'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GA4')]
first_legend = ax2.legend(handles=legends, loc="upper right", fontsize=24)

ax2.set_title('')
fig.tight_layout() # adjust the layout
saveName = 'grpa_mflpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()