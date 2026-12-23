"""Fast tests of the exact verifier, including rules it must reject.
Run `python3 -m pytest` from the repository root. The other verifiers take a minute or two
each and are run directly (see README)."""
import os, sys
from fractions import Fraction as Fr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import sympy as sp
import verify_jc4 as v

GOOD = (Fr(1, 3), Fr(2, 9), Fr(1, 18), Fr(1, 18))


def test_published_rule_is_verified():
    assert v.check(GOOD, verbose=False)


def test_rule_equal_to_mp_is_rejected():
    # no strict gain anywhere
    assert not v.check((Fr(0),) * 4, verbose=False)


def test_rule_that_loses_somewhere_is_rejected():
    assert not v.check((-GOOD[0],) + GOOD[1:], verbose=False)


def test_bernstein_bounds():
    x = v.TH[0]
    assert v.bern(sp.expand((1 - x) * x)) == (0, Fr(1, 2))
    assert v.bern(sp.expand(x - sp.Rational(1, 2)))[0] == Fr(-1, 2)
