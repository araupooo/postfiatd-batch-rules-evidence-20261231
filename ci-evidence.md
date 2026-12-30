# CI evidence

Hosted GitHub Actions workflows in this repository:

- `.github/workflows/evidence.yml` (`generate-evidence`, manual dispatch): runs `python3 harness.py` to `logs/harness.log`, clean-copy rerun with byte comparison to `logs/clean-copy.log` and `logs/clean-copy-check.log`, `bash verify_upstream.sh` to `logs/upstream-pin.log`, generates `MANIFEST.sha256`, runs a tamper check to `logs/tamper.log`, and commits logs plus manifest.
- `.github/workflows/verify.yml` (`verify-evidence`, push and manual dispatch): if `MANIFEST.sha256` exists, reruns harness and byte-compares to `logs/harness.log`, runs `sha256sum -c MANIFEST.sha256`, verifies the upstream pin, and checks tamper abort. Before a manifest exists it skips with a message.
- `.github/workflows/tamper.yml` (`tamper-abort-expected-failure`, manual dispatch only): appends to `harness.py` then runs `sha256sum -c MANIFEST.sha256`. This run is EXPECTED TO FAIL (red); failure is the evidence that tampering is detected.

Status at authoring time: workflows are defined; hosted run outcomes are recorded in the Actions tab of this repository. No hosted run is claimed here beyond what the Actions tab shows.
