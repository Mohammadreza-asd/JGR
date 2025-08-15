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

def wspc_dns(omg, U10=3.0, cp=3.6):
    g = 9.81
    alpha = 0.006*(U10/cp)**0.55
    gamma = 1.7 + 6.0*np.log(U10/cp)
    sigma = 0.08*(1.0 + 4.0*(cp/U10)**3.0)
    omg_p = g/cp
    
    r = np.exp(-(1.5 * omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns_fmax = alpha * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * np.exp(-0.4**4.0) * gamma**r * np.exp(-0.01*(2.5*omg_p)**3.0)
    
    r = np.exp(-(omg - omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns1 = alpha * (g**2.0) / omg**4.0 / omg_p * np.exp(-(omg_p/omg)**4.0) * gamma**r * np.exp(-0.01*omg**3.0)

    dns2 = dns_fmax * (omg / 2.5 / omg_p)**(-5.0)
    return np.where(omg<=2.5*omg_p, dns1, dns2)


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


""" wave spectrum """
### B
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/obs/Bwv.csv'
data_org = pd.read_csv(file, header=None, skiprows=2)
Bspc = data_org.to_numpy(dtype=float)

### C
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/obs/Cwv.csv'
data_org = pd.read_csv(file, header=None, skiprows=2)
Cspc = data_org.to_numpy(dtype=float)

### D
file = '/scratch/projects/paper2/data/JGR-Ocean-2023JC020722/obs/Dwv.csv'
data_org = pd.read_csv(file, header=None, skiprows=2)
Dspc = data_org.to_numpy(dtype=float)

omgn  = 101
omg_st, omg_en = (1.0e-2, 10.0*np.e**0.0)
omg   = np.geomspace(omg_st, omg_en, omgn)
### F2
F2spc  = wspc_dns(omg, U10=7.0, cp=6.6)
### C2
C2spc  = wspc_dns(omg, U10=5.5, cp=6.6)
### C3
C3spc  = wspc_dns(omg, U10=6.8, cp=8.2)


""" ----------------------------------------------------------- group plotting ---------------------------------------------------------- """
fig, axs = plt.subplots(2, 3, layout="constrained")
fig.set_size_inches(16, 12)

zi = 400.0
tInd = -1

### subplot00
axs[0,0].plot(g1['B']['wm'][:,0], g1['B']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='k')
axs[0,0].plot(b1['wm'][tInd], b1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='k')
# axs[0,0].plot(rb['wm'][tInd], rb['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='k')
axs[0,0].plot(g1['C']['wm'][:,0], g1['C']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='r')
axs[0,0].plot(c1['wm'][tInd], c1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='r')
# axs[0,0].plot(rc['wm'][tInd], rc['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='r')
axs[0,0].plot(g1['D']['wm'][:,0], g1['D']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='b')
axs[0,0].plot(d1['wm'][tInd], d1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='b')
# axs[0,0].plot(rd['wm'][tInd], rd['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='b')
# axs[0,0].set_xlabel(r"$\mathrm{\overline{U}}$ (m/s)", fontsize=24)
axs[0,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[0,0].set_xlim(2.0, 5.0)
axs[0,0].set_ylim(0.0, 0.1)
axs[0,0].set_xticks(np.linspace(2.0,5.0,4))
# axs[0,0].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# axs[0,0].set_yticks(np.linspace(0,1.0,6))
# axs[0,0].set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
axs[0,0].tick_params(axis='both', which='major', labelsize=24)
axs[0,0].grid()
axs[0,0].text(0.05, 0.9, 'a', color='k', fontsize=32, weight='bold', transform=axs[0,0].transAxes)

### subplot01
axs[0,1].plot(b1['wd'][tInd], b1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='k')
# axs[0,1].plot(rb['wd'][tInd], rb['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='k')
axs[0,1].plot(c1['wd'][tInd], c1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='r')
# axs[0,1].plot(rc['wd'][tInd], rc['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='r')
axs[0,1].plot(d1['wd'][tInd], d1['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='b')
# axs[0,1].plot(rd['wd'][tInd], rd['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='b')
# axs[0,1].set_xlabel(r"$\mathrm{\overline{\Theta}}$ ($\degree$)", fontsize=24)
# axs[0,1].set_ylabel(r'$\mathrm{z}$ (m)', fontsize=24)
axs[0,1].set_xlim(260.0, 280.0)
axs[0,1].set_ylim(0.0, 0.1)
axs[0,1].set_xticks(np.linspace(260,280,5))
axs[0,1].set_yticklabels([])
axs[0,1].tick_params(axis='both', which='major', labelsize=24)
axs[0,1].grid()
axs[0,1].text(0.05, 0.9, 'b', color='k', fontsize=32, weight='bold', transform=axs[0,1].transAxes)
### subplot02
axs[0,2].plot(Bspc[:,0]*2.0*np.pi, Bspc[:,1]/2.0/np.pi, label='', linewidth=2.0, marker='', linestyle='-', color='k')
axs[0,2].plot(Cspc[:,0]*2.0*np.pi, Cspc[:,1]/2.0/np.pi, label='', linewidth=2.0, marker='', linestyle='-', color='r')
axs[0,2].plot(Dspc[:,0]*2.0*np.pi, Dspc[:,1]/2.0/np.pi, label='', linewidth=2.0, marker='', linestyle='-', color='b')
# axs[0,2].set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=24)
axs[0,2].set_ylabel(r'$\mathrm{F}$ ($\mathrm{m^2 \cdot s}$)', fontsize=24)
axs[0,2].set_xlim(0.0, 4.0)
axs[0,2].set_ylim(0.0, 0.05)
axs[0,2].tick_params(axis='both', which='major', labelsize=24)
axs[0,2].grid()
axs[0,2].text(0.05, 0.9, 'c', color='k', fontsize=32, weight='bold', transform=axs[0,2].transAxes)

### subplot10
axs[1,0].plot(g2['F2']['wm'][:,0], g2['F2']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='g')
axs[1,0].plot(f2['wm'][tInd], f2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='g')
# axs[1,0].plot(rf['wm'][tInd], rf['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='g')
axs[1,0].plot(g2['C2']['wm'][:,0], g2['C2']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='m')
axs[1,0].plot(c2['wm'][tInd], c2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='m')
# axs[1,0].plot(a2['wm'][tInd], a2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='--', color='m')
# axs[1,0].plot(r2['wm'][tInd], r2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='m')
axs[1,0].plot(g2['C3']['wm'][:,0], g2['C3']['wm'][:,1]/zi, label='', linewidth=2.0, marker='x', markersize=15, markeredgewidth=2.4, linestyle='', color='y')
axs[1,0].plot(c3['wm'][tInd], c3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='y')
# axs[1,0].plot(a3['wm'][tInd], a3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='--', color='y')
# axs[1,0].plot(r3['wm'][tInd], r3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='y')
axs[1,0].set_xlabel(r"$\mathrm{\overline{U}}$ (m/s)", fontsize=24)
axs[1,0].set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
axs[1,0].set_xlim(2.0, 6.0)
axs[1,0].set_ylim(0.0, 0.1)
# axs[1,0].set_xticks(np.linspace(0.4,1.6,7))
# axs[1,0].set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# axs[1,0].set_yticks(np.linspace(0,1.0,6))
# axs[1,0].set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
axs[1,0].tick_params(axis='both', which='major', labelsize=24)
axs[1,0].grid()
axs[1,0].text(0.05, 0.9, 'd', color='k', fontsize=32, weight='bold', transform=axs[1,0].transAxes)

### subplot11
axs[1,1].plot(f2['wd'][tInd], f2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='g')
# axs[1,1].plot(rf['wd'][tInd], rf['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='g')
axs[1,1].plot(c2['wd'][tInd], c2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='m')
# axs[1,1].plot(a2['wd'][tInd], a2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='--', color='m')
# axs[1,1].plot(r2['wd'][tInd], r2['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='m')
axs[1,1].plot(c3['wd'][tInd], c3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='-', color='y')
# axs[1,1].plot(a3['wd'][tInd], a3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle='--', color='y')
# axs[1,1].plot(r3['wd'][tInd], r3['z']/zi, label='', linewidth=2.0, markersize=15, marker='', linestyle=':', color='y')
axs[1,1].set_xlabel(r"$\mathrm{\overline{\Theta}}$ ($\degree$)", fontsize=24)
# axs[1,1].set_ylabel(r'$\mathrm{z}$ (m)', fontsize=24)
axs[1,1].set_xlim(240.0, 280.0)
axs[1,1].set_ylim(0.0, 0.1)
axs[1,1].set_xticks(np.linspace(240,280,5))
axs[1,1].set_yticklabels([])
axs[1,1].tick_params(axis='both', which='major', labelsize=24)
axs[1,1].grid()
axs[1,1].text(0.05, 0.9, 'e', color='k', fontsize=32, weight='bold', transform=axs[1,1].transAxes)

### subplot12
axs[1,2].plot(omg, C2spc, label='', linewidth=2.0, marker='', linestyle='-', color='g')
axs[1,2].plot(omg, C3spc, label='', linewidth=2.0, marker='', linestyle='-', color='m')
axs[1,2].plot(omg, F2spc, label='', linewidth=2.0, marker='', linestyle='-', color='y')
axs[1,2].set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{rad/s}$)", fontsize=24)
axs[1,2].set_ylabel(r'$\mathrm{F}$ ($\mathrm{m^2 \cdot s}$)', fontsize=24)
axs[1,2].set_xlim(0.0, 4.0)
axs[1,2].set_ylim(0.0, 0.08)
axs[1,2].set_yticks(np.linspace(0,0.08,5))
axs[1,2].tick_params(axis='both', which='major', labelsize=24)
axs[1,2].grid()
axs[1,2].text(0.05, 0.9, 'f', color='k', fontsize=32, weight='bold', transform=axs[1,2].transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GD1'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GD2'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GD3')]
first_legend  = axs[0,2].legend(handles=legends, loc="upper right", fontsize=24)
legends = [Line2D([0], [0], color='g', linestyle='-', lw=2, label='GD4'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GD5'),
           Line2D([0], [0], color='y', linestyle='-', lw=2, label='GD6')]
second_legend = axs[1,2].legend(handles=legends, loc="upper right", fontsize=24)
# fig.tight_layout() # adjust the layout
saveName = 'grpd_wmpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()



