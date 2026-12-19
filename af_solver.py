"""순수 Python 3 표준 라이브러리 기반 Dung 추상 논증(AF) 솔버.

본문 13장 동반 실습 코드:
conflict_free, defends, admissible, F(S), grounded, complete,
complete_backtracking, preferred, stable 확장과 DC/DS(경신적/회의적 수용) 판정을 제공한다.
"""

from itertools import combinations
from typing import Dict, FrozenSet, Iterable, List, Optional, Set, Tuple

ArgSet = FrozenSet[str]
Attacks = Set[Tuple[str, str]]


def _powerset(items: Iterable[str]) -> List[ArgSet]:
    seq = sorted(items)
    result: List[ArgSet] = []
    for r in range(len(seq) + 1):
        for combo in combinations(seq, r):
            result.append(frozenset(combo))
    return result


def conflict_free(subset: ArgSet, attacks: Attacks) -> bool:
    """subset 내부에 공격 쌍 (x, y)가 없으면 True."""
    return all((x, y) not in attacks for x in subset for y in subset)


def defends(subset: ArgSet, arg: str, attacks: Attacks) -> bool:
    """arg를 공격하는 모든 공격자 b에 대해 subset이 b를 공격하면 True."""
    attackers = [b for (b, target) in attacks if target == arg]
    return all(any((s, b) in attacks for s in subset) for b in attackers)


def F(subset: ArgSet, args: ArgSet, attacks: Attacks) -> ArgSet:
    """특성 함수 F(S): S가 방어하는 모든 논증의 집합."""
    return frozenset(a for a in args if defends(subset, a, attacks))


def admissible(subset: ArgSet, attacks: Attacks) -> bool:
    """무충돌이고 자신의 모든 원소를 방어하면 True."""
    return conflict_free(subset, attacks) and all(
        defends(subset, a, attacks) for a in subset
    )


def grounded(args: ArgSet, attacks: Attacks) -> ArgSet:
    """공집합에서 특성 함수 F를 고정점까지 반복해 기초 확장을 구한다."""
    cur: ArgSet = frozenset()
    while True:
        nxt = F(cur, args, attacks)
        if nxt == cur:
            return cur
        cur = nxt


def complete(args: ArgSet, attacks: Attacks) -> List[ArgSet]:
    """무충돌이면서 S == F(S)인 모든 완전 확장을 반환한다."""
    return [
        s for s in _powerset(args)
        if conflict_free(s, attacks) and s == F(s, args, attacks)
    ]


def complete_backtracking(args: ArgSet, attacks: Attacks) -> List[ArgSet]:
    """13.4절 레이블링 백트래킹과 가지치기로 모든 완전 확장을 탐색한다."""
    attacks_out: Dict[str, Set[str]] = {a: set() for a in args}
    attacks_in: Dict[str, Set[str]] = {a: set() for a in args}
    for src, dst in attacks:
        attacks_out[src].add(dst)
        attacks_in[dst].add(src)

    # 기초 확장 선처리로 초기 IN/OUT 고정
    gr = grounded(args, attacks)
    init_labels: Dict[str, str] = {}
    for a in gr:
        init_labels[a] = "IN"
        for b in attacks_out[a]:
            init_labels[b] = "OUT"

    # 연결 차수가 큰 논증부터 탐색하는 변수 선택 휴리스틱
    order = sorted(
        (a for a in args if a not in init_labels),
        key=lambda x: -(len(attacks_out[x]) + len(attacks_in[x])),
    )
    results: Set[ArgSet] = set()

    def is_complete_labeling(labels: Dict[str, str]) -> bool:
        for a in args:
            st = labels[a]
            if st == "IN":
                if not all(labels[b] == "OUT" for b in attacks_in[a]):
                    return False
            elif st == "OUT":
                if not any(labels[b] == "IN" for b in attacks_in[a]):
                    return False
            else:  # UNDEC
                if any(labels[b] == "IN" for b in attacks_in[a]):
                    return False
                if all(labels[b] == "OUT" for b in attacks_in[a]):
                    return False
        return True

    def backtrack(idx: int, labels: Dict[str, str]) -> None:
        while idx < len(order) and order[idx] in labels:
            idx += 1
        if idx == len(order):
            if is_complete_labeling(labels):
                results.add(frozenset(a for a, st in labels.items() if st == "IN"))
            return

        x = order[idx]
        # 분기 1: x = IN (x가 공격하는 논증은 즉시 OUT 전파, 충돌 시 가지치기)
        if x not in attacks_out[x] and not any(
            labels.get(b) == "IN" for b in (attacks_in[x] | attacks_out[x])
        ):
            lbl1 = dict(labels)
            lbl1[x] = "IN"
            conflict = False
            for y in attacks_out[x]:
                if lbl1.get(y) == "IN":
                    conflict = True
                    break
                lbl1[y] = "OUT"
            if not conflict:
                backtrack(idx + 1, lbl1)

        # 분기 2: x = OUT (최소 하나의 공격자가 IN이어야 함)
        if attacks_in[x]:
            lbl2 = dict(labels)
            lbl2[x] = "OUT"
            backtrack(idx + 1, lbl2)

        # 분기 3: x = UNDEC (공격자가 있어야만 UNDEC 가능)
        if attacks_in[x]:
            lbl3 = dict(labels)
            lbl3[x] = "UNDEC"
            backtrack(idx + 1, lbl3)

    backtrack(0, init_labels)
    return sorted(results, key=lambda s: (len(s), sorted(s)))


