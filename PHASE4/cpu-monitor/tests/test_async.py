import asyncio
import pytest

async def read_status():
    await asyncio.sleep(0)
    return "online"

@pytest.mark.asyncio
async def test_read_status():
    assert await read_status() == "online"