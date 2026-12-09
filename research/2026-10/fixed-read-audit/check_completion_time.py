"""Compare the uniform-support first-hitting distribution with direct words."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial


def coefficient(q,k,t,m):
    if m<k*t:return Q(0)
    degree=m-t
    poly=[Q(1)]+[Q(0)]*degree
    for high in [True]*(k-1)+[False]*(q-k):
        allowed=range(t,degree+1) if high else range(min(t,degree+1))
        poly=[sum((poly[d-j]/factorial(j) for j in allowed if j<=d), Q(0)) for d in range(degree+1)]
    return Q(comb(q-1,k-1)*factorial(m-1),factorial(t-1)*q**(m-1))*poly[-1]


if __name__=="__main__":
    checks=0
    for q in range(2,5):
        for k in range(2,q+1):
            for t in (2,3):
                horizon=8
                hits=Counter()
                for word in product(range(q),repeat=horizon):
                    counts=[0]*q
                    for step,cell in enumerate(word,1):
                        counts[cell]+=1
                        if sum(x>=t for x in counts)==k:
                            hits[step]+=1
                            break
                for m in range(1,horizon+1):
                    assert Q(hits[m],q**horizon)==coefficient(q,k,t,m)
                    checks+=1
    print(f"{checks} exact hitting-time probabilities passed.")
