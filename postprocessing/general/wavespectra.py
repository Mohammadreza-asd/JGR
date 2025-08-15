import os
import sys
sys.path.append('/scratch/post-processing/general')
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import root
from funcs_general import calc_zSeq

""" ---------------------------------------------------------- parameters ---------------------------------------------------------- """
g        = 9.81
nu       = 1.4e-5
kappa    = 0.4
alphacha = 0.012
rho_a    = 1.024
rho_w    = 1000.0
s        = rho_a/rho_w

""" --------------------------------------------------------- wave spectrum -------------------------------------------------------- """
def wspc_dnl(omg, U10=3.0, cp=3.6):
    
    alpha = 0.006*(U10/cp)**0.55
    gamma = 1.7 + 6.0*np.log(U10/cp)
    sigma = 0.08*(1.0 + 4.0*(cp/U10)**3.0)
    omg_p = 9.81/cp
    
    r = np.exp(-(1.5 * omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dnl_fmax = alpha * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * np.exp(-0.4**4.0) * gamma**r
    
    r = np.exp(-(omg - omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dnl1 = alpha * g**2.0 / omg**4.0 / omg_p * np.exp(-(omg_p/omg)**4.0) * gamma**r

    dnl2 = dnl_fmax * (omg / 2.5 / omg_p)**(-6.0)
    return np.where(omg<=2.5*omg_p, dnl1, dnl2)


def wspc_dns(omg, U10=3.0, cp=3.6):
    
    alpha = 0.006*(U10/cp)**0.55
    gamma = 1.7 + 6.0*np.log(U10/cp)
    sigma = 0.08*(1.0 + 4.0*(U10/cp)**3.0)
    omg_p = 9.81/cp
    
    r = np.exp(-(1.5 * omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns_fmax = alpha * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * np.exp(-0.4**4.0) * gamma**r * np.exp(-0.01*(2.5*omg_p)**3.0)
    
    r = np.exp(-(omg - omg_p)**2.0 / (2.0*sigma**2.0*omg_p**2.0))
    dns1 = alpha * (g**2.0) / omg**4.0 / omg_p * np.exp(-(omg_p/omg)**4.0) * gamma**r * np.exp(-0.01*omg**3.0)

    dns2 = dns_fmax * (omg / 2.5 / omg_p)**(-5.0)
    return np.where(omg<=2.5*omg_p, dns1, dns2)


def dspc_cos2(ddr):
    return 1.0/np.pi * np.cos(0.5*ddr)**2.0

""" ------------------------------------------------------- constant flux layer model ------------------------------------------------------ """
""" functions """
### decay function over z
def dcz(z, k):
    return np.exp(-1.0*k*z) / z

def dcz_itg(z1, z2, k):
    z  = np.geomspace(z1, z2, 101)
    itg = 0.0
    for i in range(100):
        itg = itg + 0.5 * (dcz(z[i], k) + dcz(z[i+1], k)) * (z[i+1] - z[i])
    return itg

### calculate statistical momentums of the wave spectrum
def calc_wstt(omg, omg_c, wspc):
    m0d = 0.0; m1d = 0.0; m2d = 0.0
    m0g = 0.0; m1g = 0.0
    for i in range(omgn-1):
        if omg[i] <= omg_c:
            y1  = wspc[i]
            y2  = wspc[i+1]
            m0d = m0d + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
            y1  = wspc[i]   * omg[i]
            y2  = wspc[i+1] * omg[i+1]
            m1d = m1d + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
            y1  = wspc[i]   * omg[i]**2.0
            y2  = wspc[i+1] * omg[i+1]**2.0
            m2d = m2d + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
        else:
            y1  = wspc[i]
            y2  = wspc[i+1]
            m0g = m0g + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
            y1  = wspc[i]   * omg[i]
            y2  = wspc[i+1] * omg[i+1]
            m1g = m1g + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
            
    As   = 2.0*np.sqrt(m0d)
    kg   = (m1g/m0g)**2.0/g
    kd   = (m1d/m0d)**2.0/g
    Uorb = np.sqrt(2.0*m2d/m0d)*As
    return kg, kd, As, Uorb

### calculate wave-induced stress
def calc_mflw(omg, omg_c, wspc, us):
    z_0 = alphacha * us**2.0 / g
    z_e = z_0 + 0.1*nu/us
    
    tswx = 0.0; tswy = 0.0
    twwx = 0.0; twwy = 0.0

    for i in range(omg.size-1):
        if omg[i] <= omg_c:
            f_e   = 0.8*(0.008+(0.015-0.018*np.cos(ddr))*us/Uorb)
            betad = -16.0*f_e*omg[i]**2.0*Uorb/g
            # betad = -30.0 * omg[i] * (us*omg[i]/g)**2.0
            y1    = betad * wspc[i] * omg[i]
            betad = -16.0*f_e*omg[i+1]**2.0*Uorb/g
            # betad = -30.0 * omg[i] * (us*omg[i]/g)**2.0
            y2    = betad * wspc[i+1] * omg[i+1]
            tswx  = tswx + 0.5 * (y1+y2) * (omg[i+1]-omg[i]) * np.cos(swdr)
            tswy  = tswy + 0.5 * (y1+y2) * (omg[i+1]-omg[i]) * np.sin(swdr)
            Smflw[i] = y1
        else:
            lgl   = np.min([np.log(omg[i]**2.0/g*z_e) + kappa/(us/g*omg[i]*np.cos(0)), -3.0])
            cbeta = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
            betag = cbeta * omg[i] * (us*omg[i]/g)**2.0
            Scbt[i] = cbeta
            Sbtg[i] = betag
            y1    = betag * wspc[i] * omg[i]
            lgl   = np.min([np.log(omg[i+1]**2.0/g*z_e) + kappa/(us/g*omg[i+1]*np.cos(0)), -3.0])
            cbeta = np.min([1.2/kappa**2.0*np.exp(lgl)*lgl**4.0, 100.0])
            betag = cbeta * omg[i+1] * (us*omg[i+1]/g)**2.0
            y2    = betag * wspc[i+1] * omg[i+1]
            twwx  = twwx + 0.5 * (y1+y2) * (omg[i+1]-omg[i]) * np.cos(wndr)
            twwy  = twwy + 0.5 * (y1+y2) * (omg[i+1]-omg[i]) * np.sin(wndr)
            Smflw[i] = y1
        Cmflw[i+1] = Cmflw[i] + 0.5 * (y1+y2) * (omg[i+1]-omg[i])
    Scbt[i+1]  = cbeta
    Sbtg[i+1]  = betag
    Smflw[i+1] = y2
            
    tww0 = np.array([twwx, twwy])
    tsw0 = np.array([tswx, tswy])
    
    # tww0 = np.array([ 0.000, 0.000])
    # tsw0 = np.array([-0.030, 0.000])
        
    return tww0, tsw0, Smflw, Cmflw, Scbt, Sbtg


def f(ttot, Umo):
    us = np.sum(ttot**2.0)**0.25
    z_0 = alphacha * us**2.0 / g
    z_e = z_0 + 0.1*nu/us
    
    a = dcz_itg(z_e, 10.0, kg)
    b = dcz_itg(z_e, 10.0, kd)
    c = np.log(10.0/z_e)
    
    tww0, tsw0, Smflw, Scbt, Sbtg = calc_mflw(omg, omg_c, wspc, us)
    
    print('wspc30: ', wspc[30], ' wspc40: ', wspc[40], ' wspc50: ', wspc[50])
    print('us: ', us, ' z_e: ', z_e, ' omg_c: ', omg_c)
    print('twwx: ', tww0[0], ' tswx: ', tsw0[0], ' u10: ', Umo[0], ' v10: ', Umo[1])
    
    return Umo + (tww0 * a + tsw0 * b - ttot * c) / (kappa * us)
    

def wm_cfl(z, ttot, tww0, tsw0):
    us  = np.sum(ttot**2.0)**0.25
    z_0 = alphacha * us**2.0 / g
    z_e = z_0 + 0.1*nu/us

    a = dcz_itg(z_e, z, kg)
    b = dcz_itg(z_e, z, kd)
    c = np.log(z/z_e)
    return - (tww0 * a + tsw0 * b - ttot * c) / (kappa * us)



""" -------------------------------------------------------------- INPUT ----------------------------------------------------------- """
Umo  = np.array([4.0, 0.0])
swdr = 0.0

omgn  = 101
omg_st, omg_en = (1.0e-2, 10.0*np.e**0.0)



""" coef derivation """
wndr  = np.arctan2(Umo[1], Umo[0])
ddr   = wndr - swdr
U10   = np.sqrt(np.sum(Umo**2.0))
omg_c = g/U10


""" calculate wave spectrum """
omg   = np.geomspace(omg_st, omg_en, omgn)
Scbt  = np.zeros(omg.shape)
Sbtg  = np.zeros(omg.shape)
Smflw = np.zeros(omg.shape)
Cmflw = np.zeros(omg.shape)

### Donelan local
Sdnl = wspc_dnl(omg, U10=U10, cp=U10*1.2)
### Donelan remote
Sdns = wspc_dns(omg, U10=10.93, cp=13.12)
### select wave spectrum
wspc = Sdns


""" calculate wave spectrum parameters """
kg, kd, As, Uorb = calc_wstt(omg, omg_c, wspc)

""" calculate wave-induced stress """
us = 0.268
tww0, tsw0, Smflw, Cmflw, Scbt, Sbtg = calc_mflw(omg, omg_c, wspc, us)


""" find the total stress """
# kg = 1.0e3
### first guess of total stress
# ttot0 = np.array([1.286e-1,1.000e-08])
ttot0 = np.array([3.210815e-02,9.620242e-03])
ttot0 = np.array([6.901e-03,9.620242e-06])
### iteration
sol = root(f, ttot0, args=(Umo), method='anderson', jac=None, tol=1.0e-6, callback=None, options=None)

if sol.success:
    ttot = sol.x
    us = np.sum(ttot**2.0)**0.25
    z_0 = alphacha * us**2.0 / g
    z_e = z_0 + 0.1*nu/us
        
    tww0, tsw0, Smflw, Scbt, Sbtg = calc_mflw(omg, omg_c, wspc, us)
    ttb0 = ttot - tww0 - tsw0
    tl0  = tww0 + ttb0
    ust = np.sum(ttb0**2.0)**0.25
    usl = np.sum(tl0**2.0)**0.25
    
    ws10 = wm_cfl(10.0, ttot, tww0, tsw0)
    
    print("u10: ", ws10[0], " v10: ", ws10[1])
    print("U10: ", np.sum(ws10**2.0)**0.5)
    print("twwx: " , tww0[0], " twwy: " , tww0[1], " tww: ", np.sum(tww0**2.0)**0.5)
    print("tswx: " , tsw0[0], " tswy: " , tsw0[1], " tsw: ", np.sum(tsw0**2.0)**0.5)
    print("ttbx: " , ttb0[0], " ttby: " , ttb0[1], " ttb: ", np.sum((ttb0)**2.0)**0.5)
    print("tlx: "  , tl0[0],  " tly: "  , tl0[1] , " tl: " , np.sum((tl0)**2.0)**0.5)
    print("ttotx: ", ttot[0], " ttoty: ", ttot[1], " ttot: ", np.sum(ttot**2.0)**0.5)
    print(" z_e: ", z_e, " us: ", us, "usl: ", usl, " ust: ", ust)
    print("resi: ", np.sum((ws10-Umo)**2.0)**0.5)
else:
    print("Cannot find solution.")
    

""" -------------------------------------------------------------- plot -------------------------------------------------------------- """
""" wave spectrum """
fig, ax = plt.subplots(figsize=(10,6))
# ax.plot(omg, wspc, label='sum', linewidth=2.0, marker='', linestyle='-', color='k')
# ax.plot(omg, Sjw, label='JONSWAP', linewidth=2.0, marker='', linestyle='-', color='r')
ax.plot(omg, Sdnl, label='Donelan local', linewidth=2.0, marker='', linestyle='-', color='b')
# ax.plot(omg, Sdns, label='Donelan swell', linewidth=2.0, marker='', linestyle='-', color='g')
ax.set_xlabel(r"$\mathrm{\omega}$ ($\mathrm{s^{-1}}$)", fontsize=20)
ax.set_ylabel(r'$\mathrm{S}$ ($\mathrm{m^2 \cdot s}$)', fontsize=20)
ax.set_xlim(0.0, 10)
ax.set_ylim(0.0, 0.2)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.66,0.8), loc=6, borderaxespad=0, fontsize=16)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
plt.show()
plt.close()



""" wave-induced momentum flux spectrum """
fig, ax = plt.subplots(figsize=(8,6))
ax.plot(omg, Smflw, label='Donelan 1985', linewidth=2.0, marker='', linestyle='-', color='k')
ax.set_xlabel(r"($\mathrm{s^{-1}}$)", fontsize=20)
ax.set_ylabel(r'$\mathrm{S_{\tau_w}}$ ($\mathrm{m^2/s}$)', fontsize=20)
ax.set_xlim(0.0, 100.0)
# ax.set_ylim(-0.04, 0.005)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.50,0.8), loc=6, borderaxespad=0, fontsize=16)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
plt.show()
plt.close()


""" wave-induced momentum flux percentage spectrum """
fig, ax = plt.subplots(figsize=(8,6))
ax.plot(omg, Cmflw/np.sqrt(np.sum(tww0**2.0)), label='Donelan 1985', linewidth=2.0, marker='', linestyle='-', color='k')
# ax.set_xlabel(r"($\mathrm{s^{-1}}$)", fontsize=20)
# ax.set_ylabel(r'$\mathrm{S_{\tau_w}}$ ($\mathrm{m^2/s}$)', fontsize=20)
ax.set_xlim(0.0, 1500.0)
ax.set_ylim(0.0, 1.0)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
ax.set_yticks(np.linspace(0,1.0,21))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.50,0.8), loc=6, borderaxespad=0, fontsize=16)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
plt.show()
plt.close()




""" betag & cbeta spectrum """
fig, ax = plt.subplots(figsize=(10,6))
# ax.plot(omg, Sbtg, label='Donelan 1985', linewidth=2.0, marker='', linestyle='-', color='k')
ax.plot(omg, Scbt, label='Donelan 1985', linewidth=2.0, marker='', linestyle='-', color='k')
ax.set_xlabel(r"($\mathrm{s^{-1}}$)", fontsize=20)
ax.set_ylabel(r'$\mathrm{\beta^g}$', fontsize=20)
ax.set_xlim(0.0, 100.0)
# ax.set_ylim(0.0, 10.0)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.66,0.8), loc=6, borderaxespad=0, fontsize=16)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
plt.show()
plt.close()



""" wind speed profile """
z, zw = calc_zSeq(160, 2.0, 2.0, 1.024, 16.0)
ws1 = np.zeros((z.size,2))
# ws2 = np.zeros((z.size,2))
# ws3 = np.zeros((z.size,2))
# ws4 = np.zeros((z.size,2))
for zInd in range(1,54):
    ws1[zInd] = wm_cfl(z[zInd], ttot, tww0, tsw0)
    # ws2[zInd] = wm_cfl(z[zInd], np.array([-2.706e-01, -0.000e-08]), np.array([ 1.000e-02, 0.000e-00]), np.array([-5.000e-1, 0.000e-0]))
    # ws3[zInd] = wm_cfl(z[zInd], np.array([-2.705e-01, -0.000e-08]), np.array([ 1.000e-01, 0.000e-00]), np.array([-5.000e-1, 0.000e-0]))
    # ws4[zInd] = wm_cfl(z[zInd], np.array([-2.699e-01, -0.000e-08]), np.array([ 1.000e-00, 0.000e-00]), np.array([-5.000e-1, 0.000e-0]))
fig, ax = plt.subplots(figsize=(10,6))
ax.plot(ws1[1:,0], z[1:], label='ws1', linewidth=2.0, marker='', linestyle='-', color='k')
# ax.plot(ws2[1:,0], z[1:], label='ws2', linewidth=2.0, marker='', linestyle='--', color='k')
# ax.plot(ws3[1:,0], z[1:], label='ws3', linewidth=2.0, marker='', linestyle=':', color='k')
# ax.plot(ws4[1:,0], z[1:], label='ws4', linewidth=2.0, marker='', linestyle='-.', color='k')
ax.set_xlabel(r"$\mathrm{u}$ (m/s)", fontsize=20)
ax.set_ylabel(r'$\mathrm{z}$ ($\mathrm{m}$)', fontsize=20)
ax.set_xlim(0.0, 20.0)
ax.set_ylim(0.0, 200.0)
# ax.set_xticks(np.linspace(0.4,1.6,7))
# ax.set_xticklabels(np.round(np.linspace(0.4,1.6,7),2), rotation=0)
# ax.set_yticks(np.linspace(0,1.2,7))
# ax.set_yticklabels(np.round(np.linspace(0.0,1.2,7),2), rotation=0)
ax.legend(bbox_to_anchor=(0.16,0.8), loc=6, borderaxespad=0, fontsize=16)
ax.grid()
ax.set_title('')
fig.tight_layout() # adjust the layout
plt.show()
plt.close()