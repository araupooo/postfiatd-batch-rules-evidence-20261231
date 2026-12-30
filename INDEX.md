# Index

| Claim (REPORT.md) | Harness cases | Upstream source at pin 0085a1ff885d6a446369cf73a4430f75af22be55 |
|---|---|---|
| 1 mode flag values | flag_all_or_nothing_value, flag_only_one_value, flag_until_failure_value, flag_independent_value | include/xrpl/protocol/TxFlags.h:275-279 |
| 2 inner flag | flag_inner_value, inner_missing_flag_invalid | include/xrpl/protocol/TxFlags.h universal flags |
| 3 exactly one mode | mode_none_invalid, mode_single_ok, mode_two_invalid, mode_all_four_invalid, mode_with_inner_still_single | src/xrpld/app/tx/detail/Batch.cpp:212-218 |
| 4 count bounds 2..8 | count_zero_invalid, count_one_invalid, count_two_ok, count_eight_ok, count_nine_invalid | src/xrpld/app/tx/detail/Batch.cpp:221-233 |
| 5 sig fields | inner_sig_fields_invalid, inner_ok_basic | src/xrpld/app/tx/detail/Batch.cpp:240-263 |
| 6 duplicates / nested | dup_none, dup_detected, dup_adjacent, inner_nested_batch_invalid | src/xrpld/app/tx/detail/Batch.cpp:263-285 region |
| 7 inner fee zero | inner_fee_nonzero_invalid | src/xrpld/app/tx/detail/Batch.cpp:327-335 region |
| 8 seq/ticket | inner_seq_and_ticket_invalid, inner_ticket_only_ok | src/xrpld/app/tx/detail/Batch.cpp:349-371 region |
| 9 duplicate seq modes | seq_dup_all_or_nothing_allowed, seq_dup_until_failure_allowed, seq_dup_only_one_not_allowed, seq_dup_independent_not_allowed | src/xrpld/app/tx/detail/Batch.cpp:373-390 region |
| 10 execution modes | apply_all_or_nothing_all_ok, apply_all_or_nothing_one_fail, apply_only_one_first_ok, apply_only_one_second_ok, apply_only_one_none_ok, apply_until_failure_prefix, apply_until_failure_first_fail, apply_independent_mixed, apply_independent_none | TxFlags.h:275-279 mode definitions; outcome selection modeled in harness.py |
