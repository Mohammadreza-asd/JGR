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


""" --------------------------------------------------------- parameters -------------------------------------------------------- """
ug = 5.0
vg = 0.0
f  = 2.0*7.29e-05*np.sin(54.0/360.0*np.pi)

def dydx_1st(x, y):
    n = len(x)
    derivative = np.zeros_like(y)

    # Use one-sided finite difference for the first point
    derivative[0] = (y[1] - y[0]) / (x[1] - x[0])

    # Use central finite differences for the interior points
    derivative[1:n-1] = ((y[2:] - y[:-2]) / (x[2:] - x[:-2]))

    # Use one-sided finite difference for the last point
    derivative[-1] = (y[-1] - y[-2]) / (x[-1] - x[-2])

    return derivative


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
fig  = plt.figure()
fig.set_size_inches(16, 12)
gs   = GridSpec(2, 3, figure=fig)
tInd = -1
z    = 1.0
dist = 0.1

### subplot00
wvdr = 0.0*np.pi/180.0
ax00 = fig.add_subplot(gs[0,0])
ax00.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax00.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax00.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax00.text(pgxp+dist, pgyp+dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww1['z'], np.mean(ww1['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww1['z'], np.mean(ww1['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww1['zw'], dydx_1st(ww1['zw'], -np.mean(ww1['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww1['zw'], dydx_1st(ww1['zw'], -np.mean(ww1['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww1['zw'], dydx_1st(ww1['zw'], -np.mean(ww1['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww1['zw'], dydx_1st(ww1['zw'], -np.mean(ww1['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax00.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax00.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax00.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax00.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax00.text(fcxp-2*dist, fcyp-3*dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax00.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax00.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax00.text(Ttxp-2*dist, Ttyp+2*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax00.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax00.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax00.text(Twxp+dist, Twyp+dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax00.set_xlim(-1.6,1.6)
ax00.set_ylim(-1.6,1.6)
ax00.set_xticks(np.linspace(-1.6,1.6,17))
ax00.set_yticks(np.linspace(-1.6,1.6,17))
ax00.set_xticklabels([])
ax00.set_yticklabels([])
ax00.grid()
ax00.text(0.05, 0.92, 'a', color='k', fontsize=32, weight='bold', transform=ax00.transAxes)
ax00.text(0.05, 0.03, r'$\Delta \overline{\Theta} = 0.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax00.transAxes)

### subplot01
wvdr = 45.0*np.pi/180.0
ax01 = fig.add_subplot(gs[0,1])
ax01.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax01.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax01.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax01.text(pgxp-3*dist, pgyp+dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww2['z'], np.mean(ww2['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww2['z'], np.mean(ww2['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww2['zw'], dydx_1st(ww2['zw'], -np.mean(ww2['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww2['zw'], dydx_1st(ww2['zw'], -np.mean(ww2['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww2['zw'], dydx_1st(ww2['zw'], -np.mean(ww2['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww2['zw'], dydx_1st(ww2['zw'], -np.mean(ww2['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax01.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax01.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax01.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax01.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax01.text(fcxp+dist, fcyp-dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax01.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax01.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax01.text(Ttxp-2*dist, Ttyp-3*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax01.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax01.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax01.text(Twxp+dist, Twyp+2*dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax01.set_xlim(-1.6,1.6)
ax01.set_ylim(-1.6,1.6)
ax01.set_xticks(np.linspace(-1.6,1.6,17))
ax01.set_yticks(np.linspace(-1.6,1.6,17))
ax01.set_xticklabels([])
ax01.set_yticklabels([])
ax01.grid()
ax01.text(0.05, 0.92, 'b', color='k', fontsize=32, weight='bold', transform=ax01.transAxes)
ax01.text(0.05, 0.03, r'$\Delta \overline{\Theta} = 45.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax01.transAxes)

### subplot02
wvdr = 90.0*np.pi/180.0
ax02 = fig.add_subplot(gs[0,2])
ax02.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax02.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax02.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax02.text(pgxp+dist, pgyp+2*dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww3['z'], np.mean(ww3['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww3['z'], np.mean(ww3['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww3['zw'], dydx_1st(ww3['zw'], -np.mean(ww3['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww3['zw'], dydx_1st(ww3['zw'], -np.mean(ww3['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww3['zw'], dydx_1st(ww3['zw'], -np.mean(ww3['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww3['zw'], dydx_1st(ww3['zw'], -np.mean(ww3['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax02.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax02.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax02.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax02.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax02.text(fcxp-3*dist, fcyp-3*dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax02.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax02.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax02.text(Ttxp+2*dist, Ttyp-0*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax02.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax02.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax02.text(Twxp-3*dist, Twyp+2*dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax02.set_xlim(-1.6,1.6)
ax02.set_ylim(-1.6,1.6)
ax02.set_xticks(np.linspace(-1.6,1.6,17))
ax02.set_yticks(np.linspace(-1.6,1.6,17))
ax02.set_xticklabels([])
ax02.set_yticklabels([])
ax02.grid()
ax02.text(0.05, 0.92, 'c', color='k', fontsize=32, weight='bold', transform=ax02.transAxes)
ax02.text(0.05, 0.03, r'$\Delta \overline{\Theta} = 90.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax02.transAxes)

### subplot10
wvdr = 135.0*np.pi/180.0
ax10 = fig.add_subplot(gs[1,0])
ax10.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax10.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax10.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax10.text(pgxp+0*dist, pgyp+dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww4['z'], np.mean(ww4['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww4['z'], np.mean(ww4['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww4['zw'], dydx_1st(ww4['zw'], -np.mean(ww4['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww4['zw'], dydx_1st(ww4['zw'], -np.mean(ww4['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww4['zw'], dydx_1st(ww4['zw'], -np.mean(ww4['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww4['zw'], dydx_1st(ww4['zw'], -np.mean(ww4['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax10.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax10.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax10.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax10.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax10.text(fcxp-3*dist, fcyp-3*dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax10.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax10.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax10.text(Ttxp+2*dist, Ttyp-0*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax10.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax10.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax10.text(Twxp-4*dist, Twyp-3*dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax10.set_xlim(-1.6,1.6)
ax10.set_ylim(-1.6,1.6)
ax10.set_xticks(np.linspace(-1.6,1.6,17))
ax10.set_yticks(np.linspace(-1.6,1.6,17))
ax10.set_xticklabels([])
ax10.set_yticklabels([])
ax10.grid()
ax10.text(0.05, 0.92, 'd', color='k', fontsize=32, weight='bold', transform=ax10.transAxes)
ax10.text(0.05, 0.03, r'$\Delta \overline{\Theta} = 135.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax10.transAxes)

### subplot11
wvdr = 180.0*np.pi/180.0
ax11 = fig.add_subplot(gs[1,1])
ax11.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax11.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax11.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax11.text(pgxp+0*dist, pgyp+dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww5['z'], np.mean(ww5['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww5['z'], np.mean(ww5['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww5['zw'], dydx_1st(ww5['zw'], -np.mean(ww5['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww5['zw'], dydx_1st(ww5['zw'], -np.mean(ww5['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww5['zw'], dydx_1st(ww5['zw'], -np.mean(ww5['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww5['zw'], dydx_1st(ww5['zw'], -np.mean(ww5['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax11.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax11.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax11.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax11.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax11.text(fcxp-3*dist, fcyp-3*dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax11.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax11.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax11.text(Ttxp+0*dist, Ttyp-2*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax11.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax11.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax11.text(Twxp-4*dist, Twyp+2*dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax11.set_xlim(-1.6,1.6)
ax11.set_ylim(-1.6,1.6)
ax11.set_xticks(np.linspace(-1.6,1.6,17))
ax11.set_yticks(np.linspace(-1.6,1.6,17))
ax11.set_xticklabels([])
ax11.set_yticklabels([])
ax11.grid()
ax11.text(0.05, 0.92, 'e', color='k', fontsize=32, weight='bold', transform=ax11.transAxes)
ax11.text(0.05, 0.03, r'$\Delta \overline{\Theta} = 180.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax11.transAxes)

### subplot12
wvdr = -90.0*np.pi/180.0
ax12 = fig.add_subplot(gs[1,2])
ax12.plot([-np.cos(wvdr),np.cos(wvdr)], [-np.sin(wvdr),np.sin(wvdr)], linewidth=3.0, linestyle='--', color='k')
ax12.quiver(np.cos(wvdr), np.sin(wvdr), np.cos(wvdr), np.sin(wvdr), angles='xy', scale_units='xy', scale=10.0, color='k')
pgx, pgy = -f*vg, f*ug
pgmg, dr, drgeo = uv2mgdr(pgx, pgy)
pgxp, pgyp = np.cos(dr), np.sin(dr)
ax12.quiver(0.0, 0.0, pgxp, pgyp, angles='xy', scale_units='xy', scale=1.0, color='purple', label='Vector')
ax12.text(pgxp+0*dist, pgyp+dist, str(np.round(pgmg*1e4,2)), fontsize=24, color='k')
fx  =  interp1d(ww6['z'], np.mean(ww6['u'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww6['z'], np.mean(ww6['v'][tInd-12:tInd,:],axis=0), kind='linear', fill_value='extrapolate', axis=0)
u   =  fx(z)
v   =  fy(z)
mg, dr, drgeo = uv2mgdr(u, v)
up, vp = np.cos(dr), np.sin(dr)
fcx =  f*v
fcy = -f*u
fcmg, dr, drgeo = uv2mgdr(fcx, fcy)
fcxp, fcyp = np.cos(dr), np.sin(dr)    
fx  =  interp1d(ww6['zw'], dydx_1st(ww6['zw'], -np.mean(ww6['ttbx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww6['zw'], dydx_1st(ww6['zw'], -np.mean(ww6['ttby'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)    
Ttx =  fx(z)
Tty =  fy(z)
Ttmg, dr, drgeo = uv2mgdr(Ttx, Tty)
Ttxp, Ttyp = np.cos(dr), np.sin(dr)
fx  =  interp1d(ww6['zw'], dydx_1st(ww6['zw'], -np.mean(ww6['tswx'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
fy  =  interp1d(ww6['zw'], dydx_1st(ww6['zw'], -np.mean(ww6['tswy'][tInd-12:tInd,:],axis=0)), kind='linear', fill_value='extrapolate', axis=0)
Twx =  fx(z)
Twy =  fy(z)
Twmg, dr, drgeo = uv2mgdr(Twx, Twy)
Twxp, Twyp = np.cos(dr), np.sin(dr)
ax12.plot(  [-up,up],   [-vp,vp], linewidth=3.0, linestyle='-', color='k')
ax12.quiver(up, vp, up, vp, angles='xy', scale_units='xy', scale=10.0, color='k')
ax12.plot([0,fcxp], [0,fcyp], linewidth=3.0, linestyle='-', color='g')
ax12.quiver(fcxp, fcyp, fcxp, fcyp, angles='xy', scale_units='xy', scale=10.0, color='g')
ax12.text(fcxp+1*dist, fcyp-3*dist, str(np.round(fcmg*1e4,2)), fontsize=24, color='k')
ax12.plot([0,Ttxp], [0,Ttyp], linewidth=3.0, linestyle='-', color='r')
ax12.quiver(Ttxp, Ttyp, Ttxp, Ttyp, angles='xy', scale_units='xy', scale=10.0, color='r')
ax12.text(Ttxp+2*dist, Ttyp-0*dist, str(np.round(Ttmg*1e4,2)), fontsize=24, color='k')
ax12.plot([0,Twxp], [0,Twyp], linewidth=3.0, linestyle='-', color='b')
ax12.quiver(Twxp, Twyp, Twxp, Twyp, angles='xy', scale_units='xy', scale=10.0, color='b')
ax12.text(Twxp-7*dist, Twyp+0*dist, str(np.round(Twmg*1e4,2)), fontsize=24, color='k')
ax12.set_xlim(-1.6,1.6)
ax12.set_ylim(-1.6,1.6)
ax12.set_xticks(np.linspace(-1.6,1.6,17))
ax12.set_yticks(np.linspace(-1.6,1.6,17))
ax12.set_xticklabels([])
ax12.set_yticklabels([])
ax12.grid()
ax12.text(0.05, 0.92, 'f', color='k', fontsize=32, weight='bold', transform=ax12.transAxes)
ax12.text(0.05, 0.03, r'$\Delta \overline{\Theta} = -90.0^\circ$', color='k', fontsize=24, weight='bold', transform=ax12.transAxes)
# fig.tight_layout()
### legend
legends = [Line2D([0], [0], color='k', linestyle='-',  lw=2, label='Wind'),
           Line2D([0], [0], color='k', linestyle='--', lw=2, label='Wave'),
           Line2D([0], [0], color='r', linestyle='-',  lw=2, label='Friction Force'),
           Line2D([0], [0], color='b', linestyle='-',  lw=2, label='Wave-induced Force'),
           Line2D([0], [0], color='g', linestyle='-',  lw=2, label='Coriolis Force'),
           Line2D([0], [0], color='m', linestyle='-',  lw=2, label='Pressure Gradient')]
first_legend = fig.legend(handles=legends, ncol=3, frameon=False, labelspacing=0.6, columnspacing=3.6,
                          loc='upper center', bbox_to_anchor=(0.5, 1.01), bbox_transform=fig.transFigure, fontsize=25)
## save figure
fig.tight_layout()
fig.subplots_adjust(top=0.9)  # Leave space at the top for the legend
saveName = 'grpe_ekman.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()