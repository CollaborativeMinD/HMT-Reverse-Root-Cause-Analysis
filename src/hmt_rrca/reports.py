"""Safe report projection; no source traversal, script execution or writes."""

import html
import json

from .engine import evaluate


def report(c):
    assessment = evaluate(c)
    record = {"contract": c.model_dump(mode="json"), "assessment": assessment}
    text = json.dumps(record, indent=2, ensure_ascii=True)
    summary = (f"{assessment['investigation_state']} / {assessment['remediation_state']}. "
               f"Verified repair: {assessment['verified_repair']}.")
    rows = assessment["findings"]
    findings = "".join('<li><strong>' + html.escape(r["code"] + ' @ ' + r["anchor"])
                       + '</strong>: ' + html.escape(r["release_condition"]) + '</li>' for r in rows)
    gates = "".join('<tr>' + ''.join('<td>' + html.escape(r[k]) + '</td>'
                                    for k in ("task", "gate_id", "status")) + '</tr>'
                    for r in assessment["gate_results"])
    page = ('<!doctype html><meta charset="utf-8"><title>RRCA investigation</title>'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'">'
            '<style>body{max-width:90ch;margin:3rem auto;font:16px system-ui;padding:1rem}pre{white-space:pre-wrap;overflow-wrap:anywhere}td,th{padding:.5rem;border-bottom:1px solid #ccc;text-align:left}</style>'
            '<h1>RRCA investigation</h1><p>Submitted records; no admission authority.</p><p>'
            + summary + '</p><h2>Findings and release conditions</h2><ul>' + findings
            + '</ul><h2>Cumulative gates</h2><table><tr><th>Task</th><th>Gate</th><th>Status</th></tr>'
            + gates + '</table><details><summary>Complete investigation record</summary><pre>'
            + html.escape(text) + '</pre></details>')
    return {"assessment": assessment, "record": record,
            "markdown": "# RRCA investigation\n\n" + summary + "\n\n" +
            "Submitted records; no admission authority.\n\n" +
            "\n".join("    " + line for line in text.splitlines()), "html": page}
