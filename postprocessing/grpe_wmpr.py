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



""" ----------------------------------------------------------- grp plotting ---------------------------------------------------------- """
Ug = 5.0
zi = 400.0

""" wind speed profile """
fig = plt.figure(layout="constrained")
fig.set_size_inches(15, 6)
gs  = GridSpec(1, 7, figure=fig)

### subplot0
tInd = -1
ax1 = fig.add_subplot(gs[0:2])
ax1.plot(np.mean(ww1['u'][tInd-12:tInd,:],axis=0)/Ug, ww1['z']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax1.plot(np.mean(ww2['u'][tInd-12:tInd,:],axis=0)/Ug, ww2['z']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax1.plot(np.mean(ww3['u'][tInd-12:tInd,:],axis=0)/Ug, ww3['z']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax1.plot(np.mean(ww4['u'][tInd-12:tInd,:],axis=0)/Ug, ww4['z']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax1.plot(np.mean(ww5['u'][tInd-12:tInd,:],axis=0)/Ug, ww5['z']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax1.plot(np.mean(ww6['u'][tInd-12:tInd,:],axis=0)/Ug, ww6['z']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax1.set_xlabel(r"$\mathrm{\overline{u}/U_g}$", fontsize=24)
ax1.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax1.set_xlim(0.4,1.2)
ax1.set_ylim(0.0,1.0)
ax1.set_xticks(np.linspace(0.4,1.2,5))
ax1.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
# ax1.set_yticks(np.linspace(0,1.0,6))
# ax1.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax1.tick_params(axis='both', which='major', labelsize=24)
ax1.grid()
ax1.text(0.05, 0.90, 'a', color='k', fontsize=32, weight='bold', transform=ax1.transAxes)

### subplot1
tInd = -1
ax2 = fig.add_subplot(gs[2:4])
ax2.plot(np.mean(ww1['v'][tInd-12:tInd,:],axis=0)/Ug, ww1['z']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax2.plot(np.mean(ww2['v'][tInd-12:tInd,:],axis=0)/Ug, ww2['z']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax2.plot(np.mean(ww3['v'][tInd-12:tInd,:],axis=0)/Ug, ww3['z']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax2.plot(np.mean(ww4['v'][tInd-12:tInd,:],axis=0)/Ug, ww4['z']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax2.plot(np.mean(ww5['v'][tInd-12:tInd,:],axis=0)/Ug, ww5['z']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax2.plot(np.mean(ww6['v'][tInd-12:tInd,:],axis=0)/Ug, ww6['z']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax2.set_xlabel(r"$\mathrm{\overline{v}/U_g}$", fontsize=24)
# ax2.set_ylabel(r'$\mathrm{z}$ (m)', fontsize=24)
ax2.set_xlim(-0.1,0.3)
ax2.set_ylim( 0.0,1.0)
ax2.set_xticks(np.linspace(-0.1,0.3,5))
# ax2.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax2.set_yticks(np.linspace(0,1.0,6))
ax2.set_yticklabels([], rotation=0)
ax2.tick_params(axis='both', which='major', labelsize=24)
ax2.grid()
ax2.text(0.05, 0.90, 'b', color='k', fontsize=32, weight='bold', transform=ax2.transAxes)

### subplot2
tInd = -1
ax3 = fig.add_subplot(gs[4:])
pInd = 5
x  = np.mean(ww1['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww1['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax3.plot(np.mean(ww1['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww1['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
         label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
pInd = 5
x  = np.mean(ww2['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww2['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax3.plot(np.mean(ww2['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww2['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
          label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
pInd = 5
x  = np.mean(ww3['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww3['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')    
ax3.plot(np.mean(ww3['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww3['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
          label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
pInd = 5
x  = np.mean(ww4['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww4['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax3.plot(np.mean(ww4['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww4['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
          label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
pInd = 5
x  = np.mean(ww5['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww5['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax3.plot(np.mean(ww5['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww5['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
          label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
pInd = 5
x  = np.mean(ww6['u'][tInd-12:tInd,:pInd],axis=0)/Ug
y  = np.mean(ww6['v'][tInd-12:tInd,:pInd],axis=0)/Ug
f  = interp1d(x, y, kind='cubic')
x_ = np.linspace(x[0], x[pInd-1], num=11, endpoint=True)
y_ = f(x_)
ax3.plot(x_, y_, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax3.plot(np.mean(ww6['u'][tInd-12:tInd,pInd-1:],axis=0)/Ug, np.mean(ww6['v'][tInd-12:tInd,pInd-1:],axis=0)/Ug, \
          label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax3.set_xlabel(r"$\mathrm{\overline{u}/U_g}$", fontsize=24)
ax3.set_ylabel(r"$\mathrm{\overline{v}/U_g}$", fontsize=24)
ax3.set_xlim(-0.2,1.2)
ax3.set_ylim(-0.1,0.3)
ax3.set_xticks(np.linspace(-0.0,1.2,4))
ax3.set_xticklabels(np.round(np.linspace(-0.0,1.2,4),2), rotation=0)
ax3.set_yticks(np.linspace(-0.1,0.3,5))
ax3.set_yticklabels(np.round(np.linspace(-0.1,0.3,5),2), rotation=0)
ax3.tick_params(axis='both', which='major', labelsize=24)
ax3.grid()
ax3.text(0.05, 0.90, 'c', color='k', fontsize=32, weight='bold', transform=ax3.transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GE0'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GE1'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GE2'),
           Line2D([0], [0], color='g', linestyle='-', lw=2, label='GE3'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GE4'),
           Line2D([0], [0], color='y', linestyle='-', lw=2, label='GE5')]
first_legend = ax1.legend(handles=legends, loc="center left", fontsize=22)

# fig.tight_layout() # adjust the layout
saveName = 'grpe_wmpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()
