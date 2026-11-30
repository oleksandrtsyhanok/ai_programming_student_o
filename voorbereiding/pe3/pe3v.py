import numpy as np
import osqp
from scipy.sparse import csc_matrix


def solve(P, q, A, l, u):
    prob = osqp.OSQP()
    prob.setup(P=csc_matrix(P), q=q, A=csc_matrix(A), l=l, u=u, verbose=False)
    # prob.settings.eps_abs = 1e-8
    # prob.settings.eps_rel = 1e-8
    # prob.settings.polishing = True
    # prob.settings.max_iter = 10000
    res = prob.solve()
    if res.info.status in ("primal infeasible", "dual infeasible"):
        return None
    return res.x


P = np.zeros((2, 2))
print(P)
q = -np.array([150, 200])
A = np.array([[2, 1], [1, 2]])
l = np.array([-np.inf, -np.inf])
u = np.array([120, 80])

phones, tablets = solve(P, q, A, l, u)
# phones, tablets =
