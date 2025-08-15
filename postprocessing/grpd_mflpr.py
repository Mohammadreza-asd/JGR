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
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from matplotlib.lines import Line2D


""" --------------------------------------------------------- functions -------------------------------------------------------- """
def read_data(jobName, outputDir, clist, wave=True):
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

""" --------------------------------------------------------- read data -------------------------------------------------------- """
""" OBS data """
loadDir  = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/obs'
loadName = 'g1data'
f = open(loadDir + '/' + loadName, 'rb')
g1 = pickle.load(f)
f.close()

loadDir  = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/obs'
loadName = 'g2data'
f = open(loadDir + '/' + loadName, 'rb')
g2 = pickle.load(f)
f.close()


""" PALM data """
jobName = 'P2_obsB1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsB1/OUTPUT'
fn = 2
clist = [f".{i:03d}" for i in range(fn)]
b1 = read_data(jobName, outputDir, clist)

jobName = 'P2_obsC1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsC1/OUTPUT'
fn = 2
clist = [f".{i:03d}" for i in range(fn)]
c1 = read_data(jobName, outputDir, clist)

jobName = 'P2_obsD1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsD1/OUTPUT'
fn = 2
clist = [f".{i:03d}" for i in range(fn)]
d1 = read_data(jobName, outputDir, clist)

jobName = 'P2_obsF2'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsF2/OUTPUT'
fn = 4
clist = [f".{i:03d}" for i in range(fn)]
f2 = read_data(jobName, outputDir, clist)

jobName = 'P2_obsC2'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsC2/OUTPUT'
fn = 5
clist = [f".{i:03d}" for i in range(fn)]
c2 = read_data(jobName, outputDir, clist)

jobName = 'P2_obsC3'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_obsC3/OUTPUT'
fn = 4
clist = [f".{i:03d}" for i in range(fn)]
c3 = read_data(jobName, outputDir, clist)

jobName = 'P2_refB1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refB1/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
rb = read_data(jobName, outputDir, clist, False)

jobName = 'P2_refC1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refC1/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
rc = read_data(jobName, outputDir, clist, False)

jobName = 'P2_refD1'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refD1/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
rd = read_data(jobName, outputDir, clist, False)

jobName = 'P2_refF2'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refF2/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
rf = read_data(jobName, outputDir, clist, False)

jobName = 'P2_refC2'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refC2/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
r2 = read_data(jobName, outputDir, clist, False)

jobName = 'P2_refC3'
outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_refC3/OUTPUT'
fn = 1
clist = [f".{i:03d}" for i in range(fn)]
r3 = read_data(jobName, outputDir, clist, False)

# jobName = 'P2_algC2'
# outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_algC2/OUTPUT'
# fn = 3
# clist = [f".{i:03d}" for i in range(fn)]
# a2 = read_data(jobName, outputDir, clist, False)

# jobName = 'P2_algC3'
# outputDir = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/groupD/P2_algC3/OUTPUT'
# fn = 2
# clist = [f".{i:03d}" for i in range(fn)]
# a3 = read_data(jobName, outputDir, clist, False)




""" ----------------------------------------------------------- group plotting ---------------------------------------------------------- """
fig, axs = plt.subplots(2, 3, layout="constrained")
fig.set_size_inches(16, 12)

zi = 400.0
tInd = -1

def expfit(z, k):
    return np.exp(-2.0 * k * z)

