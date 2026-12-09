import itertools, math, unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'scripts'))
from mds_allocation import phi, poissonized_success, active_uniform_candidates

def fixed_read_success(p, m, k, t):
    n=len(p)
    val=0.0
    for seq in itertools.product(range(n),repeat=m):
        cnt=[seq.count(i) for i in range(n)]
        if sum(x>=t for x in cnt)>=k:
            val+=math.prod(p[i] for i in seq)
    return val

class TestProbabilityIdentities(unittest.TestCase):
    def test_poisson_binomial_enumeration(self):
        for xs in [[0,0,0],[.4,1.1,3.7],[2.0,1.0,4.5,0.0]]:
            for t in (1,2,3):
                ps=[phi(t,x) for x in xs]
                for k in range(len(xs)+1):
                    direct=sum(math.prod(ps[i] if b[i] else 1-ps[i] for i in range(len(xs))) for b in itertools.product((0,1),repeat=len(xs)) if sum(b)>=k)
                    self.assertAlmostEqual(direct,poissonized_success(xs,k,t),places=12)
    def test_active_uniform_binomial(self):
        for q,val in active_uniform_candidates(7,4,2,9.1):
            p=phi(2,9.1/q)
            expected=sum(math.comb(q,j)*p**j*(1-p)**(q-j) for j in range(4,q+1))
            self.assertAlmostEqual(val,expected,places=12)
    def test_fixed_read_is_not_poissonized(self):
        p=[.2,.3,.5]
        exact=fixed_read_success(p,2,2,1)
        self.assertAlmostEqual(exact,1-sum(x*x for x in p))
        self.assertNotAlmostEqual(exact,poissonized_success([2*x for x in p],2,1))

if __name__ == '__main__': unittest.main()
