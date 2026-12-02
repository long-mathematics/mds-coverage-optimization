"""Exact nested-support certificates for all catalogue sizes through ten reads."""
from functools import lru_cache

from fixed_read_recovery import uniform_probability


def verify(m, t):
    cutoff = m
    targets = range(2, m//t+1)
    benchmark = {}
    for k in targets:
        values = [uniform_probability(q,m,k,t) for q in range(1,cutoff+1)]
        best = max(values)
        winner = values.index(best)+1
        assert values.count(best) == 1 and winner < cutoff
        for cap in range(1,cutoff+1):
            best_at_cap = max(values[:cap])
            benchmark[k,cap] = best_at_cap
            if cap >= k:
                assert values[:cap].count(best_at_cap) == 1
                assert values[min(cap,winner)-1] == best_at_cap

    @lru_cache(None)
    def transitions(state, support):
        # The final bucket counts recovered types. Zero support is the
        # reciprocal endpoint zero, where the next label is always new.
        new_type = list(state)
        new_type[0] += 1
        if support == 0:
            return [(tuple(new_type),1)]
        choices = []
        unseen = support - sum(state)
        if unseen:
            choices.append((tuple(new_type),unseen))
        for j, count in enumerate(state):
            if count:
                following = list(state)
                if j < t-1:
                    following[j] -= 1
                    following[j+1] += 1
                choices.append((tuple(following),count))
        return choices

    def check_prefix(length, minimum, in_tail, counts, denominator):
        if length == m:
            cap = cutoff if in_tail else minimum
            histogram = [0]*(m//t+1)
            for state, weight in counts.items():
                histogram[state[-1]] += weight
            assert sum(histogram) == denominator
            successful = 0
            for k in reversed(targets):
                successful += histogram[k]
                bound = benchmark[k,cap]
                assert successful*bound.denominator <= denominator*bound.numerator
            return 1

        choices = [cutoff,0] if in_tail else [*range(minimum,cutoff+1),0]
        leaves = 0
        for support in choices:
            updated = {}
            for state, weight in counts.items():
                for following, multiplicity in transitions(state,support):
                    updated[following] = updated.get(following,0)+weight*multiplicity
            leaves += check_prefix(length+1, support, in_tail or support in (0,cutoff),
                                   updated, denominator*(support or 1))
        return leaves

    corners = check_prefix(0,1,False,{(0,)*t:1},1)
    assert corners == [99,382,1486,5812,22819,89846,354522][m-4]
    return corners


if __name__ == "__main__":
    for reads in range(4,11):
        for quota in range(2,reads//2+1):
            print(f"m={reads}, t={quota}: {verify(reads,quota)} exact corners")