### subplot00
tsw0 = b1['tswx'][tInd,0]
z = b1['zw']
v = b1['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[0,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='k')

tsw0 = c1['tswx'][tInd,0]
z = c1['zw']
v = c1['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[0,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='r')

tsw0 = d1['tswx'][tInd,0]
z = d1['zw']
v = d1['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[0,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='b')

# axs[0,0].set_xlabel(r"turbulent momentum flux ($\mathrm{m^2/s^2}$)", fontsize=24)
axs[0,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[0,0].set_xlim(-0.002, 0.01)
axs[0,0].set_ylim(0.0, 0.02)
axs[0,0].set_xticks(np.linspace(0.0,0.01,3))
# axs[0,0].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
axs[0,0].set_yticks(np.linspace(0,0.02,6))
# axs[0,0].set_yticklabels([])
axs[0,0].tick_params(axis='both', which='major', labelsize=22)
axs[0,0].grid()
axs[0,0].text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=axs[0,0].transAxes)

### subplot01
axs[0,1].plot(b1['ttbx'][tInd,:], b1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='k')
axs[0,1].plot(c1['ttbx'][tInd,:], c1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='r')
axs[0,1].plot(d1['ttbx'][tInd,:], d1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='b')
# axs[0,1].set_xlabel(r"turbulent momentum flux ($\mathrm{m^2/s^2}$)", fontsize=24)
# axs[0,1].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[0,1].set_xlim(-0.008, 0.004)
axs[0,1].set_ylim(0.0, 0.1)
axs[0,1].set_xticks(np.linspace(-0.008,0.004,4))
# axs[0,1].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
axs[0,1].set_yticks(np.linspace(0,0.1,6))
axs[0,1].set_yticklabels(np.linspace(0,0.1,6))
axs[0,1].tick_params(axis='both', which='major', labelsize=22)
axs[0,1].grid()
axs[0,1].text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=axs[0,1].transAxes)

### subplot02
axs[0,2].plot(b1['tttx'][tInd,:], b1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='k')
axs[0,2].plot(c1['tttx'][tInd,:], c1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='r')
axs[0,2].plot(d1['tttx'][tInd,:], d1['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='b')
# axs[0,2].set_xlabel(r"turbulent momentum flux ($\mathrm{m^2/s^2}$)", fontsize=24)
# axs[0,2].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[0,2].set_xlim(-0.0002, 0.001)
axs[0,2].set_ylim(0.0, 0.1)
axs[0,2].set_xticks(np.linspace(0.0,0.001,3))
# axs[0,2].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# axs[0,2].set_yticks(np.linspace(0,1.0,6))
axs[0,2].set_yticklabels([])
axs[0,2].tick_params(axis='both', which='major', labelsize=22)
axs[0,2].grid()
axs[0,2].text(0.05, 0.9, 'c', color='k', fontsize=32, weight='bold', transform=axs[0,2].transAxes)

### subplot10
tsw0 = f2['tswx'][tInd,0]
z = f2['zw']
v = f2['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[1,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='g')

tsw0 = c2['tswx'][tInd,0]
z = c2['zw']
v = c2['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[1,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='m')

tsw0 = c3['tswx'][tInd,0]
z = c3['zw']
v = c3['tswx'][tInd,:]/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
axs[1,0].plot(tsw0*np.exp(-2.0*k*zitp), zitp/zi, linewidth=2.0, marker='', linestyle='-', color='y')

axs[1,0].set_xlabel(r"$\mathrm{\overline{\tilde w \tilde u}}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
axs[1,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[1,0].set_xlim(-0.02, 0.01)
axs[1,0].set_ylim(0.0, 0.02)
# axs[1,0].set_xticks(np.linspace(0.0,0.01,3))
# axs[1,0].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
axs[1,0].set_yticks(np.linspace(0,0.02,6))
# axs[1,0].set_yticklabels([])
axs[1,0].tick_params(axis='both', which='major', labelsize=22)
axs[1,0].grid()
axs[1,0].text(0.05, 0.9, 'd', color='k', fontsize=32, weight='bold', transform=axs[1,0].transAxes)

### subplot11
axs[1,1].plot(g2['F2']['mf'][:,0], g2['F2']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='g')
axs[1,1].plot(f2['ttbx'][tInd,:], f2['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='g')
axs[1,1].plot(g2['C2']['mf'][:,0], g2['C2']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='m')
axs[1,1].plot(c2['ttbx'][tInd,:], c2['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='m')
axs[1,1].plot(g2['C3']['mf'][:,0], g2['C3']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='y')
axs[1,1].plot(c3['ttbx'][tInd,:], c3['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='y')
axs[1,1].set_xlabel(r"$\mathrm{\overline{w'u'}}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# axs[1,1].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[1,1].set_xlim(-0.06, 0.02)
axs[1,1].set_ylim(0.0, 0.1)
axs[1,1].set_xticks(np.linspace(-0.06,0.02,5))
# axs[1,1].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
axs[1,1].set_yticks(np.linspace(0,0.1,6))
axs[1,1].set_yticklabels(np.linspace(0,0.1,6))
axs[1,1].tick_params(axis='both', which='major', labelsize=22)
axs[1,1].grid()
axs[1,1].text(0.05, 0.9, 'e', color='k', fontsize=32, weight='bold', transform=axs[1,1].transAxes)

### subplot12
# axs[1,2].plot(g2['F2']['mf'][:,0], g2['F2']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='g')
axs[1,2].plot(f2['tttx'][tInd,:], f2['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='g')
# axs[1,2].plot(rf['tttx'][tInd,:], rf['zw'][:]/zi, linewidth=2.0, marker='', linestyle=':', color='g')
# axs[1,2].plot(g2['C2']['mf'][:,0], g2['C2']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='m')
axs[1,2].plot(c2['tttx'][tInd,:], c2['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='m')
# axs[1,2].plot(r2['tttx'][tInd,:], r2['zw'][:]/zi, linewidth=2.0, marker='', linestyle=':', color='m')
# axs[1,2].plot(a2['tttx'][tInd,:], a2['zw'][:], label='', linewidth=2.0, marker='', linestyle='--', color='m')
# axs[1,2].plot(g2['C3']['mf'][:,0], g2['C3']['mf'][:,1]/zi, linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='y')
axs[1,2].plot(c3['tttx'][tInd,:], c3['zw'][:]/zi, linewidth=2.0, marker='', linestyle='-', color='y')
# axs[1,2].plot(r3['tttx'][tInd,:], r3['zw'][:]/zi, linewidth=2.0, marker='', linestyle=':', color='y')
# axs[1,2].plot(a3['tttx'][tInd,:], a3['zw'][:], label='', linewidth=2.0, marker='', linestyle='--', color='y')
axs[1,2].set_xlabel(r"$\mathrm{(\overline{\tilde w \tilde u} + \overline{w'u'})}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# axs[1,2].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[1,2].set_xlim(-0.06, 0.00)
axs[1,2].set_ylim(0.0, 0.1)
axs[1,2].set_xticks(np.linspace(-0.06,0.0,4))
axs[1,2].set_xticklabels(np.round(np.linspace(-0.06,0.0,4),2), rotation=0)
# axs[1,2].set_yticks(np.linspace(0,1.0,6))
axs[1,2].set_yticklabels([])
axs[1,2].tick_params(axis='both', which='major', labelsize=22)
axs[1,2].grid()
axs[1,2].text(0.05, 0.9, 'f', color='k', fontsize=32, weight='bold', transform=axs[1,2].transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GD1'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GD2'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GD3')]
first_legend  = axs[0,0].legend(handles=legends, loc="upper right", fontsize=24)
legends = [Line2D([0], [0], color='g', linestyle='-', lw=2, label='GD4'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GD5'),
           Line2D([0], [0], color='y', linestyle='-', lw=2, label='GD6')]
second_legend = axs[1,0].legend(handles=legends, loc="center left", fontsize=24)
# fig.tight_layout() # adjust the layout
saveName = 'grpd_mflpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()