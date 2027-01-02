"""Tests on made-up wheels: python -m pytest tests -q"""

import itertools
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "generation")]

from balance import EmotionWheel, Scorer, decoders, interval, parse_answer  # noqa: E402
from balance.answers import CandidateSets, expected_pr  # noqa: E402
from balance.metric import f_score  # noqa: E402

WORDS = ["joy", "glad", "sad", "gloomy", "angry", "furious", "scared", "anxious", "calm", "proud"]


@pytest.fixture(scope="module")
def wheel(tmp_path_factory):
    rng, maps = np.random.default_rng(0), {}
    for w in range(1, 6):
        groups = {x: "g" + str(rng.integers(4)) for x in WORDS if rng.random() < 0.9}
        maps[f"wheel{w}"] = dict(level1=groups, level2={x: g + x[0] for x, g in groups.items()})
    path = tmp_path_factory.mktemp("wheel") / "mapping.npz"
    np.savez(
        path,
        format_mapping=np.array({x: [x] for x in WORDS}, dtype=object),
        raw_mapping=np.array({x: [x] for x in WORDS}, dtype=object),
        wheel_map_whole=np.array(maps, dtype=object),
    )
    return EmotionWheel(path)


def draw(rng, clips, low=1):
    """16 answers per clip; every clip has its own distribution over the words."""
    out = []
    for _ in range(clips):
        p = rng.dirichlet([0.3] * len(WORDS)) + 1e-3
        out.append(
            [list(rng.choice(WORDS, rng.integers(low, 5), replace=False, p=p / p.sum())) for _ in range(16)]
        )
    return out


def groups(words, wheel, w):
    return {wheel.groups(x)[w] for x in words} - {None}


def direct_ew_f(predictions, references, wheel):
    """EW-F written out from Equation 1, with sets."""
    values = []
    for w in range(5):
        P, R = [], []
        for y, ref in zip(predictions, references):
            a, b = groups(y, wheel, w), groups(ref, wheel, w)
            if b:
                P.append(len(a & b) / len(a) if a else 0)
                R.append(len(a & b) / len(b))
        p, r = np.mean(P), np.mean(R)
        values.append(2 * p * r / (p + r) if p + r else 0)
    return 100 * np.mean(values)


def test_metric_matches_its_definition(wheel):
    rng = np.random.default_rng(1)
    for _ in range(20):
        references, predictions = [s[0] for s in draw(rng, 12)], [s[0] for s in draw(rng, 12, low=0)]
        assert Scorer(references, wheel).score(predictions) == pytest.approx(
            direct_ew_f(predictions, references, wheel)
        )


def test_balance_is_the_best_set_under_its_objective(wheel):
    for S in draw(np.random.default_rng(2), 15):

        def value(y):
            p, r = expected_pr(np.array([wheel.masks(y)]), S, wheel)
            return p.sum() + r.sum()

        known = sorted({x for a in S for x in a if wheel.known(x)})
        best = max(value(c) for k in range(1, 7) for c in itertools.combinations(known, k))
        assert value(decoders.balance(S, wheel)) == pytest.approx(best)


def test_shared_rate_optimum_is_certified(wheel):
    """Proposition 1 and Appendix A.1.4: the fixed point attains the upper bound of J."""
    S = draw(np.random.default_rng(3), 40)
    _, best, bound, _ = decoders.shared_rate_optimum(S, wheel)
    assert bound - 0.05 <= best <= bound + 1e-9
    equal = decoders.label_free_objective([decoders.balance(s, wheel) for s in S], S, wheel)
    assert equal <= best + 1e-9


def test_equal_weight_bound():
    """Appendix A.1.3: F' - F <= (p' + r' - p - r) / 2 + (p - r)^2 / (2 (p + r)) for any two predictions."""
    p, r, p2, r2 = np.random.default_rng(4).uniform(0.01, 1, (4, 100000))
    assert np.all(
        f_score(p2, r2) - f_score(p, r) <= ((p2 + r2) - (p + r)) / 2 + (p - r) ** 2 / (2 * (p + r)) + 1e-12
    )


@pytest.mark.parametrize("c, d", [(1.5, 1.0), (1.0, 2.0), (1.5, 2.0), (3.0, 4.0)])
def test_fixed_rate_guarantee(c, d):
    """Proposition 2: among fixed rates, lambda = 1 has the largest worst-case lower bound, with the stated value."""
    s, kappa = np.meshgrid(np.geomspace(1 / d, d, 61), np.geomspace(1 / c, c, 61))

    def worst(rate):
        return (kappa * (1 + np.sqrt(s * rate)) ** 2 / ((rate + kappa) * (1 + s * kappa))).min()

    assert worst(1.0) == pytest.approx(c * (1 + np.sqrt(d)) ** 2 / ((1 + c) * (1 + c * d)))
    assert all(worst(rate) < worst(1.0) for rate in np.geomspace(0.2, 5, 40))


def test_sets_and_limits(wheel):
    for S in draw(np.random.default_rng(5), 10):
        for y in (decoders.balance(S, wheel, 4.0), decoders.clip_f(S, wheel, 3.0)):
            assert 1 <= len(y) <= 6 and len(set(y)) == len(y)
        assert decoders.mbr(S, wheel) in S
        assert len(CandidateSets(S, wheel).words) <= 12


def test_parsing():
    from prompts import label_list, own_turn, usc_choice

    assert parse_answer("Happy, 2. sad, happy\nmore text") == ["happy", "sad"]
    assert parse_answer(None) == [] and parse_answer("") == []
    assert label_list("Output: [happy, 'sad']") == "happy, sad" and label_list("[]") == ""
    assert own_turn("He is happy.\nHuman: next question") == "He is happy."
    assert usc_choice("The most consistent response is Response 7.") == 7 and usc_choice("none") == 0


def test_interval():
    low, high = interval(np.arange(1001.0))
    assert (low, high) == (25.0, 975.0)
