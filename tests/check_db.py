import asyncio
import sys
from sqlalchemy import text
from app.db.base import engine
from app.db.session import init_db


if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


async def test_connection():
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1"))
            print(" Успешное подключение к базе данных! Ответ:", result.scalar())

        await init_db()
        print(" Таблицы успешно созданы (или уже существуют).")

    except Exception as e:
        print(" Ошибка подключения:")
        print(e)


if __name__ == "__main__":
    asyncio.run(test_connection())
