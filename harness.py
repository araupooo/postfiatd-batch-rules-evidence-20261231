"""Stdlib-only synthetic model of postfiatd batch inner-transaction rules.
Model only: does not execute postfiatd. Pinned upstream commit
0085a1ff885d6a446369cf73a4430f75af22be55. See REPORT.md citations.
"""
import hashlib

TF_ALL_OR_NOTHING = 0x00010000
TF_ONLY_ONE = 0x00020000
TF_UNTIL_FAILURE = 0x00040000
TF_INDEPENDENT = 0x00080000
TF_INNER = 0x40000000
MODES = TF_ALL_OR_NOTHING | TF_ONLY_ONE | TF_UNTIL_FAILURE | TF_INDEPENDENT
MAX_BATCH = 8

def mode_ok(flags):
    return bin(flags & MODES).count('1') == 1

def count_ok(n):
    return 2 <= n <= MAX_BATCH

def inner_ok(fee, seq, ticket, flags, sig_fields, nested):
    if nested:
        return False
    if fee != 0:
        return False
    if seq is not None and ticket is not None:
        return False
    if not (flags & TF_INNER):
        return False
    if sig_fields:
        return False
    return True

def duplicates(ids):
    seen = set()
    for x in ids:
        if x in seen:
            return True
        seen.add(x)
    return False

def applied(mode, outcomes):
    # outcomes: list of bool success per inner tx, in order
    if mode == TF_ALL_OR_NOTHING:
        if all(outcomes):
            return list(range(len(outcomes)))
        return []
    if mode == TF_ONLY_ONE:
        for i, ok in enumerate(outcomes):
            if ok:
                return [i]
        return []
    if mode == TF_UNTIL_FAILURE:
        out = []
        for i, ok in enumerate(outcomes):
            if not ok:
                break
            out.append(i)
        return out
    if mode == TF_INDEPENDENT:
        return [i for i, ok in enumerate(outcomes) if ok]
    return None

def seq_dup_allowed(mode):
    # duplicate sequence allowed only AllOrNothing / UntilFailure
    return mode in (TF_ALL_OR_NOTHING, TF_UNTIL_FAILURE)

CASES = []
def case(cid, got, want):
    CASES.append((cid, got, want))

case('flag_all_or_nothing_value', TF_ALL_OR_NOTHING, 65536)
case('flag_only_one_value', TF_ONLY_ONE, 131072)
case('flag_until_failure_value', TF_UNTIL_FAILURE, 262144)
case('flag_independent_value', TF_INDEPENDENT, 524288)
case('flag_inner_value', TF_INNER, 1073741824)
case('mode_none_invalid', mode_ok(0), False)
case('mode_single_ok', mode_ok(TF_ALL_OR_NOTHING), True)
case('mode_two_invalid', mode_ok(TF_ALL_OR_NOTHING | TF_ONLY_ONE), False)
case('mode_all_four_invalid', mode_ok(MODES), False)
case('mode_with_inner_still_single', mode_ok(TF_INDEPENDENT | TF_INNER), True)
case('count_zero_invalid', count_ok(0), False)
case('count_one_invalid', count_ok(1), False)
case('count_two_ok', count_ok(2), True)
case('count_eight_ok', count_ok(8), True)
case('count_nine_invalid', count_ok(9), False)
case('inner_ok_basic', inner_ok(0, 5, None, TF_INNER, False, False), True)
case('inner_fee_nonzero_invalid', inner_ok(10, 5, None, TF_INNER, False, False), False)
case('inner_seq_and_ticket_invalid', inner_ok(0, 5, 7, TF_INNER, False, False), False)
case('inner_ticket_only_ok', inner_ok(0, None, 7, TF_INNER, False, False), True)
case('inner_missing_flag_invalid', inner_ok(0, 5, None, 0, False, False), False)
case('inner_sig_fields_invalid', inner_ok(0, 5, None, TF_INNER, True, False), False)
case('inner_nested_batch_invalid', inner_ok(0, 5, None, TF_INNER, False, True), False)
case('dup_none', duplicates(['a', 'b', 'c']), False)
case('dup_detected', duplicates(['a', 'b', 'a']), True)
case('dup_adjacent', duplicates(['x', 'x']), True)
case('apply_all_or_nothing_all_ok', applied(TF_ALL_OR_NOTHING, [True, True, True]), [0, 1, 2])
case('apply_all_or_nothing_one_fail', applied(TF_ALL_OR_NOTHING, [True, False, True]), [])
case('apply_only_one_first_ok', applied(TF_ONLY_ONE, [True, True]), [0])
case('apply_only_one_second_ok', applied(TF_ONLY_ONE, [False, True, True]), [1])
case('apply_only_one_none_ok', applied(TF_ONLY_ONE, [False, False]), [])
case('apply_until_failure_prefix', applied(TF_UNTIL_FAILURE, [True, True, False, True]), [0, 1])
case('apply_until_failure_first_fail', applied(TF_UNTIL_FAILURE, [False, True]), [])
case('apply_independent_mixed', applied(TF_INDEPENDENT, [True, False, True, False]), [0, 2])
case('apply_independent_none', applied(TF_INDEPENDENT, [False, False]), [])
case('seq_dup_all_or_nothing_allowed', seq_dup_allowed(TF_ALL_OR_NOTHING), True)
case('seq_dup_until_failure_allowed', seq_dup_allowed(TF_UNTIL_FAILURE), True)
case('seq_dup_only_one_not_allowed', seq_dup_allowed(TF_ONLY_ONE), False)
case('seq_dup_independent_not_allowed', seq_dup_allowed(TF_INDEPENDENT), False)

def main():
    lines = []
    passed = 0
    for cid, got, want in CASES:
        ok = got == want
        if ok:
            passed += 1
        status = 'PASS' if ok else 'FAIL'
        lines.append('%s %s got=%r want=%r' % (status, cid, got, want))
    for line in lines:
        print(line)
    digest = hashlib.sha256(('\n'.join(lines) + '\n').encode()).hexdigest()
    print('cases=%d passed=%d failed=%d' % (len(CASES), passed, len(CASES) - passed))
    print('results_sha256=' + digest)
    if passed == len(CASES):
        print('HARNESS OK')
    else:
        print('HARNESS FAIL')
        raise SystemExit(1)

if __name__ == '__main__':
    main()
