"""Список логинов пользователей по активным сессиям в Redis (Lua-скрипт EVAL).

Запуск: python active_users.py
"""
import asyncio

from core.session import get_active_users, redis_client


async def main() -> None:
    users = await get_active_users()
    print(f"Активных сессий: {len(users)}")
    for login in users:
        print(" -", login)
    await redis_client.aclose()


if __name__ == "__main__":
    asyncio.run(main())
