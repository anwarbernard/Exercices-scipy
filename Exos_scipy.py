# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 08:36:55 2026

@author: anwar
"""
import numpy as np
import scipy
from scipy import optimize
import sympy

# Exo 1
# def f1(x):
#     return x**3-10*x**2+5
# def df1(x):
#     return 3*x**2 - 20*x
# def d2f1(x):
#     return 6*x-20

def cherche(f,xmin,xmax,pas):
    listea = np.empty((0,2))
    x = np.arange(xmin,xmax,pas)
    i = 1
    while i > 0:
        trouve = np.argwhere(f(x[1:])*f(x[:-1])<0)
        if len(trouve) == 0:
            i = 0
        else:
            i = np.argwhere(f(x[1:])*f(x[:-1])<0)[0]
            intervalle = np.asarray([x[i],x[i+1]])
            intervalle = intervalle.flatten()
            intervalle = intervalle[np.newaxis,:]
            listea = np.concatenate((listea, intervalle))
            a = x[i+1]+pas
            x = np.arange(a,xmax,pas)
    return listea

# racines = cherche(f1,-100,100,0.5)
# racine_newton1 = [scipy.optimize.newton(f1,x,fprime=df1,fprime2=d2f1) for x in racines[:,0]]
# racine_newton2 = [scipy.optimize.newton(f1,x,fprime=df1) for x in racines[:,0]]
# racine_newton3 = [scipy.optimize.newton(f1,x) for x in racines[:,1]]
# print(racines)
# print(racine_newton1)
# print(racine_newton2)
# print(racine_newton3)

# Exo 2

# def f4(x):
#     return x**3-4*x**2-7*x+10
# def df4(x):
#     return 3*x**2-8*x-7
# def d2f4(x):
#     return 6*x-8
# rac4 = cherche(f4,-10,10,1e-6)
# racine4 = optimize.newton(func=f4,x0=rac4[1:,1],fprime=df4,tol=1e-12)
# rac4_n1 = [scipy.optimize.newton(f4,x) for x in rac4[1:,1]]
# rac4_n2 = [scipy.optimize.newton(f4,x,fprime=df4) for x in rac4[1:,1]]
# rac4_n3 = [scipy.optimize.newton(f4,x,fprime=df4,fprime2=d2f4) for x in rac4[1:,1]]
# print(racine4,rac4_n1,rac4_n2,rac4_n3)

# Exo 3
# x_s,a_s,b_s,c_s = sympy.symbols('x,a,b,c')
# f_s = a_s*sympy.sin(sympy.exp(b_s*x_s))/(x_s**2+c_s)
# u_s = a_s*sympy.sin(sympy.exp(b_s*x_s))
# du_s = sympy.diff(u_s,x_s)
# v_s = (x_s**2+c_s)
# dv_s = sympy.diff(v_s,x_s)
# df_s = (du_s*v_s-u_s*dv_s)/v_s**2

# f5_222 = sympy.lambdify(x_s,f_s.subs({a_s:2,b_s:2,c_s:2}))
# df5_222 = sympy.lambdify(x_s,df_s.subs({a_s:2,b_s:2,c_s:2}))
# rac5_n1 = scipy.optimize.newton(f5_222,0.5)
# rac5_n2 = scipy.optimize.newton(f5_222, 0.5,fprime=df5_222)
# print(rac5_n1,rac5_n2)

# Exo 4
# def f7(y,x):
#     return y
# def borne_y7(x):
#     return [x**2-6*x+3,11-x**2]
# print(borne_y7(4))
# I7 =  scipy.integrate.nquad(f7,[borne_y7,[-1,4]]) 
# print(I7)  

import sympy as sp

x, y = sp.symbols('x y')

expr = y
res = sp.integrate(expr, (y, x**2-6*x+3, 11-x**2))

print(res)

