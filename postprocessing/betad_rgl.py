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
from scipy.optimize import least_squares
from matplotlib.lines import Line2D


""" ---------------------------------------------------------- parameters ---------------------------------------------------------- """
g        = 9.81
nu       = 1.4e-5
kappa    = 0.4
alphacha = 0.012
rho_a    = 1.024
rho_w    = 1000.0
s        = rho_a/rho_w
dcc      = 2.0


""" -------------------------------------------------------- read data -------------------------------------------------------- """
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


prjDir = "/scratch/projects/paper2/data/JGR-Ocean-2023JC020722"

""" group A """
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
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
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
P2_A_1['wvrsv'] = wvrsvSeq
P2_A_1['wvsgs'] = wvsgsSeq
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
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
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
P2_A_2['wvrsv'] = wvrsvSeq
P2_A_2['wvsgs'] = wvsgsSeq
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
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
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
P2_A_3['wvrsv'] = wvrsvSeq
P2_A_3['wvsgs'] = wvsgsSeq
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
tSeq, zSeq, wvrsvSeq  = prdataExt_palm(outputDir, jobName, clist, 'w*v*')
tSeq, zSeq, wvsgsSeq  = prdataExt_palm(outputDir, jobName, clist, 'w"v"')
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
P2_A_4['wvrsv'] = wvrsvSeq
P2_A_4['wvsgs'] = wvsgsSeq
P2_A_4['wusw'] = wuswSeq
P2_A_4['wvsw'] = wvswSeq
wmSeq, wdSeq = calc_uv(uSeq, vSeq)
P2_A_4['wm'] = wmSeq
P2_A_4['wd'] = wdSeq
P2_A_4['u2'] = u2Seq
P2_A_4['v2'] = v2Seq
P2_A_4['w2'] = w2Seq


""" group B """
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


""" group C """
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


""" ------------------------------------------------------- process data ------------------------------------------------------- """
Uref = 7.688

### group A
GA = {}
GA['Ug']    = np.array([3.000, 3.000, 3.000, 3.000])
wm10_0, wd10_0 = zitp_vec(10.0, P2_A_1['u'][-1], P2_A_1['v'][-1], P2_A_1['H'])[:2]
wm10_1, wd10_1 = zitp_vec(10.0, P2_A_2['u'][-1], P2_A_2['v'][-1], P2_A_2['H'])[:2]
wm10_2, wd10_2 = zitp_vec(10.0, P2_A_3['u'][-1], P2_A_3['v'][-1], P2_A_3['H'])[:2]
wm10_3, wd10_3 = zitp_vec(10.0, P2_A_4['u'][-1], P2_A_4['v'][-1], P2_A_4['H'])[:2]
GA['U10']   = np.array([wm10_0, wm10_1, wm10_2, wm10_3])
GA['D10']   = np.array([wd10_0, wd10_1, wd10_2, wd10_3])
GA['L']     = np.array([ 32.0,  64.0, 128.0, 256.0])
GA['k']     = 2*np.pi/GA['L']
GA['A']     = 0.1/GA['k']
GA['omg']   = np.sqrt(GA['k']*g)
GA['Uorb']  = GA['A']*GA['omg']
GA['us']    = np.array([  0.02,  0.08,  0.14,  0.18])
GA['Dw']    = np.array([   0.0,   0.0,   0.0,   0.0])*np.pi/180
GA['ddr10'] = GA['Dw'] - GA['D10']
GA['c']     = np.sqrt(g/GA['k'])
wmwl_0, wdwl_0 = zitp_vec(0.5*GA['L'][0], P2_A_1['u'][-1], P2_A_1['v'][-1], P2_A_1['H'])[:2]
wmwl_1, wdwl_1 = zitp_vec(0.5*GA['L'][1], P2_A_2['u'][-1], P2_A_2['v'][-1], P2_A_2['H'])[:2]
wmwl_2, wdwl_2 = zitp_vec(0.5*GA['L'][2], P2_A_3['u'][-1], P2_A_3['v'][-1], P2_A_3['H'])[:2]
wmwl_3, wdwl_3 = zitp_vec(0.5*GA['L'][3], P2_A_4['u'][-1], P2_A_4['v'][-1], P2_A_4['H'])[:2]
GA['Ul']    = np.array([wmwl_0, wmwl_1, wmwl_2, wmwl_3])
GA['Dl']    = np.array([wdwl_0, wdwl_1, wdwl_2, wdwl_3])
GA['ddrwl'] = GA['Dw'] - GA['Dl']
GA['x1']    = g*GA['k']*GA['Uorb']
GA['x2']    = np.sqrt(g*GA['k'])*(GA['us']/GA['c'])**2.0*np.cos(GA['ddr10'])**2.0
GA['x3']    = (GA['U10']*np.cos(GA['ddr10'])-Uref)/GA['A']
GA['x4']    = GA['omg']*(GA['Ul']*np.cos(GA['ddrwl'])/GA['c']-1.0)*np.abs(GA['Ul']*np.cos(GA['ddrwl'])/GA['c']-1.0) 
GA['y']  = np.array([   -1.8,   -4.3,   -3.2,   -1.8])*1e-5

