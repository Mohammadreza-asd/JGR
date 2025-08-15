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


""" -------------------------------------------------------- calculation -------------------------------------------------------- """
def calc_x_GA(L, us):
    Ak   = 0.1
    A    = 0.1*L/2.0/np.pi
    k    = 2.0*np.pi/L
    omg  = np.sqrt(k*g)
    Uorb = A*omg
    c    = omg/k
    x1   = omg**2.0*Uorb
    x2   = omg*(us*k/omg)**2.0
    U    =  3.0
    Uref = 10.3
    x3   = -(U - Uref)/A
    print("x1: ", x1, " x2: ", x2, " x3: ", x3)
    return

def calc_x_GB(A, us):
    L    = 128.0
    k    = 2.0*np.pi/L
    omg  = np.sqrt(k*g)
    Uorb = A*omg
    c    = omg/k
    x1   = omg**2.0*Uorb
    x2   = omg*(us*k/omg)**2.0
    U    =  3.0
    Uref = 10.3
    x3   = -(U - Uref)/A
    print("x1: ", x1, " x2: ", x2, " x3: ", x3)
    return

def calc_x_GC(us, U):
    A    = 2.0
    L    = 128.0
    k    = 2.0*np.pi/L
    omg  = np.sqrt(k*g)
    Uorb = A*omg
    c    = omg/k
    x1   = omg**2.0*Uorb
    x2   = omg*(us*k/omg)**2.0
    Uref = 10.3
    x3   = -(U - Uref)/A
    print("x1: ", x1, " x2: ", x2, " x3: ", x3)
    return


""" ------------------------------------------------------- process data ------------------------------------------------------- """
Uref = 7.688

### group A
calc_x_GA(32.0, 0.02)
calc_x_GA(64.0, 0.08)
calc_x_GA(128.0, 0.13)
calc_x_GA(256.0, 0.19)

GA = {}
GA['Ug']    = np.array([3.000, 3.000, 3.000, 3.000])
GA['U10']   = np.array([2.960, 3.540, 3.810, 4.300])
GA['L']     = np.array([ 32.0,  64.0, 128.0, 256.0])
GA['k']     = 2*np.pi/GA['L']
GA['A']     = 0.1/GA['k']
GA['omg']   = np.sqrt(GA['k']*g)
GA['Uorb']  = GA['A']*GA['omg']
GA['us']    = np.array([  0.02,  0.08,  0.13,  0.19])
GA['ddr']   = np.array([   0.0,   0.0,   0.0,   0.0])*np.pi/180
GA['c']     = np.sqrt(g/GA['k'])
GA['x1']    = g*GA['k']*GA['Uorb']
GA['x2']    = np.sqrt(g*GA['k'])*(GA['us']/GA['c'])**2.0
GA['x3']    = -(GA['U10']*np.cos(GA['ddr'])-Uref)/GA['A']
# GA['x1'] = np.array([  1.362,  0.963,  0.681,  0.481])
# GA['x2'] = np.array([  1.111,  6.286,  5.868,  4.432])*1e-5
# GA['x3'] = np.array([ 10.407,  5.203,  2.602,  1.301])
GA['y']  = np.array([   -2.1,   -4.0,   -2.6,   -1.8])*1e-5
GA['j']  = np.array([  -10.1,   -5.7,   -3.1,   -1.6])*1e-5


### group B
calc_x_GB(1.0, 0.07)
calc_x_GB(2.0, 0.13)
calc_x_GB(4.0, 0.18)
calc_x_GB(8.0, 0.26)

