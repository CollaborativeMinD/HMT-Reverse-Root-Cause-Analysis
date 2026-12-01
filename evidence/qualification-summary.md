# HMT-RRCA 0.1.0 qualification

Final source baseline: `65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399`.

All 10 final gates passed. The main suite passed 91 tests; a fresh installed wheel passed 14 further checks outside the source checkout. All four mutants were killed. Actual branch coverage is 94.16% (145/154). The SQL candidate space contains 32 rows: 24 passed and eight retain explicit nonapplicability predicates.

See [final receipts](runs/final-20261201T040007Z/receipts.json), [coverage](coverage.json), [installed wheel](installed-package.json), [policy review](policy-review.md), [native Assurance report](mission-assurance/final/report.html), and [example RRCA report](example-report/report.html).

`development-ledgers.sqlite` exports the exact seven-column development ledgers. `example-report/ledgers.sqlite` is an actual CLI export. Tests also verify the eight-column supervised RCA variant. Source manifests, command logs, receipt hashes, preserved mutation failures, and policy/reference digests accompany the handoff. A receipt-reference correction retains its original file and proves equality with the archived run snapshots.

The original pre-build tracer pass was observed before construction, but early tests overwrote its JSON. Its exact first timestamp and bytes remain unavailable; see [retention record](tracer-prebuild.md). Current tracer runs are immutable, separately named receipts. This limit is not represented as a recovered original file.

Qualification applies to local Windows/Python 3.14.3 software and installed stdio behavior. Native Mission Assurance found STABLE_AS_IS for three named receiver cases. No producer authenticity, effect authority, remote deployment, signed-in host acceptance, or security certification is claimed. No public release was performed.
