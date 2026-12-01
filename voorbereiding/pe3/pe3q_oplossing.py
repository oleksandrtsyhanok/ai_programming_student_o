import numpy as np
import osqp
from scipy.sparse import csc_matrix

def solve(P, q, A, l, u):
    prob = osqp.OSQP()
    prob.setup(P=csc_matrix(P), q=q, A=csc_matrix(A), l=l, u=u, verbose=False)
    result = prob.solve()
    if result.info.status in ("primal infeasible", "dual infeasible"):
        return None
    return result.x

A = np.array([
    [1,1,1],
    [1,0,0],
    [0,1,0],
    [0,0,1]
])
q = np.array([20, 25, 30])
P = np.array([
    [0.1, 0, 0],
    [0, 0.04, 0],
    [0, 0, 0.02]
])
l = np.array([0, 0, 0, 50])
u = np.array([600, 300, 200, 400])