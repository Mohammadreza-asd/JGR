import numpy as np
from scipy import stats
from scipy.optimize import leastsq

def get_coor_M(xSeq, ySeq, zSeq):
    """
    Construct a 2d array of coordinates, with 3 columns being x,y,z respectively
    xSeq: 1d array of x-coor
    ySeq: 1d array of y-coor
    zSeq: 1d array of z-coor
    """
    y_M, z_M, x_M = np.meshgrid(ySeq, zSeq, xSeq)
    pN = x_M.size
    coor_M = np.hstack((x_M.reshape((pN,1)),y_M.reshape((pN,1)),z_M.reshape((pN,1))))
    return coor_M

def get_velo_M(u_M, v_M, w_M):
    """
    Construct a 2d array of velocity, with 3 columns being u,v,w respectively
    u_M: 1d array of x-coor
    v_M: 1d array of y-coor
    w_M: 1d array of z-coor
    """
    pN = u_M.size
    velo_M = np.hstack((u_M.reshape((pN,1)),v_M.reshape((pN,1)),w_M.reshape((pN,1))))
    return velo_M

def trs_M(M,org,alpha):
    """
    transformation of coordinates
    M: 2d array with n rows 3 columns
    org: coordinates of the new origin
    alpha: horizontal rotation degree in anticlockwise direction
    """
    Mtrs = np.array([[np.cos(alpha), -np.sin(alpha), 0], [np.sin(alpha), np.cos(alpha), 0], [0, 0, 1]])
    M_ = np.zeros(np.shape(M))
    M_[:,0] = M[:,0] - org[0]
    M_[:,1] = M[:,1] - org[1]
    M_[:,2] = M[:,2] - org[2]
    M_ = np.dot(M_,Mtrs)
    return M_

def func_gs(p,x):
    '''
    gaussian function
    p: parameter, a tuple (mu,sigma)
    '''
    return stats.norm(p[0],p[1]).pdf(x)

def fit_gs(p0,x,y):
    '''
    fitting by gaussian curve
    p0: initial parameters for gaussian function, a tuple (mu0, sigma0)
    x: sample array x
    y: sample array y
    '''
    def error(p,x,y):
        return func_gs(p,x) - y
    # normalization
    delta = (max(x) - min(x)) / (np.shape(x)[0] - 1)
    S = sum(y)*delta - 0.5*(y[np.where(x==min(x))] + y[np.where(x==max(x))])
    y = y / S
    para = leastsq(error,p0,args=(x,y))[0]
    y_fit = func_gs(para, x) * S
    return para, y_fit


