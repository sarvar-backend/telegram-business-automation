from typing import Any

import asyncpg


class Database:
    def __init__(self, dsn: str) -> None:
        self.dsn = dsn
        self.pool: asyncpg.Pool | None = None

    async def connect(self) -> None:
        self.pool = await asyncpg.create_pool(self.dsn)

    async def disconnect(self) -> None:
        if self.pool:
            await self.pool.close()

    async def fetch_order(self, order_id: int) -> dict[str, Any] | None:
        if not self.pool:
            raise RuntimeError("Database is not connected.")

        row = await self.pool.fetchrow(
            """
            SELECT id, status, created_at
            FROM orders
            WHERE id = $1
            """,
            order_id,
        )

        return dict(row) if row else None
