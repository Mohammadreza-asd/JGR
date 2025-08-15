import datetime
import numpy as np
from pyproj import Proj, transform
from scipy.interpolate import interp1d

def matdatenum_to_pydatenum(matdatenum):
    """
    Convert Matlab datenum into Python datenum.
    param datenum: Date in Matlab datenum format
    return:        Date in python datenum format
    """
    days = matdatenum % 1
    hours = days % 1 * 24
    minutes = hours % 1 * 60
    seconds = minutes % 1 * 60
    datetime_ = datetime.datetime.fromordinal(int(matdatenum)) \
              + datetime.timedelta(days=int(days)) \
              + datetime.timedelta(hours=int(hours)) \
              + datetime.timedelta(minutes=int(minutes)) \
              + datetime.timedelta(seconds=round(seconds)) \
              - datetime.timedelta(days=366)
    return datetime_.timestamp()

def hms2std(h,m,s):
    return h+m/60+s/3600

def cts2lonlat(x,y):
    # reference coordinate system of PALM simulation
    #proj_palm = "EPSG:32633"
    proj_palm = "EPSG:32633"
    # projection lon-lat
    proj_wgs84 = 'EPSG:4326'
    
    inproj = Proj('+init='+proj_palm)
    lonlatproj = Proj('+init='+proj_wgs84)
    return transform(inproj, lonlatproj, x, y)

def lonlat2cts(lon,lat):
    # reference coordinate system of PALM simulation
    proj_palm = "EPSG:32633"
    # projection lon-lat
    proj_wgs84 = 'EPSG:4326'
    
    inproj = Proj('+init='+proj_palm)
    lonlatproj = Proj('+init='+proj_wgs84)
    return transform(lonlatproj, inproj, lon, lat)

def calc_uv(u,v):
    wm = np.power(np.power(u,2.0) + np.power(v,2.0), 0.5)
    wd = (270 - np.arctan2(v, u + 1e-6) * 180/np.pi) % 360
    return wm, wd

def uv2mgdr(u,v):
    mg    = np.power(np.power(u,2.0) + np.power(v,2.0), 0.5)
    dr    = np.arctan2(v, u + 1e-6)
    drgeo = (270 - dr * 180/np.pi) % 360
    return mg, dr, drgeo


def calc_zSeq(nz, dz, dz_stretch_level, dz_stretch_factor, dz_max):
    """
    Calculate the z-coordinates for PALM based on config in INPUT folder
    return: z-coordinates
    """    
    zSeq = np.zeros(nz+2)
    zwSeq = np.zeros(nz+2)
    dzs = dz
    zSeq[0] = 0
    zwSeq[0] = 0
    zSeq[1] = dzs/2.0
    for zInd in range(1,nz+1):
        zSeq[zInd+1] = zSeq[zInd] + dzs
        zwSeq[zInd]  = zSeq[zInd] + dzs/2.0 
        dzso = dzs
        if zSeq[zInd+1] + dzs >= dz_stretch_level:
            dzs = min(dzs * dz_stretch_factor, dz_max)
    zwSeq[nz+1] = zSeq[nz+1] + dzs/2.0
    return zSeq, zwSeq

def calc_zz(H,eta,ZZ):
    K, I = ZZ.shape
    zz = np.zeros((K,I))
    for k in range(K):
        zz[k,:] = ZZ[k,:]*(H-eta) + eta
    return zz

def window_weight(seq, method_='bell'):
    seqNum = seq.size
    ww = np.ones(seqNum)
    if method_ == 'bell':
        for i in range(seqNum):
            if i <= 0.1*seqNum:
                ww[i] = np.power(np.sin(5*np.pi*i / seqNum),2)
            elif i >= 0.9*seqNum:
                ww[i] = np.power(np.sin(5*np.pi*i / seqNum),2)
            else:
                ww[i] = 1.0
        return seq * ww
    else:
        print('error: wrong method')
        
def dr_shf(wd):
    tmp = np.copy(wd)
    tmp[np.where(tmp>180)] = tmp[np.where(tmp>180)] - 360.0
    return tmp

def nan_interp1d(data):
    bad_indexes = np.isnan(data)
    good_indexes = np.logical_not(bad_indexes)
    good_data = data[good_indexes]
    interpolated = np.interp(bad_indexes.nonzero()[0], good_indexes.nonzero()[0], good_data)
    data[bad_indexes] = interpolated
    return data

def phase_av(tInds,t,u,T):
    """
    u is multi dimension array, d1 is t
    """
    u_pav = np.zeros((tInds.size,)+u.shape[1:])
    for tInd in range(tInds.size):
        td0 = -np.round((t[tInd]-t[0])/T)
        td1 =  np.round((t[-1]-t[tInd])/T)
        tseq = np.arange(td0,td1+1)*T + t[tInd]
        f = interp1d(t, u, axis=0, kind='linear', fill_value='extrapolate')
        u_pav[tInd] = np.mean(f(tseq), axis=0)
    return u_pav

def find_nearest(val, arr):
    ind = np.argmin(np.abs(arr - val))
    return ind, arr[ind]

def wspc_dnl(omg, U10=3.0, cp=3.6):
    g     = 9.81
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
    g     = 9.81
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

def dspc_cos2(ddr, obs):
    """
    Parameters
    ----------
    ddr : numpy array
        Direction sequence
    obs : bool
        if true, dspc_cos2 = 1, but integration over (0,2pi) is not 1. This way makes sure that
        the wave spectrum at ddr=0 direction matchs exactly the measured wave spectrum at a certain direction;
        if false, it becomes a normal directional spectrum with integration over (0,2pi) is 1.
    """
    if obs:
        return np.cos(ddr/2.0)**2.0
    else:
        return 1.0/np.pi * np.cos(ddr/2.0)**2.0


def trs_M_2d(vecx,vecy,org,alpha):
    """
    transformation of coordinates
    M: 2d array with n rows 2 columns
    org: coordinates of the new origin
    alpha: horizontal rotation degree in anticlockwise direction
    """
    M = np.vstack((vecx,vecy)).T
    Mtrs = np.array([[np.cos(alpha), -np.sin(alpha)], [np.sin(alpha), np.cos(alpha)]])
    M_ = np.zeros(np.shape(M))
    M_[:,0] = M[:,0] - org[0]
    M_[:,1] = M[:,1] - org[1]
    M_ = np.dot(M_,Mtrs)
    return M_[:,0], M_[:,1]
    
def zitp_vec(z,u,v,zvec):
    fx  = interp1d(zvec, u, kind='cubic', fill_value='extrapolate', axis=0)
    u10 = fx(z)
    fy  = interp1d(zvec, v, kind='cubic', fill_value='extrapolate', axis=0)
    v10 = fy(z)
    mg10, dr10, dr10geo = uv2mgdr(u10, v10)
    return mg10, dr10, dr10geo