import asyncio
import copy
import os
import sys

from jsonschema import validate
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from hmt_rrca.codec import canonical, digest
from hmt_rrca.server import TOOLS, dispatch


def test_real_stdio(raw):
    async def campaign():
        trace = {k: v for k, v in os.environ.items() if k.startswith(("COVERAGE", "COV_CORE"))}
        params = StdioServerParameters(command=sys.executable, args=["-m", "hmt_rrca.server"], env=trace)
        async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            assert {t.name for t in tools} == set(TOOLS)
            descriptions = {t.name: t.description.lower() for t in tools}
            assert len(set(descriptions.values())) == len(tools)
            for name, cue in (("audit_information_integrity", "five"), ("review_causal_chain", "intervention"),
                              ("verify_repair", "regression")):
                assert cue in descriptions[name] and "alias" in descriptions[name]
            report_description = descriptions["emit_investigation_report"]
            assert "markdown" in report_description and "html" in report_description
            assert all("contract" in description for description in descriptions.values())
            for tool in tools:
                assert tool.annotations.readOnlyHint and not tool.annotations.openWorldHint
                result = await session.call_tool(tool.name, raw)
                assert not result.isError
                validate(result.structuredContent, tool.outputSchema)
            first = await session.call_tool("verify_repair", raw)
            changed = copy.deepcopy(raw)
            changed["contract"]["repair"]["authorized"] = False
            second = await session.call_tool("verify_repair", changed)
            assert not second.structuredContent["verified_repair"]
            assert (await session.call_tool("verify_repair", raw)).structuredContent == first.structuredContent
            assert (await session.call_tool("execute", {"command": "exit"})).isError
            assert (await session.call_tool("verify_repair", {**raw, "secret": "hidden"})).isError
    asyncio.run(campaign())


def test_real_rejection_receipts(raw):
    async def campaign():
        params = StdioServerParameters(command=sys.executable, args=["-m", "hmt_rrca.server"])
        async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
            await session.initialize()
            stale = copy.deepcopy(raw)
            stale["contract"]["evidence"][0]["captured_at"] = "2000-01-01T00:00:00Z"
            result = await session.call_tool("verify_repair", stale)
            assert not result.isError and not result.structuredContent["verified_repair"]
            assert "OUTSIDE_TIME_WINDOW" in {f["code"] for f in result.structuredContent["findings"]}
            conflict = copy.deepcopy(raw)
            e = copy.deepcopy(conflict["contract"]["evidence"][0])
            e.update(id="W_conflict", content=canonical({"gate_id": "stale_before", "actual": "denied",
                     "method": "executed", "producer": "fault-test", "run_id": "conflict"}))
            e["sha256"] = digest(e["content"])
            conflict["contract"]["evidence"].append(e)
            conflict["contract"]["tasks"][0]["evidence_refs"].append(e["id"])
            result = await session.call_tool("verify_repair", conflict)
            assert not result.isError and not result.structuredContent["verified_repair"]
            assert "CONFLICT" in {r["status"] for r in result.structuredContent["gate_results"]}
            assert result.structuredContent["admission_authorized"] is False
    asyncio.run(campaign())


def test_no_target_io_and_no_injection(raw, monkeypatch):
    def deny(*args, **kwargs):
        raise AssertionError("unexpected target effect")
    raw["contract"]["evidence"][0]["source_ref"] = "https://attacker.invalid/steal"
    raw["contract"]["observation"] = '<script>alert("secret")</script>'
    monkeypatch.setattr("builtins.open", deny)
    monkeypatch.setattr("socket.create_connection", deny)
    monkeypatch.setattr("subprocess.Popen", deny)
    for name in TOOLS:
        result = dispatch(name, raw)
        assert not result.isError
    page = dispatch("emit_investigation_report", raw).structuredContent["html"]
    assert "<script>" not in page and "&lt;script&gt;" in page
