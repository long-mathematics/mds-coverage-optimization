"""Check the binary subspace-lattice formula with exact probabilities."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def span(vectors):
    result={0}
    for x in vectors:
        result|={x^y for y in result}
    return frozenset(result)


def subspaces(k):
    planes={frozenset({0})}
    for x in range(1,2**k):
        planes|={span((*space,x)) for space in planes}
    return planes


def verify(k,blocks,counts):
    numerator=0
    for space in subspaces(k):
        codim=k-(len(space).bit_length()-1)
        if not codim:continue
        masses=[Q(sum(x in space for x in block),len(block)) for block in blocks]
        pgf=sum(prob*prod(p**n for p,n in zip(masses,ns)) for ns,prob in counts)
        numerator+=(-1)**(codim-1)*2**(codim*(codim-1)//2)*pgf
    direct=0
    for ns,prob in counts:
        samples=[block for block,n in zip(blocks,ns) for _ in range(n)]
        fails=sum(len(span(xs))!=2**k for xs in product(*samples))
        direct+=prob*Q(fails,prod(map(len,samples)))
    assert numerator==direct


if __name__=="__main__":
    checks=0
    for k in range(1,5):
        blocks=([0,1,(1<<k)-1],[1<<(k-1),1,1<<(k//2)])
        for n,m in product(range(4),repeat=2):
            verify(k,blocks,[((n,m),Q(1))])
            verify(k,blocks,[((n,m),Q(2,3)),((m,n),Q(1,3))])
            checks+=2
    print(f"{checks} exact spanning probabilities passed.")