### group B
GB = {}
GB['Ug']    = np.array([3.000, 3.000, 3.000, 3.000])
wm10_0, wd10_0 = zitp_vec(10.0, P2_B_1['u'][-1], P2_B_1['v'][-1], P2_B_1['H'])[:2]
wm10_1, wd10_1 = zitp_vec(10.0, P2_B_2['u'][-1], P2_B_2['v'][-1], P2_B_2['H'])[:2]
wm10_2, wd10_2 = zitp_vec(10.0, P2_B_3['u'][-1], P2_B_3['v'][-1], P2_B_3['H'])[:2]
wm10_3, wd10_3 = zitp_vec(10.0, P2_B_4['u'][-1], P2_B_4['v'][-1], P2_B_4['H'])[:2]
GB['U10']   = np.array([wm10_0, wm10_1, wm10_2, wm10_3])
GB['D10']   = np.array([wd10_0, wd10_1, wd10_2, wd10_3])
GB['L']     = np.array([128.0, 128.0, 128.0, 128.0])
GB['k']     = 2*np.pi/GB['L']
GB['A']     = np.array([  1.0,   2.0,   4.0,   8.0])
GB['omg']   = np.sqrt(GB['k']*g)
GB['Uorb']  = GB['A']*GB['omg']
GB['us']    = np.array([  0.07,  0.14,  0.18,  0.24])
GB['Dw']    = np.array([   0.0,   0.0,   0.0,   0.0])*np.pi/180
GB['ddr10'] = GB['Dw'] - GB['D10']
GB['c']     = np.sqrt(g/GB['k'])
wmwl_0, wdwl_0 = zitp_vec(0.5*GB['L'][0], P2_B_1['u'][-1], P2_B_1['v'][-1], P2_B_1['H'])[:2]
wmwl_1, wdwl_1 = zitp_vec(0.5*GB['L'][1], P2_B_2['u'][-1], P2_B_2['v'][-1], P2_B_2['H'])[:2]
wmwl_2, wdwl_2 = zitp_vec(0.5*GB['L'][2], P2_B_3['u'][-1], P2_B_3['v'][-1], P2_B_3['H'])[:2]
wmwl_3, wdwl_3 = zitp_vec(0.5*GB['L'][3], P2_B_4['u'][-1], P2_B_4['v'][-1], P2_B_4['H'])[:2]
GB['Ul']    = np.array([wmwl_0, wmwl_1, wmwl_2, wmwl_3])
GB['Dl']    = np.array([wdwl_0, wdwl_1, wdwl_2, wdwl_3])
GB['ddrwl'] = GB['Dw'] - GB['Dl']
GB['x1']    = g*GB['k']*GB['Uorb']
GB['x2']    = np.sqrt(g*GB['k'])*(GB['us']/GB['c'])**2.0*np.cos(GB['ddr10'])**2.0
GB['x3']    = (GB['U10']*np.cos(GB['ddr10'])-Uref)/GB['A']
GB['x4']    = GB['omg']*(GB['Ul']*np.cos(GB['ddrwl'])/GB['c']-1.0)*np.abs(GB['Ul']*np.cos(GB['ddrwl'])/GB['c']-1.0) 
GB['y']  = np.array([ -4.6,  -3.2,   -1.2,   -0.6])*1e-5