GB = {}
GB['Ug']    = np.array([3.000, 3.000, 3.000, 3.000])
GB['U10']   = np.array([3.310, 3.810, 4.350, 5.730])
GB['L']     = np.array([128.0, 128.0, 128.0, 128.0])
GB['k']     = 2*np.pi/GB['L']
GB['A']     = np.array([  1.0,   2.0,   4.0,   8.0])
GB['omg']   = np.sqrt(GB['k']*g)
GB['Uorb']  = GB['A']*GB['omg']
GB['us']    = np.array([  0.07,  0.13,  0.18,  0.26])
GB['ddr']   = np.array([   0.0,   0.0,   0.0,   0.0])*np.pi/180
GB['c']     = np.sqrt(g/GB['k'])
GB['x1']    = g*GB['k']*GB['Uorb']
GB['x2']    = np.sqrt(g*GB['k'])*(GB['us']/GB['c'])**2.0
GB['x3']    = -(GB['U10']*np.cos(GB['ddr'])-Uref)/GB['A']
# GB['x1'] = np.array([0.334, 0.668,  1.337,  2.673])
# GB['x2'] = np.array([1.701, 5.868, 11.250, 23.473])*1e-5
# GB['x3'] = np.array([  5.3,  2.65,  1.325,  0.663])
GB['y']  = np.array([ -4.2,  -2.6,   -1.1,   -0.6])*1e-5
GB['j']  = np.array([ -6.3,  -3.1,   -1.6,   -0.8])*1e-5


### group C
calc_x_GC(0.13,  3.0)
calc_x_GC(0.07,  5.0)
calc_x_GC(0.24, 10.0)
calc_x_GC(0.24, -3.0)
calc_x_GC(0.34, -5.0)

GC = {}
GC['Ug']    = np.array([3.000, 5.000, 10.00,  3.00,  5.00])
GC['U10']   = np.array([3.810, 5.260, 7.410, 1.880, 2.430])
GC['L']     = np.array([128.0, 128.0, 128.0, 128.0, 128.0])
GC['k']     = 2*np.pi/GC['L']
GC['A']     = np.array([  2.0,   2.0,   2.0,   2.0,   2.0])
GC['omg']   = np.sqrt(GC['k']*g)
GC['Uorb']  = GC['A']*GC['omg']
GC['us']    = np.array([ 0.13,  0.07,  0.24,  0.24,  0.34])
GC['ddr']   = np.array([  0.0,   0.0,   0.0, 180.0, 180.0])*np.pi/180
GC['c']     = np.sqrt(g/GC['k'])
GC['x1']    = g*GC['k']*GC['Uorb']
GC['x2']    = np.sqrt(g*GC['k'])*(GC['us']/GC['c'])**2.0
GC['x3']    = -(GC['U10']*np.cos(GC['ddr'])-Uref)/GC['A']
# GC['x1'] = np.array([0.668, 0.668,  0.668,  0.668,  0.668])
# GC['x2'] = np.array([5.868, 1.701, 20.001, 20.001, 40.140])*1e-5
# GC['x3'] = np.array([ 3.65,  2.65,   0.15,   6.65,   7.65])
GC['y']  = np.array([ -2.6,  -1.2,   -0.2,   -4.7,   -9.8])*1e-5
GC['j']  = np.array([ -3.1,  -2.8,   -0.2,   -7.0,   -8.1])*1e-5



# ### group D
# GD = {}
# GD['Ug']    = np.array([2.960, 3.910, 4.300, 5.720, 4.160, 4.850])
# GD['U10']   = np.array([4.340, 4.410, 4.170, 3.800, 3.460, 3.370])
# GD['A']     = np.array([0.505, 0.515, 0.534, 0.827, 0.495, 0.784])
# GD['k']     = np.array([0.236, 0.271, 0.326, 0.282, 0.429, 0.295])
# GD['Uorb']  = np.array([1.155, 1.280, 1.443, 2.141, 1.566, 2.076])
# GD['us']    = np.array([0.027, 0.030, 0.028, 0.144, 0.173, 0.204])
# GD['ddr']   = np.array([  0.0,   0.0,   0.0,  10.0, 120.0, 125.0])*np.pi/180
# GD['c']     = np.sqrt(g/GD['k'])
# GD['x1']    = g*GD['k']*GD['Uorb']
# GD['x2']    = np.sqrt(g*GD['k'])*(GD['us']/GD['c'])**2.0
# GD['x3']    = -(GD['U10']*np.cos(GD['ddr'])-Uref)/GD['A']
# GD['y']     = np.array([ -6.59, -8.59, -6.6, -10.03, -8.29, -7.69])*1e-5



