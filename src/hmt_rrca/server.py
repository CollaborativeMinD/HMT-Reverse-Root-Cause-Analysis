"""Allowlisted stdio tools. Each call validates a fresh immutable request."""

import asyncio

from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolResult, TextContent, Tool, ToolAnnotations
from pydantic import ValidationError

from .codec import MAX_BYTES, canonical
from .contract import Request
from .engine import evaluate
from .reports import report
from .results import Assessment, Report

TOOLS = {"audit_information_integrity": evaluate, "review_causal_chain": evaluate,
         "verify_repair": evaluate, "emit_investigation_report": report}

ASSESSMENT_USAGE = (
    " Supply the full contract on each call. All three assessment aliases independently "
    "return the same complete assessment."
)
DESCRIPTIONS = {
    "audit_information_integrity": (
        "Check the five audit answers and their supporting evidence for missing or "
        "contradicted claims." + ASSESSMENT_USAGE
    ),
    "review_causal_chain": (
        "Trace a symptom upstream through claimed causal edges. Review the submitted "
        "deletion, restoration, control, and compensation intervention results." + ASSESSMENT_USAGE
    ),
    "verify_repair": (
        "Check whether submitted repair and regression records support verified_repair. "
        "Admission decisions belong to the host." + ASSESSMENT_USAGE
    ),
    "emit_investigation_report": (
        "Supply the full contract directly when you need a report. Returns the complete "
        "assessment, structured record, Markdown, and offline HTML in the response. "
        "The caller handles any file export."
    ),
}


def error(code):
    return CallToolResult(isError=True, content=[TextContent(type="text", text=code)])


def dispatch(name, arguments):
    if name not in TOOLS:
        return error("UNKNOWN_TOOL")
    try:
        raw = canonical(arguments)
        if len(raw.encode()) > MAX_BYTES:
            return error("INPUT_TOO_LARGE")
        request = Request.model_validate_json(raw)
        model = Report if name == "emit_investigation_report" else Assessment
        payload = model.model_validate(TOOLS[name](request.contract)).model_dump(mode="json")
        return CallToolResult(isError=False, structuredContent=payload,
                              content=[TextContent(type="text", text=canonical(payload))])
    except (ValidationError, ValueError, TypeError, RecursionError):
        return error("INVALID_CONTRACT")


def create_server():
    server = Server("hmt-rrca")

    @server.list_tools()
    async def list_tools():
        return [Tool(name=name, description=DESCRIPTIONS[name],
                     inputSchema=Request.model_json_schema(),
                     outputSchema=(Report if name == "emit_investigation_report" else Assessment).model_json_schema(),
                     annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                                                 idempotentHint=True, openWorldHint=False))
                for name in TOOLS]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        return dispatch(name, arguments)

    return server


async def run():
    server = create_server()
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


def main():
    asyncio.run(run())


if __name__ == "__main__":
    main()