def preferred(args: ArgSet, attacks: Attacks) -> List[ArgSet]:
    """포함 관계에서 극대인 완전 확장(선호 확장)을 반환한다."""
    comps = complete_backtracking(args, attacks)
    return [s for s in comps if not any(s < other for other in comps)]


def stable(args: ArgSet, attacks: Attacks) -> List[ArgSet]:
    """외부의 모든 논증을 공격하는 무충돌 집합(안정 확장)을 반환한다."""
    result: List[ArgSet] = []
    for s in _powerset(args):
        if not conflict_free(s, attacks):
            continue
        outside = args - s
        if all(any((x, y) in attacks for x in s) for y in outside):
            result.append(s)
    return result


def credulous(arg: str, extensions: List[ArgSet]) -> bool:
    """DC: 적어도 하나의 확장에 arg가 포함되면 True."""
    return any(arg in ext for ext in extensions)


def skeptical(arg: str, extensions: List[ArgSet]) -> bool:
    """DS: 모든 확장에 arg가 포함되면 True (빈 확장 목록이면 공허 참)."""
    return all(arg in ext for ext in extensions)


def _fmt_sets(sets: List[ArgSet]) -> str:
    if not sets:
        return "없음"
    return ", ".join("{" + ", ".join(sorted(s)) + "}" for s in sets)


def run_demo() -> None:
    """4가지 기본 그래프와 부동 결론 그래프를 실행 검증한다."""
    cases: List[Tuple[str, ArgSet, Attacks, str]] = [
        ("1. 3-노드 사슬 (a -> b -> c)", frozenset("abc"), {("a", "b"), ("b", "c")}, "c"),
        ("2. 2-사이클 (a <-> b)", frozenset("ab"), {("a", "b"), ("b", "a")}, "a"),
        ("3. 3-사이클 (a -> b -> c -> a)", frozenset("abc"), {("a", "b"), ("b", "c"), ("c", "a")}, "a"),
        ("4. 자기 공격 루프 (a -> a, a -> b)", frozenset("ab"), {("a", "a"), ("a", "b")}, "b"),
        (
            "5. 부동 결론 (a <-> b, a -> c, b -> c, c -> d)",
            frozenset("abcd"),
            {("a", "b"), ("b", "a"), ("a", "c"), ("b", "c"), ("c", "d")},
            "d",
        ),
    ]
    for title, args, attacks, query in cases:
        g = grounded(args, attacks)
        co = complete(args, attacks)
        co_bt = complete_backtracking(args, attacks)
        pr = preferred(args, attacks)
        st = stable(args, attacks)
        print(f"=== {title} ===")
        print(f"  grounded : {_fmt_sets([g])}")
        print(f"  complete : {_fmt_sets(co)}")
        print(f"  preferred: {_fmt_sets(pr)}")
        print(f"  stable   : {_fmt_sets(st)}")
        print(f"  DC_pr({query})={credulous(query, pr)}, DS_pr({query})={skeptical(query, pr)}")
        print(f"  DC_st({query})={credulous(query, st)}, DS_st({query})={skeptical(query, st)}")
        # 핵심 불변식 및 백트래킹 동치 단언
        assert set(co) == set(co_bt), f"Mismatch: {co} vs {co_bt}"
        assert g in co
        assert admissible(g, attacks)
        assert all(s in co for s in pr)
        assert all(s in pr for s in st)
    # 부동 결론 핵심 검증: d는 grounded에 없지만 선호/안정에서 회의적 수용(DS)
    fc_args = frozenset("abcd")
    fc_att = {("a", "b"), ("b", "a"), ("a", "c"), ("b", "c"), ("c", "d")}
    assert "d" not in grounded(fc_args, fc_att)
    assert skeptical("d", preferred(fc_args, fc_att))
    assert skeptical("d", stable(fc_args, fc_att))
    print("\n모든 검증(assert) 및 백트래킹 동치 확인 통과.")


if __name__ == "__main__":
    run_demo()