### bound
fe1 = -0.001
fe2 = -0.1
x = np.linspace(0.0, 3.0, 31)
y1 = 16.0 * s * fe1 * x / g
y2 = 16.0 * s * fe2 * x / g


""" -------------------------------------------------------- plotting ------------------------------------------------------- """
""" version 1 """
fig, axs = plt.subplots(1, 3, sharey=True)
fig.set_size_inches(15, 6)
fig.suptitle('')

### subplot0
axs[0].plot(GA['x1'], GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[0].plot(GB['x1'], GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[0].plot(GC['x1'], GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
axs[0].plot(GD['x1'], GD['y']*1e4, label='', linewidth=2.0, markersize=12, marker='d', markerfacecolor='none', mew=3.6, linestyle='', color='g')
# axs[0].plot(GA['x1'], GA['j']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
# axs[0].plot(GB['x1'], GB['j']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='r')
# axs[0].plot(GC['x1'], GC['j']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='b')
# axs[0].plot(x, y1*1e4, label='', linewidth=2.0, linestyle='--', color='k')
# axs[0].plot(x, y2*1e4, label='', linewidth=2.0, linestyle='--', color='k')
axs[0].set_xlabel(r"$\mathrm{\omega^2 u_{orb}}$", fontsize=20)
axs[0].set_ylabel(r'$\mathrm{\beta^d} \times 10^4$', fontsize=20)
axs[0].set_xlim(-0.5, 5.0)
axs[0].set_ylim(-1.2, 0.2)
axs[0].set_xticks(np.linspace(0.0,5.0,6))
axs[0].set_xticklabels(np.round(np.linspace(0.0,5.0,6),2), rotation=0)
axs[0].set_yticks(np.linspace(-1.2,0.2,8))
axs[0].set_yticklabels(np.round(np.linspace(-1.2,0.2,8),2), rotation=0)
axs[0].tick_params(axis='both', which='major', labelsize=20)
axs[0].grid()
axs[0].text(0.05, 0.03, 'a', color='k', fontsize=30, weight='bold', transform=axs[0].transAxes)

### subplot1
axs[1].plot(GA['x2']*1e5, GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[1].plot(GB['x2']*1e5, GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[1].plot(GC['x2']*1e5, GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
axs[1].plot(GD['x2']*1e5, GD['y']*1e4, label='', linewidth=2.0, markersize=12, marker='d', markerfacecolor='none', mew=3.6, linestyle='', color='g')
axs[1].set_xlabel(r"$\mathrm{\omega(u_*/c)^2} \times 10^5$", fontsize=20)
# axs[1].set_ylabel(r'$\mathrm{\beta^d}$', fontsize=20)
axs[1].set_xlim(-5.0, 50.0)
# axs[1].set_ylim(-2.0, 0.0)
axs[1].set_xticks(np.linspace(0.0,50.0,6))
axs[1].set_xticklabels(np.round(np.linspace(0.0,50.0,6),2), rotation=0)
# axs[1].set_yticks(np.linspace(-2.0,0.0,5))
# axs[1].set_yticklabels([])
axs[1].tick_params(axis='both', which='major', labelsize=20)
axs[1].grid()
axs[1].text(0.05, 0.03, 'b', color='k', fontsize=30, weight='bold', transform=axs[1].transAxes)

### subplot2
xx = np.linspace(-6.0, 30.0, 361)
yy = -0.1 * xx
axs[2].plot(GA['x3'], GA['y']*1e4, label='', linewidth=2.0, markersize=12, marker='o', markerfacecolor='none', mew=3.6, linestyle='', color='k')
axs[2].plot(GB['x3'], GB['y']*1e4, label='', linewidth=2.0, markersize=12, marker='^', markerfacecolor='none', mew=3.6, linestyle='', color='r')
axs[2].plot(GC['x3'], GC['y']*1e4, label='', linewidth=2.0, markersize=12, marker='s', markerfacecolor='none', mew=3.6, linestyle='', color='b')
axs[2].plot(GD['x3'], GD['y']*1e4, label='', linewidth=2.0, markersize=12, marker='d', markerfacecolor='none', mew=3.6, linestyle='', color='g')
axs[2].plot(xx, yy, label='', linewidth=2.0, linestyle='--', color='k')
axs[2].set_xlabel(r"$\mathrm{(U_{ref}-U_{10}\cos\Delta\overline{\Theta})/A}$", fontsize=20)
# axs[2].set_ylabel(r'$\mathrm{\beta^d}$', fontsize=20)
axs[2].set_xlim(-3.0,20.0)
# axs[2].set_ylim(-2.0, 0.0)
axs[2].set_xticks(np.linspace(-0.0,20.0,5))
axs[2].set_xticklabels(np.round(np.linspace(-0.0,20.0,5),2), rotation=0)
# axs[2].set_yticks(np.linspace(-2.0,0.0,5))
# axs[2].set_yticklabels([])
axs[2].tick_params(axis='both', which='major', labelsize=20)
axs[2].grid()
axs[2].text(0.05, 0.03, 'c', color='k', fontsize=30, weight='bold', transform=axs[2].transAxes)

### legend
legends = [Line2D([0], [0], color='k', linestyle='', marker='o', markerfacecolor='none', mew=3.6, label='GA'),
           Line2D([0], [0], color='r', linestyle='', marker='^', markerfacecolor='none', mew=3.6, label='GB'),
           Line2D([0], [0], color='b', linestyle='', marker='s', markerfacecolor='none', mew=3.6, label='GC'),
           Line2D([0], [0], color='g', linestyle='', marker='d', markerfacecolor='none', mew=3.6, label='GD')]
first_legend = axs[2].legend(handles=legends, loc="upper right", fontsize=20)

fig.tight_layout() # adjust the layout
# saveName = 'betad.jpg'
# saveDir = '/scratch/projects/paper2/fig'
# if not os.path.exists(saveDir):
#     os.makedirs(saveDir)
# plt.savefig(saveDir + '/' + saveName)
plt.show()
plt.close()


""" -------------------------------------------------------- plotting ------------------------------------------------------- """
xa = -(GA['U10']*np.cos(GA['ddr'])-Uref)/GA['A']
xb = -(GB['U10']*np.cos(GB['ddr'])-Uref)/GB['A']
xc = -(GC['U10']*np.cos(GC['ddr'])-Uref)/GC['A']
xd = -(GD['U10']*np.cos(GD['ddr'])-Uref)/GD['A']
x3 = np.hstack((xa,xb,xc,xd))

ya  = GA['y']
yb  = GB['y']
yc  = GC['y']
yd  = GD['y'][:4]
y3  = np.hstack((ya,yb,yc,yd))*1e4

def calc_y3(para, y):
    Uref, k = para
    xa = -(GA['U10']*np.cos(GA['ddr'])-Uref)/GA['A']
    xb = -(GB['U10']*np.cos(GB['ddr'])-Uref)/GB['A']
    xc = -(GC['U10']*np.cos(GC['ddr'])-Uref)/GC['A']
    xd = -(GD['U10'][:4]*np.cos(GD['ddr'][:4])-Uref)/GD['A'][:4]
    x  = np.hstack((xa,xb,xc,xd))
    return k*x - y

# Initial guess for Uref and k
initial_guess = [10.3, -0.1]

# Perform the least squares optimization
result = least_squares(calc_y3, initial_guess, args=(y3,))

# Extract the optimal parameters
Uref_opt, k_opt = result.x




