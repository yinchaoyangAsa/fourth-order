import numpy as np
def Euler(f, t0, y0, h, n_steps ):
    t = np.linspace(t0, t0 + n_steps * h, n_steps + 1)
    y = np.zeros(n_steps + 1)
    y[0] = y0
    for i in range (n_steps):
        y[i+1] = y[i] + h * f(t[i],y[i])
    return t,y

def improved_Euler(f, t0, y0, h, n_steps):
    t = np.linspace(t0, t0 + n_steps * h, n_steps + 1)
    y = np.zeros(n_steps + 1)
    y[0] = y0
    for i in range (n_steps):
        y[i+1] = y[i] + h/2 *( f(t[i],y[i]) + f( t[i] + h,y[i] + h * f(t[i],y[i])) )
    return t,y

def RK4(f, t0, y0, h, n_steps):
    t = np.linspace(t0, t0 + n_steps * h,n_steps + 1)
    y = np.zeros(n_steps + 1)
    y[0] = y0
    for i in range(n_steps):
        k1 = f(t[i],y[i])
        k2 = f(t[i] + h/2 , y[i] + h/2 * k1)
        k3 = f(t[i] + h/2 , y[i] + h/2 * k2)
        k4 = f(t[i] + h , y[i] + h * k3)
        y[i+1] = y[i] + h/6 * (k1 + 2*k2 + 2*k3 + k4)
    return t,y