### group C
f0 = interp1d(P2_C_2['H'], P2_C_2['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
f1 = interp1d(P2_C_3['H'], P2_C_3['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
f2 = interp1d(P2_C_4['H'], P2_C_4['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
f3 = interp1d(P2_C_5['H'], P2_C_5['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)
f4 = interp1d(P2_C_6['H'], P2_C_6['wm'][-1], kind='linear', fill_value='extrapolate', axis=0)

GC = {}
GC['Ug']    = np.array([3.000, 5.000, 10.00,  3.00,  5.00])
wm10_0, wd10_0 = zitp_vec(10.0, P2_C_2['u'][-1], P2_C_2['v'][-1], P2_C_2['H'])[:2]
wm10_1, wd10_1 = zitp_vec(10.0, P2_C_3['u'][-1], P2_C_3['v'][-1], P2_C_3['H'])[:2]
wm10_2, wd10_2 = zitp_vec(10.0, P2_C_4['u'][-1], P2_C_4['v'][-1], P2_C_4['H'])[:2]
wm10_3, wd10_3 = zitp_vec(10.0, P2_C_5['u'][-1], P2_C_5['v'][-1], P2_C_5['H'])[:2]
wm10_4, wd10_4 = zitp_vec(10.0, P2_C_6['u'][-1], P2_C_6['v'][-1], P2_C_6['H'])[:2]
GC['U10']   = np.array([wm10_0, wm10_1, wm10_2, wm10_3, wm10_4])
GC['D10']   = np.array([wd10_0, wd10_1, wd10_2, wd10_3, wd10_4])
GC['L']     = np.array([128.0, 128.0, 128.0, 128.0, 128.0])
GC['k']     = 2*np.pi/GC['L']
GC['A']     = np.array([  2.0,   2.0,   2.0,   2.0,   2.0])
GC['omg']   = np.sqrt(GC['k']*g)
GC['Uorb']  = GC['A']*GC['omg']
GC['us']    = np.array([ 0.14,  0.08,  0.24,  0.24,  0.33])
GC['Dw']    = np.array([  0.0,   0.0,   0.0, 180.0, 180.0])*np.pi/180
GC['ddr10'] = GC['Dw'] - GC['D10']
GC['c']     = np.sqrt(g/GC['k'])
wmwl_0, wdwl_0 = zitp_vec(0.5*GC['L'][0], P2_C_2['u'][-1], P2_C_2['v'][-1], P2_C_2['H'])[:2]
wmwl_1, wdwl_1 = zitp_vec(0.5*GC['L'][1], P2_C_3['u'][-1], P2_C_3['v'][-1], P2_C_3['H'])[:2]
wmwl_2, wdwl_2 = zitp_vec(0.5*GC['L'][2], P2_C_4['u'][-1], P2_C_4['v'][-1], P2_C_4['H'])[:2]
wmwl_3, wdwl_3 = zitp_vec(0.5*GC['L'][3], P2_C_5['u'][-1], P2_C_5['v'][-1], P2_C_5['H'])[:2]
wmwl_4, wdwl_4 = zitp_vec(0.5*GC['L'][4], P2_C_6['u'][-1], P2_C_6['v'][-1], P2_C_6['H'])[:2]
GC['Ul']    = np.array([wmwl_0, wmwl_1, wmwl_2, wmwl_3, wmwl_4])
GC['Dl']    = np.array([wdwl_0, wdwl_1, wdwl_2, wdwl_3, wdwl_4])
GC['ddrwl'] = GC['Dw'] - GC['Dl']
GC['x1']    = g*GC['k']*GC['Uorb']
GC['x2']    = np.sqrt(g*GC['k'])*(GC['us']/GC['c'])**2.0*np.cos(GC['ddr10'])**2.0
GC['x3']    = (GC['U10']*np.cos(GC['ddr10'])-Uref)/GC['A']
GC['x4']    = GC['omg']*(GC['Ul']*np.cos(GC['ddrwl'])/GC['c']-1.0)*np.abs(GC['Ul']*np.cos(GC['ddrwl'])/GC['c']-1.0) 
GC['y']  = np.array([ -2.6,  -1.4,   -0.2,   -4.9,   -10.0])*1e-5


""" interpolation """
x1  = np.hstack((GA['x1'],GB['x1'],GC['x1']))
x2  = np.hstack((GA['x2'],GB['x2'],GC['x2']))*1e4
x4  = np.hstack((GA['x4'],GB['x4'],GC['x4']))
y   = np.hstack((GA['y'], GB['y'], GC['y']))*1e4

def calc_y1(k, y):
    return k*x1 - y

def calc_y2(k, y):
    return k*x2 - y

def calc_y3(para, y):
    Uref, k = para
    xa = (GA['U10']*np.cos(GA['ddr10'])-Uref)/GA['A']
    xb = (GB['U10']*np.cos(GB['ddr10'])-Uref)/GB['A']
    xc = (GC['U10']*np.cos(GC['ddr10'])-Uref)/GC['A']
    # xd = (GD['U10']*np.cos(GD['ddr10'])-Uref)/GD['A']
    x3  = np.hstack((xa,xb,xc))
    return k*x3 - y

def calc_y4(k, y):
    return k*x4 - y

xx = np.linspace(-100.0, 100.0, 2001)

### calc_y1
# Initial guess for k
initial_guess = [-0.1]
# Perform the least squares optimization
result = least_squares(calc_y1, initial_guess, args=(y,))
# Extract the optimal parameters
k1 = result.x
y1 = xx*k1
# RMSE
err1 = np.sqrt(np.mean((y-k1*x1)**2))

### calc_y2
# Initial guess for k
initial_guess = [-0.1]
# Perform the least squares optimization
result = least_squares(calc_y2, initial_guess, args=(y,))
# Extract the optimal parameters
k2 = result.x
# k2 = -0.16
y2 = xx*k2
# RMSE
err2 = np.sqrt(np.mean((y-k2*x2)**2))

### calc_y3
# Initial guess for Uref and k
initial_guess = [7.3, 0.1]
# Perform the least squares optimization
result = least_squares(calc_y3, initial_guess, args=(y,))
# Extract the optimal parameters
Uref, k3 = result.x
xa = (GA['U10']*np.cos(GA['ddr10'])-Uref)/GA['A']
xb = (GB['U10']*np.cos(GB['ddr10'])-Uref)/GB['A']
xc = (GC['U10']*np.cos(GC['ddr10'])-Uref)/GC['A']
# xd = (GD['U10']*np.cos(GD['ddr10'])-Uref)/GD['A']
x3  = np.hstack((xa,xb,xc))
y3 = xx*k3
# RMSE
err3 = np.sqrt(np.mean((y-k3*x3)**2))

### calc_y4
# Initial guess for k
initial_guess = [0.1]
# Perform the least squares optimization
result = least_squares(calc_y4, initial_guess, args=(y,))
# Extract the optimal parameters
k4 = result.x
y4 = xx*k4
# RMSE
err4 = np.sqrt(np.mean((y-k4*x4)**2))


""" -------------------------------------------------------- plotting ------------------------------------------------------- """
fig, axs = plt.subplots(2, 2, sharey=False)
fig.set_size_inches(12.6, 12.6)
fig.suptitle('')

### subplot00
axs[0,0].plot(GA['x1'], GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[0,0].plot(GB['x1'], GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[0,0].plot(GC['x1'], GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
# axs[0,0].plot(xx, y1, label='', linewidth=2.0, linestyle='--', color='k')
axs[0,0].set_xlabel(r"$\mathrm{\omega^2 u_{orb}}$", fontsize=24)
axs[0,0].set_ylabel(r'$\mathrm{\beta^d} \times 10^4$', fontsize=24)
axs[0,0].set_xlim(-0.4, 4.0)
# axs[0,0].set_xlim(-0.8, 8.0)
axs[0,0].set_ylim(-1.2, 0.2)
axs[0,0].set_xticks(np.linspace(0.0,4.0,5))
axs[0,0].set_xticklabels(np.round(np.linspace(0.0,4.0,5),2), rotation=0)
axs[0,0].set_yticks(np.linspace(-1.2,0.2,8))
axs[0,0].set_yticklabels(np.round(np.linspace(-1.2,0.2,8),2), rotation=0)
axs[0,0].tick_params(axis='both', which='major', labelsize=20)
axs[0,0].grid()
# axs[0,0].text(0.46, 0.32, 'RMSE = ' + str(np.round(err1,2)), color='k', fontsize=24, transform=axs[0,0].transAxes)
axs[0,0].text(0.05, 0.03, 'a', color='k', fontsize=32, weight='bold', transform=axs[0,0].transAxes)

### subplot01
axs[0,1].plot(GA['x2']*1e4, GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[0,1].plot(GB['x2']*1e4, GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[0,1].plot(GC['x2']*1e4, GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
# axs[0,1].plot(xx, y2, label='', linewidth=2.0, linestyle='--', color='k')
axs[0,1].set_xlabel(r"$\mathrm{\omega(u_*/c)^2 \cos^2\Delta\Theta_{10}} \times 10^5$", fontsize=24)
# axs[0,1].set_ylabel(r'$\mathrm{\beta^d}$', fontsize=24)
axs[0,1].set_xlim(-0.3, 3.0)
# axs[0,1].set_xlim(-1.0, 4.0)
axs[0,1].set_ylim(-1.2, 0.2)
axs[0,1].set_xticks(np.linspace(0.0,3.0,6))
axs[0,1].set_xticklabels(np.round(np.linspace(0.0,3.0,6),2), rotation=0)
axs[0,1].set_yticks(np.linspace(-1.2,0.2,8))
axs[0,1].set_yticklabels([])
axs[0,1].tick_params(axis='both', which='major', labelsize=20)
axs[0,1].grid()
# axs[0,1].text(0.50, 0.56, 'RMSE = ' + str(np.round(err2,2)), color='k', fontsize=24, transform=axs[0,1].transAxes)
axs[0,1].text(0.05, 0.03, 'b', color='k', fontsize=32, weight='bold', transform=axs[0,1].transAxes)

### subplot10
# xx = np.linspace(-6.0, 30.0, 361)
# yy = -0.1 * xx
axs[1,0].plot(GA['x3'], GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[1,0].plot(GB['x3'], GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[1,0].plot(GC['x3'], GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
axs[1,0].plot(xx, y3, label='', linewidth=2.0, linestyle='--', color='k')
# axs[1,0].plot(xx, yy, label='', linewidth=2.0, linestyle='--', color='k')
axs[1,0].set_xlabel(r"$\mathrm{(U_{10}\cos\Delta\Theta_{10}-U_{ref})/A}$", fontsize=24)
axs[1,0].set_ylabel(r'$\mathrm{\beta^d} \times 10^4$', fontsize=24)
axs[1,0].set_xlim(-12.0,1.2)
# axs[1,0].set_xlim(-15.0,1.5)
axs[1,0].set_ylim(-1.2, 0.2)
axs[1,0].set_xticks(np.linspace(-12.0,0.0,5))
axs[1,0].set_xticklabels(np.round(np.linspace(-12.0,0.0,5),2), rotation=0)
axs[1,0].set_yticks(np.linspace(-1.2,0.2,8))
axs[1,0].set_yticklabels(np.round(np.linspace(-1.2,0.2,8),2), rotation=0)
axs[1,0].tick_params(axis='both', which='major', labelsize=20)
axs[1,0].grid()
axs[1,0].text(0.08, 0.30, 'RMSE = ' + str(np.round(err3,2)), color='k', fontsize=24, transform=axs[1,0].transAxes)
axs[1,0].text(0.05, 0.03, 'c', color='k', fontsize=32, weight='bold', transform=axs[1,0].transAxes)

### subplot11
axs[1,1].plot(GA['x4'], GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[1,1].plot(GB['x4'], GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[1,1].plot(GC['x4'], GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
axs[1,1].plot(xx, y4, label='', linewidth=2.0, linestyle='--', color='k')
# axs[1,1].set_xlabel(r"$\mathrm{\omega(u_{\lambda/2}*\cos\Delta\Theta_{\lambda/2}/c-1)|u_{\lambda/2}*\cos\Delta\Theta_{\lambda/2}/c-1|}$", fontsize=24)
axs[1,1].set_xlabel(r"$\mathrm{\omega \left( \dfrac{U_{\lambda/2}\cos\Delta\Theta_{\lambda/2}}{c}-1 \right) \left| \dfrac{U_{\lambda/2}\cos\Delta\Theta_{\lambda/2}}{c}-1 \right|}$", fontsize=20)
# axs[1,1].set_ylabel(r'$\mathrm{\beta^d} \times 10^4$', fontsize=24)
axs[1,1].set_xlim(-1.0, 0.1)
# axs[1,1].set_xlim(-4.0, 0.4)
axs[1,1].set_ylim(-1.2, 0.2)
axs[1,1].set_xticks(np.linspace(-1.0,0.0,6))
axs[1,1].set_xticklabels(np.round(np.linspace(-1.0,0.0,6),2), rotation=0)
axs[1,1].set_yticks(np.linspace(-1.2,0.2,8))
axs[1,1].set_yticklabels([])
axs[1,1].tick_params(axis='both', which='major', labelsize=20)
axs[1,1].grid()
axs[1,1].text(0.16, 0.26, 'RMSE = ' + str(np.round(err4,2)), color='k', fontsize=24, transform=axs[1,1].transAxes)
axs[1,1].text(0.05, 0.03, 'd', color='k', fontsize=32, weight='bold', transform=axs[1,1].transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='', marker='o', markersize=12, markerfacecolor='none', mew=3.6, label='GA'),
           Line2D([0], [0], color='r', linestyle='', marker='^', markersize=12, markerfacecolor='none', mew=3.6, label='GB'),
           Line2D([0], [0], color='b', linestyle='', marker='s', markersize=12, markerfacecolor='none', mew=3.6, label='GC')]
first_legend = axs[1,1].legend(handles=legends, loc="lower right", fontsize=24)

fig.tight_layout() # adjust the layout
saveName = 'betad_rgl.jpg'
saveDir = '/scratch/projects/paper2/fig'
if not os.path.exists(saveDir):
    os.makedirs(saveDir)
plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()