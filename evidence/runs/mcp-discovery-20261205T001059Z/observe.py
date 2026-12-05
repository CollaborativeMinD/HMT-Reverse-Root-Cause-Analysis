import asyncio
import copy
import json
import sys
from hashlib import sha256
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


async def main():
    raw = json.loads(Path(sys.argv[1]).read_text())
    unauthorized = copy.deepcopy(raw)
    unauthorized["contract"]["repair"]["authorized"] = False
    observations = {}
    async with stdio_client(StdioServerParameters(command=sys.executable, args=["-m", "hmt_rrca.server"])) as (r, w):
        async with ClientSession(r, w) as session:
            await session.initialize()
            for tool in (await session.list_tools()).tools:
                descriptor = tool.model_dump(mode="json")
                description = descriptor.pop("description")
                row = {"description": description, "remaining_descriptor_sha256": digest(descriptor)}
                for name, args in [("repaired",raw), ("unauthorized",unauthorized), ("malformed",{})]:
                    result = await session.call_tool(tool.name, args)
                    row[name] = digest(result.model_dump(mode="json"))
                    if name == "malformed":
                        assert result.isError
                        continue
                    assert not result.isError
                    payload = result.structuredContent
                    a = payload.get("assessment", payload)
                    assert a["verified_repair"] is (name == "repaired")
                    assert a["admission_authorized"] is False and a["security_certification"] is False
                    row[name + "_assessment"] = digest(a)
                observations[tool.name] = row
    for name in ["repaired","unauthorized"]:
        assert len({r[name + "_assessment"] for r in observations.values()}) == 1
    print(json.dumps(observations, indent=2))


asyncio.run(main())
