import os
import sys
sys.path.append('/scratch/post-processing/general')
import numpy as np
from netCDF4 import Dataset
import pickle
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.integrate import quad
from scipy.optimize import root
from funcs_general import *


""" --------------------------------------------------------- wave spectrum -------------------------------------------------------- """
def wspc_dns(omg, U10=3.0, cp=3.6):
    
    alpha = 0.006*(U10/cp)**0.55
    gamma = 1.7 + 6.0*np.log(U10/cp)
    sigma = 0.08*(1.0 + 4.0*(cp/U10)**3.0)
    omg_p = 9.81/cp
    
    r = np.exp(-(1.5 * omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns_fmax = alpha * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * np.exp(-0.4**4.0) * gamma**r * np.exp(-0.01*(2.5*omg_p)**3.0)
    
    r = np.exp(-(omg - omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns1 = alpha * (g**2.0) / omg**4.0 / omg_p * np.exp(-(omg_p/omg)**4.0) * gamma**r * np.exp(-0.01*omg**3.0)

    dns2 = dns_fmax * (omg / 2.5 / omg_p)**(-5.0)
    return np.where(omg<=2.5*omg_p, dns1, dns2)


def calc_wspc(mspc, dspc):
    wspc =  np.zeros((mspc.size,dspc.size))
    for i in range(mspc.size):
        for j in range(dspc.size):
            wspc[i,j] = mspc[i] * dspc[j]
    return wspc


### calculate wave-induced stress
def calc_beta(us, Uorb):
    wm10, wd10 = zitp_vec(  10.0, uSeq, vSeq, zSeq)[:2]
    
    p1 = np.zeros(omg.size)
    p2 = np.zeros(omg.size)
    p3 = np.zeros(omg.size)
    p4 = np.zeros(omg.size)
    
    for i in range(omg.size-1):
        omg1 = omg[i]
        omg2 = omg[i+1]
        domg = omg2 - omg1
        kd   = omg1**2.0/g
        wl   = 2*np.pi / kd
        wmwl, wdwl = zitp_vec(0.5*wl, uSeq, vSeq, zSeq)[:2]
        
        for j in range(wdr.size-1):
            dwdr  = wdr[j+1] - wdr[j]
            cosw  = np.cos(wdr[j])
            sinw  = np.sin(wdr[j])
            cos1  = np.cos(wdr[j])*np.cos(wd10) + np.sin(wdr[j])*np.sin(wd10)
            cos2  = cos1**2.0
            omg_c = g/wm10/cos1
            
            if omg_c <= 0.0 or omg1 <= omg_c:
                f_e   =  0.8*(0.008+(0.015-0.018*cos1)*us/Uorb)
                p1[i] =  p1[i] -16.0*f_e*omg1**2.0*Uorb/g


            else:
                lgl   = np.min([np.log(omg1**2.0/g*z_e) + kappa/(us/g*omg1*cos1), -3.0])
                cbeta = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
                betag = cbeta * omg1 * (us*omg1/g)**2.0
                y1    = betag * wspc[i,j] * omg1
                lgl   = np.min([np.log(omg2**2.0/g*z_e) + kappa/(us/g*omg2*cos1), -3.0])
                cbeta = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
                betag = cbeta * omg2 * (us*omg2/g)**2.0
                y2    = betag * wspc[i+1,j+1] * omg2
                twwx  = twwx + 0.5 * (y1+y2) * domg * dwdr * cos2 * np.cos(wd10)
                twwy  = twwy + 0.5 * (y1+y2) * domg * dwdr * cos2 * np.sin(wd10)
    print("Averaged wave number: ", str(kd_av/we))
    print("Averaged cbeta: ", str(cbeta_av/we))
    print("Wave damping rate: ", str(betad_av/we*s))
    return twwx, twwy, tswx, tswy, tswx_itg, tswy_itg


""" ----------------------------------------------------- test plotting ------------------------------------------------------- """



""" -------------------------------------------------------- plotting --------------------------------------------------------- """
fig, axs = plt.subplots(2, 2, sharey=False)
fig.set_size_inches(12, 12)
fig.suptitle('')

### subplot00
axs[0,0].plot(omg, P1[0], label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='-', color='k')
axs[0,0].set_xlabel(r"$\mathrm{\omg}$ (rad/s)", fontsize=20)
axs[0,0].set_ylabel(r'$\mathrm{\beta^d} \times 10^4$', fontsize=20)
axs[0,0].set_xlim(-0.4, 4.0)
# axs[0,0].set_xlim(-0.8, 8.0)
axs[0,0].set_ylim(-1.2, 0.2)
axs[0,0].set_xticks(np.linspace(0.0,4.0,5))
axs[0,0].set_xticklabels(np.round(np.linspace(0.0,4.0,5),2), rotation=0)
axs[0,0].set_yticks(np.linspace(-1.2,0.2,8))
axs[0,0].set_yticklabels(np.round(np.linspace(-1.2,0.2,8),2), rotation=0)
axs[0,0].tick_params(axis='both', which='major', labelsize=20)
axs[0,0].grid()
axs[0,0].text(0.46, 0.32, 'RMSE = ' + str(np.round(err1,2)), color='k', fontsize=20, transform=axs[0,0].transAxes)
axs[0,0].text(0.05, 0.03, 'a', color='k', fontsize=30, weight='bold', transform=axs[0,0].transAxes)