import math
import sys
from scipy.integrate import quad
from scipy.optimize import brentq
import scipy

# Independent checks from analytical definitions; no human observations.
a = math.log(2)
models = {
    'H': lambda x: 1/(1+x),
    'L': lambda x: 1/(1+x*x),
    'E': lambda x: math.exp(-a*x),
    'G': lambda x: math.exp(-a*x*x),
}
for name, f in models.items():
    assert f(0) == 1 and abs(f(1)-.5) < 1e-14
    assert all(f(i/100) >= f((i+1)/100) for i in range(1000))
    print(name, 'values', ','.join(f'{f(x):.6f}' for x in [.1,.5,1,2,5,10]))
    h=1e-5
    deriv=(-3*f(0)+4*f(h)-f(2*h))/(2*h)
    expected={'H':-1,'L':0,'E':-a,'G':0}[name]
    assert abs(deriv-expected)<1e-8
    print(name, 'right slope', f'{deriv:.9f}')
for name, expected in [('L', math.pi/2), ('E',1/a), ('G',math.sqrt(math.pi)/(2*math.sqrt(a)))]:
    integral,err=quad(models[name],0,math.inf)
    assert abs(integral-expected)<1e-9
    print(name, 'integral',f'{integral:.9f}')
for m in [1,2,3]:
    for R in [10,100]:
        q=quad(lambda x:x**(m-1)/(1+x*x),0,R)[0]
        v=[math.atan(R),math.log1p(R*R)/2,R-math.atan(R)][m-1]
        assert abs(q-v)<1e-9
        print('L shell',m,R,f'{q:.9f}')
for x in [0,.5,1,2,5,10]:
    value=quad(lambda k:math.exp(-k)*math.cos(k*x),0,math.inf,epsabs=1e-10)[0]
    assert abs(value-models['L'](x))<1e-8
root=brentq(lambda x:models['L'](x)-models['E'](x),4,5)
print('L/E second positive crossing',f'{root:.9f}')
print('Python',sys.version.split()[0],'SciPy',scipy.__version__)
print('PASS: all checks; Fourier quadrature at six distances.')
