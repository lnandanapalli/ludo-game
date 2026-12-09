import asyncio

from app import main


def test_keepalive_pings_and_survives_failures(monkeypatch):
    calls = []

    def ping():
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("database down")

    monkeypatch.setattr(main, "ping_database", ping)

    async def run():
        task = asyncio.create_task(main.keep_database_awake(0.01))
        await asyncio.sleep(0.1)
        task.cancel()

    asyncio.run(run())
    assert len(calls) >= 2  # The first failure did not stop later pings.
