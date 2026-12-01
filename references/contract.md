# Request and result

Run `hmt-rrca schema` for the authoritative strict JSON Schema. See examples/repaired.json
in the source distribution for a complete request from an executed synthetic fixture.
Version 1.0 accepts one complete incident per call, <=1 MiB canonical JSON, <=64 gates/nodes/edges,
<=256 witnesses, <=32 task boundaries, <=16 hypotheses. Unknown fields and coercions are rejected.
IDs are globally unique ASCII identifiers. Arrays retain order. Times use explicit UTC.
Source references and witness content are inert. Output repeats caller data; treat it as untrusted.

Audit answers record statement, supported/unknown/contradicted, and evidence references.
Supported means the caller's documented answer has usable records; the tool cannot judge natural
language truth or deduce causality. Hypotheses include necessary conditions, falsifier and test.
The source motivation classification does not alter evidence usability.

Evidence hashes cover literal UTF-8 content. Each body has exactly gate_id, actual, method,
producer and run_id. Only executed-method records may support a gate. This label does not
authenticate the producer. Expected observations live in predeclared gates; equality is exact.
Numerical normalization belongs to a qualified collector with its own model and uncertainty.

Checks run in order: hash, environment/baseline, freshness against explicit as_of, body shape,
gate reference, method. Unusable evidence remains visible. No wall clock enters evaluation.
Each task boundary lists fresh evidence for its own baseline. Reusing a previous task's witness
or an observation captured before that task window does not establish a cumulative rerun.
All prior passes remain required, including at the final task. Failed results remain in history.
Declared mandatory gates also persist across tasks. A later complete passing rerun can resolve an
earlier witnessed failure or conflict; it cannot invent an omitted historical rerun. A historical
MISSING remains an evidence gap. Retain unusable original records in the incident archive if they
cannot support the evaluated contract; never silently replace their contents.

Edges name upstream/downstream nodes and distinct deletion/restoration/control/compensation gates.
The tool walks backward from the symptom using current passing gates and reports missing paths.
The stopping boundary needs its own witness. These checks establish submitted-record consistency.

Repair records declare applied/authorized, authority reference, expected/observed epoch,
candidate baseline, and forward regression gates. No request field grants this server effect authority.
Zero findings are required for verified_repair. Investigation and remediation dispositions remain
the controlled RRCA values. An investigation may complete at an external boundary without repair.

The tool output is not the native Mission Assurance contract. Any Assurance handoff must use its
strict schema and pinned semantics separately. No wire compatibility with Assurance is claimed.
