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
tInd = -1
zi = 400.0

fig = plt.figure(layout="constrained")
fig.set_size_inches(16, 12)
gs  = GridSpec(2, 3, figure=fig)

def expfit(z, k):
    return np.exp(-2.0 * k * z)

### subplot00
ax00 = fig.add_subplot(gs[0,0])

tsw0 = np.mean(ww1['tswx'][tInd-12:tInd,0],axis=0)
z = ww1['zw']
v = np.mean(ww1['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww1', linewidth=2.0, marker='', linestyle='-', color='k')
# ax00.plot(np.mean(ww1['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')

tsw0 = np.mean(ww2['tswx'][tInd-12:tInd,0],axis=0)
z = ww2['zw']
v = np.mean(ww2['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww2', linewidth=2.0, marker='', linestyle='-', color='r')
# ax00.plot(np.mean(ww2['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')

tsw0 = np.mean(ww3['tswx'][tInd-12:tInd,0],axis=0)
z = ww3['zw']
v = np.mean(ww3['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww3', linewidth=2.0, marker='', linestyle='-', color='b')
# ax00.plot(np.mean(ww3['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')

tsw0 = np.mean(ww4['tswx'][tInd-12:tInd,0],axis=0)
z = ww4['zw']
v = np.mean(ww4['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww4', linewidth=2.0, marker='', linestyle='-', color='g')
# ax00.plot(np.mean(ww4['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')

tsw0 = np.mean(ww5['tswx'][tInd-12:tInd,0],axis=0)
z = ww5['zw']
v = np.mean(ww5['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww5', linewidth=2.0, marker='', linestyle='-', color='m')
# ax00.plot(np.mean(ww5['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')

tsw0 = np.mean(ww6['tswx'][tInd-12:tInd,0],axis=0)
z = ww6['zw']
v = np.mean(ww6['tswx'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax00.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww6', linewidth=2.0, marker='', linestyle='-', color='y')
# ax00.plot(np.mean(ww6['tswx'][tInd-12:tInd,:],axis=0)*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')

ax00.set_xlabel(r"$\mathrm{\overline{\tilde w \tilde u} \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
ax00.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax00.set_xlim(-3.0,1.0)
ax00.set_ylim(0.0,0.02)
# ax00.set_xticks(np.linspace(0.4,1.2,5))
# ax00.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
ax00.set_yticks(np.linspace(0.0,0.02,5))
ax00.set_yticklabels(np.round(np.linspace(0.0,0.02,5),3), rotation=0)
ax00.tick_params(axis='both', which='major', labelsize=24)
ax00.grid()
ax00.text(0.05, 0.90, 'a', color='k', fontsize=32, weight='bold', transform=ax00.transAxes)

### subplot01
ax01 = fig.add_subplot(gs[0,1])
ax01.plot(ww1['ttbx'][tInd,:]*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax01.plot(ww2['ttbx'][tInd,:]*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax01.plot(ww3['ttbx'][tInd,:]*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax01.plot(ww4['ttbx'][tInd,:]*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax01.plot(ww5['ttbx'][tInd,:]*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax01.plot(ww6['ttbx'][tInd,:]*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax01.set_xlabel(r"$\mathrm{\overline{w'u'} \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# ax01.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax01.set_xlim(-4.0,0.0)
ax01.set_ylim(0.0,1.0)
# ax01.set_xticks(np.linspace(0.4,1.2,5))
# ax01.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
# ax01.set_yticks(np.linspace(0,1.0,6))
# ax01.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax01.tick_params(axis='both', which='major', labelsize=24)
ax01.grid()
ax01.text(0.05, 0.90, 'b', color='k', fontsize=32, weight='bold', transform=ax01.transAxes)

### subplot02
ax02 = fig.add_subplot(gs[0,2])
ax02.plot(ww1['tttx'][tInd,:]*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax02.plot(ww2['tttx'][tInd,:]*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax02.plot(ww3['tttx'][tInd,:]*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax02.plot(ww4['tttx'][tInd,:]*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax02.plot(ww5['tttx'][tInd,:]*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax02.plot(ww6['tttx'][tInd,:]*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax02.set_xlabel(r"$\mathrm{(\overline{\tilde w \tilde u} + \overline{w'u'}) \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# ax02.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax02.set_xlim(-4.0,0.0)
ax02.set_ylim(0.0,1.0)
# ax02.set_xticks(np.linspace(0.4,1.2,5))
# ax02.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
# ax02.set_yticks(np.linspace(0,1.0,6))
# ax02.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax02.tick_params(axis='both', which='major', labelsize=24)
ax02.grid()
ax02.text(0.05, 0.90, 'c', color='k', fontsize=32, weight='bold', transform=ax02.transAxes)

### subplot10
ax10 = fig.add_subplot(gs[1,0])

tsw0 = np.mean(ww1['tswy'][tInd-12:tInd,0],axis=0)
z = ww1['zw']
v = np.mean(ww1['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww1', linewidth=2.0, marker='', linestyle='-', color='k')
# ax10.plot(np.mean(ww1['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')

tsw0 = np.mean(ww2['tswy'][tInd-12:tInd,0],axis=0)
z = ww2['zw']
v = np.mean(ww2['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww2', linewidth=2.0, marker='', linestyle='-', color='r')
# ax10.plot(np.mean(ww2['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')

tsw0 = np.mean(ww3['tswy'][tInd-12:tInd,0],axis=0)
z = ww3['zw']
v = np.mean(ww3['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww3', linewidth=2.0, marker='', linestyle='-', color='b')
# ax10.plot(np.mean(ww3['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')

tsw0 = np.mean(ww4['tswy'][tInd-12:tInd,0],axis=0)
z = ww4['zw']
v = np.mean(ww4['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww4', linewidth=2.0, marker='', linestyle='-', color='g')
# ax10.plot(np.mean(ww4['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')

tsw0 = np.mean(ww5['tswy'][tInd-12:tInd,0],axis=0)
z = ww5['zw']
v = np.mean(ww5['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww5', linewidth=2.0, marker='', linestyle='-', color='m')
# ax10.plot(np.mean(ww5['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')

tsw0 = np.mean(ww6['tswy'][tInd-12:tInd,0],axis=0)
z = ww6['zw']
v = np.mean(ww6['tswy'][tInd-12:tInd,:],axis=0)/tsw0
k, err = curve_fit(expfit, z, v)
zitp = np.linspace(0.0, 20.0, 201)
ax10.plot(tsw0*np.exp(-2.0*k*zitp)*1e2, zitp/zi, label='ww6', linewidth=2.0, marker='', linestyle='-', color='y')
# ax10.plot(np.mean(ww6['tswy'][tInd-12:tInd,:],axis=0)*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')

ax10.set_xlabel(r"$\mathrm{\overline{\tilde w \tilde v} \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
ax10.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax10.set_xlim(-2.0,2.0)
ax10.set_ylim(0.0,0.02)
# ax10.set_xticks(np.linspace(0.4,1.2,5))
# ax10.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
ax10.set_yticks(np.linspace(0.0,0.02,5))
ax10.set_yticklabels(np.round(np.linspace(0.0,0.02,5),3), rotation=0)
ax10.tick_params(axis='both', which='major', labelsize=24)
ax10.grid()
ax10.text(0.05, 0.90, 'd', color='k', fontsize=32, weight='bold', transform=ax10.transAxes)

### subplot11
ax11 = fig.add_subplot(gs[1,1])
ax11.plot(ww1['ttby'][tInd,:]*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax11.plot(ww2['ttby'][tInd,:]*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax11.plot(ww3['ttby'][tInd,:]*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax11.plot(ww4['ttby'][tInd,:]*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax11.plot(ww5['ttby'][tInd,:]*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax11.plot(ww6['ttby'][tInd,:]*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax11.set_xlabel(r"$\mathrm{\overline{w'v'} \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# ax11.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax11.set_xlim(-2.0,2.0)
ax11.set_ylim(0.0,1.0)
# ax11.set_xticks(np.linspace(0.4,1.2,5))
# ax11.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
# ax11.set_yticks(np.linspace(0,1.0,6))
# ax11.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax11.tick_params(axis='both', which='major', labelsize=24)
ax11.grid()
ax11.text(0.05, 0.90, 'e', color='k', fontsize=32, weight='bold', transform=ax11.transAxes)

### subplot12
ax12 = fig.add_subplot(gs[1,2])
ax12.plot(ww1['ttty'][tInd,:]*1e2, ww1['zw']/zi, label='ww1', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='k')
ax12.plot(ww2['ttty'][tInd,:]*1e2, ww2['zw']/zi, label='ww2', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='r')
ax12.plot(ww3['ttty'][tInd,:]*1e2, ww3['zw']/zi, label='ww3', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='b')
ax12.plot(ww4['ttty'][tInd,:]*1e2, ww4['zw']/zi, label='ww4', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='g')
ax12.plot(ww5['ttty'][tInd,:]*1e2, ww5['zw']/zi, label='ww5', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='m')
ax12.plot(ww6['ttty'][tInd,:]*1e2, ww6['zw']/zi, label='ww6', marker='', markersize=3.0, linestyle='-', linewidth=2.0, color='y')
ax12.set_xlabel(r"$\mathrm{(\overline{\tilde w \tilde v} + \overline{w'v'}) \times 10^2}$ ($\mathrm{m^2/s^2}$)", fontsize=24)
# ax12.set_ylabel(r'$\mathrm{z/z_i}$', fontsize=24)
ax12.set_xlim(-2.0,2.0)
ax12.set_ylim(0.0,1.0)
# ax12.set_xticks(np.linspace(0.4,1.2,5))
# ax12.set_xticklabels(np.round(np.linspace(0.4,1.2,5),2), rotation=0)
# ax12.set_yticks(np.linspace(0,1.0,6))
# ax12.set_yticklabels(np.round(np.linspace(0.0,1.0,6),2), rotation=0)
ax12.tick_params(axis='both', which='major', labelsize=24)
ax12.grid()
ax12.text(0.05, 0.90, 'f', color='k', fontsize=32, weight='bold', transform=ax12.transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='-', lw=2, label='GE0'),
           Line2D([0], [0], color='r', linestyle='-', lw=2, label='GE1'),
           Line2D([0], [0], color='b', linestyle='-', lw=2, label='GE2'),
           Line2D([0], [0], color='g', linestyle='-', lw=2, label='GE3'),
           Line2D([0], [0], color='m', linestyle='-', lw=2, label='GE4'),
           Line2D([0], [0], color='y', linestyle='-', lw=2, label='GE5')]
first_legend = ax00.legend(handles=legends, loc="center left", fontsize=24)

# fig.tight_layout() # adjust the layout
saveName = 'grpe_mflpr.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()
