"""Independent exact computations for PC-1678. Requires Python 3 and SymPy."""
from sympy import Matrix, eye, symbols, simplify, expand, diff, sqrt, diag, LeviCivita, sinh, cosh


def check(name, expressions):
    for expression in expressions:
        if simplify(expression) != 0:
            raise AssertionError((name, expression))
    print(name, 'OK')


# At a point choose an h-orthonormal basis along the shift, with p arbitrary.
N, b = symbols('N b', real=True)
p = Matrix(symbols('p1:4'))
shift = Matrix([b, 0, 0])
g = diag(-N**2 + b**2, 1, 1, 1)
g[0, 1] = g[1, 0] = b
frame = p.T.col_join(eye(3))
H = frame.T * g * frame
W2 = (1 + shift.dot(p))**2 - N**2 * p.dot(p)
# The adjugate tests sqrt(det H) times the tangential projection of K.
numerator = shift * (1 + shift.dot(p)) - N**2 * p
check('graph volume and Killing current',
      [H.det() - W2, *(H.adjugate() * frame.T * g[:, 0] - numerator),
       *(diff(W2, v) / 2 - m for v, m in zip(p, numerator))])
q = Matrix(symbols('q1:4'))
u = symbols('u')
line = W2.subs(dict(zip(p, p + u*q)))
hessian = (diff(line, u, 2)*line/2 - diff(line, u)**2/4).subs(u, 0)
tilted = (1 + shift.dot(p))*q - shift.dot(q)*p
check('directional second variation multiplied by W cubed',
      [expand(hessian + N**2 * tilted.dot(tilted) - N**4 * p.cross(q).dot(p.cross(q)))])

# An orthonormal angular frame with k in its first direction loses no generality.
r, C, G, k, d, x, kap = symbols('r C G k d x kap', positive=True)
near = Matrix([[r**2*(k**2-G*C**2), G, k*r, 0],
               [G, 0, 0, 0], [k*r, 0, 1, 0], [0, 0, 0, 1]])
change = diag(1, r, 1, 1)
change[0, 1] = 1/(C**2*r)
cyl = change.T * near * change
spatial = cyl[1:, 1:]
beta = spatial.inv()*cyl[1:, 0]
lapse2 = (beta.T * spatial * beta)[0] - cyl[0, 0]
check('throat coordinates, lapse, shift and inverse radial coefficient',
      [*beta[:1], beta[1]-k*r, beta[2], lapse2-C**2*r**2*G,
       spatial.inv()[0, 0]-C**2/G, spatial.det()-G/C**2])
a = C**4 * d**2 * r**(2-2*d)
# Upper barrier r^-d at a throat. The normalized leading divergence is 2-d.
J = C**4 * d * r**(2-d) / sqrt(1-a)
check('throat barrier divergence', [
    r*diff(J, r)/J - (2-d) - (1-d)*a/(1-a)])

t, dx, dt = symbols('t dx dt', real=True)
T = x*sinh(kap*t)
X = x*cosh(kap*t)
dT = T.diff(x)*dx + T.diff(t)*dt
dX = X.diff(x)*dx + X.diff(t)*dt
du = kap*x*dx
dv = dt + dx/(kap*x)
radial = kap*x**2/2
check('ordinary horizon extension',
      [dX**2 - dT**2 - 2*du*dv + 2*kap*radial*dv**2,
       2*radial*dv - (X-T)*(dX+dT)])
a = kap**2*d**2*x**(2*d)
J = -kap**2*d*x**(1+d)/sqrt(1-a)
check('ordinary horizon lower barrier divergence',
      [x*diff(J, x)/J - (1+d) - d*a/(1-a)])
R, A = symbols('R A', positive=True)
f = A*(1/R+R**(-1-d))
Q = -R**2*diff(f, R)
check('Euclidean lower barrier and radial flux',
      [diff(Q, R)/R**2 + A*d*(1+d)*R**(-3-d), Q-A-A*(1+d)*R**(-d)])

# Convention F(i,n)=E_i, (*F)(i,n)=B_i with positive volume (n,e1,e2,e3).
E = Matrix(symbols('E1:4'))
B = Matrix(symbols('B1:4'))
Z = Matrix(symbols('Z1:4'))
L = symbols('L')
F = Matrix([[0, -E[0], -E[1], -E[2]],
            [E[0], 0, -B[2], B[1]], [E[1], B[2], 0, -B[0]], [E[2], -B[1], B[0], 0]])
eta = diag(-1, 1, 1, 1)
up = eta*F*eta
star = Matrix(4, 4, lambda i,j: sum(LeviCivita(i,j,h,l)*up[h,l]
                                     for h in range(4) for l in range(4))/2)
