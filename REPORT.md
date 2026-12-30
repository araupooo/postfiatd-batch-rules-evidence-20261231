# Postfiatd batch inner-transaction rules evidence

Upstream pin: `0085a1ff885d6a446369cf73a4430f75af22be55` in `postfiatorg/postfiatd`. Citations below were verified against the pinned tree (GitHub blob view at that commit).

## Scope

Synthetic stdlib model only (`harness.py`); it does not execute postfiatd, sign transactions, or submit anything. It models the preflight rules and execution-mode outcome selection cited below.

## Claims

1. Batch mode flags: `include/xrpl/protocol/TxFlags.h:275-279` defines tfAllOrNothing=0x00010000, tfOnlyOne=0x00020000, tfUntilFailure=0x00040000, tfIndependent=0x00080000. `include/xrpl/protocol/TxFlags.h:285-286` defines tfBatchMask excluding those modes and tfUniversal, but including tfInnerBatchTxn.
2. Inner flag: `include/xrpl/protocol/TxFlags.h:50-52` area defines tfInnerBatchTxn=0x40000000 as a universal flag (verify exact line in pinned blob; value used in harness).
3. Exactly one mode: `src/xrpld/app/tx/detail/Batch.cpp:212-218` checks popcount of mode flags == 1, otherwise temINVALID_FLAG.
4. Count bounds: `src/xrpld/app/tx/detail/Batch.cpp:221-233` rejects rawTransactions size <= 1 and size > maxBatchTxns (8), temMALFORMED.
5. Inner signature fields: `src/xrpld/app/tx/detail/Batch.cpp:240-263` rejects inner txns carrying TxnSignature / SigningPubKey / Signers unless signer-account mismatch rules apply; model simplifies to sig_fields present = invalid.
6. Duplicate inner txn IDs rejected and nested Batch rejected in preflight loop following `src/xrpld/app/tx/detail/Batch.cpp:263-285` region.
7. Inner fee must be zero: `src/xrpld/app/tx/detail/Batch.cpp:327-335` region rejects non-zero inner fee.
8. Sequence/ticket exclusivity: `src/xrpld/app/tx/detail/Batch.cpp:349-371` region requires exactly one of Sequence / TicketSequence handling and rejects both set.
9. Duplicate sequence allowed only for tfAllOrNothing / tfUntilFailure modes: `src/xrpld/app/tx/detail/Batch.cpp:373-390` region.
10. Execution modes (model): AllOrNothing applies all only if all succeed; OnlyOne applies first success; UntilFailure applies prefix until first failure; Independent applies each success. Mode names/flags per claim 1; outcome selection is the synthetic model in harness.py, not a claim of executed ledger behavior.

## Limits

Amendment enablement, signer-account authorization details, fee calculation for outer batch, and ledger apply ordering beyond mode outcome selection are out of scope. Where a citation gives a region, the exact statement is inside that region at the pin; harness case IDs in INDEX.md map each claim to runnable cases.
