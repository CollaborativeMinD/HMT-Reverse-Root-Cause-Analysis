import asyncio
import os
import sys

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from scripts.campaign import candidates
from tests.cases import assert_result, input_for


@pytest.mark.parametrize("identity,requirement,mode", candidates("e2e"), ids=[r[0] for r in candidates("e2e")])
def test_candidate(raw, identity, requirement, mode):
    async def run():
        trace = {k: v for k, v in os.environ.items() if k.startswith(("COVERAGE", "COV_CORE"))}
        params = StdioServerParameters(command=sys.executable, args=["-m", "hmt_rrca.server"], env=trace)
        async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool("verify_repair", input_for(raw, requirement, mode))
            assert_result(result, requirement, mode)
    asyncio.run(run())