K = Matrix([L, *Z])
gradient = (star*K)[1:, :]
electromagnetic_momentum = (F*eta*F.T)[1:, 0]
check('oriented electromagnetic momentum and magnetic potential',
      [*(star[1:, 0]-B), *(electromagnetic_momentum-E.cross(B)),
       *(gradient-L*B-Z.cross(E)), gradient.dot(B)-L*B.dot(B)-Z.dot(E.cross(B))])

# Degenerate Gaussian null metric. Keep arbitrary radial jets and use angular
# normal coordinates at the evaluation point. The angular second jets are
# retained, so the two-dimensional curvature terms need not vanish.
v, y1, y2, H0 = symbols('v y1 y2 H0')
coords = (v, u, y1, y2)
origin = {c: 0 for c in coords}
horizon = Matrix([[u**2*H0, 1, 0, 0], [1, 0, 0, 0],
                  [0, 0, 1, 0], [0, 0, 0, 1]])
X1, X2 = symbols('X1 X2')
gradient_X = Matrix(2, 2, symbols('dX0:4'))
for i, X0 in enumerate([X1, X2]):
    one_form = X0 + (gradient_X*Matrix([y1, y2]))[i] + u*symbols(f'Xu{i}')
    horizon[0, i+2] = horizon[i+2, 0] = u*one_form
    radial_jets = [u, u**2, u*y1, u*y2, y1**2, y2**2, y1*y2]
    for j in range(i, 2):
        horizon[i+2, j+2] += sum(m*symbols(f'g{i}{j}_{a}') for a,m in enumerate(radial_jets))
        horizon[j+2, i+2] = horizon[i+2, j+2]


def ricci_at_origin(metric, variables):
    """Evaluate the Christoffel formula and its first derivatives at one point."""
    indices = range(len(variables))
    inverse = metric.subs(origin).inv()
    first = [metric.diff(t).subs(origin) for t in variables]
    second = [[metric.diff(s, t).subs(origin) for s in variables] for t in variables]
    inverse_first = [-inverse * D * inverse for D in first]

    def lowered(derivatives, i, j):
        return Matrix([(derivatives[i][j,k] + derivatives[j][i,k] - derivatives[k][i,j])/2
                       for k in indices])

    symbols_at_point = [[inverse*lowered(first,i,j) for j in indices] for i in indices]
    def derivative(k, i, j, a):
        return (inverse_first[a]*lowered(first,i,j) + inverse*lowered(second[a],i,j))[k]

    def component(i, j):
        linear = sum(derivative(k,i,j,k) - derivative(k,i,k,j) for k in indices)
        quadratic = sum(symbols_at_point[i][j][k]*symbols_at_point[k][a][a]
                        - symbols_at_point[i][a][k]*symbols_at_point[j][k][a]
                        for k in indices for a in indices)
        return linear + quadratic
    return Matrix(len(indices), len(indices), component)


ricci = ricci_at_origin(horizon, coords)
ricci_cut = ricci_at_origin(horizon[2:, 2:], coords[2:])
one_form = Matrix([X1, X2])
check('Gaussian null Ricci equations at a degenerate cut',
      [*(ricci[2:, 2:]-ricci_cut-(gradient_X+gradient_X.T)/2+one_form*one_form.T/2),
       ricci[0,1]-H0 + one_form.dot(one_form)/2-gradient_X.trace()/2])
psi, D, a1, a2, p1, p2 = symbols('psi D a1 a2 p1 p2')
field = Matrix([[0,psi,u*a1,u*a2],[-psi,0,p1,p2],[-u*a1,-p1,0,D],[-u*a2,-p2,-D,0]])
inverse = horizon.subs(origin).inv()
inverse_u = -inverse * horizon.diff(u).subs(origin) * inverse
field_up_u = ((inverse_u*field*inverse + inverse*field.diff(u)*inverse
               + inverse*field*inverse_u).subs(origin))
stress = (field*inverse*field.T).subs(origin)
stress = 2*stress - inverse* (stress*inverse).trace()/2
magnetic = field[2:, 2:]
check('Gaussian null electromagnetic equations at a degenerate cut',
      [*(field_up_u[1, 2:].T-Matrix([a1,a2])+psi*one_form-magnetic*one_form),
       *(stress[2:, 2:] - (psi**2+D**2)*eye(2)), stress[0,1]+psi**2+D**2,
       *(stress[1,2:].T-2*(psi*eye(2)+magnetic)*Matrix([p1,p2]))])
