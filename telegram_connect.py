"""Локальное подключение Telegram: python3 telegram_connect.py.

Установка зависимости: python3 -m pip install 'Telethon==1.45.0'
При первом запуске введите api_hash, телефон, код и пароль 2FA (если задан).
Скрипт только проверяет вход; сообщения не отправляет.
"""

import asyncio
import getpass
import os
from pathlib import Path
import re

API_ID = 30898869
PRIVATE_DIR = Path(__file__).resolve().parent / ".telegram-local"


async def main():
    try:
        from telethon import TelegramClient
    except ImportError:
        raise SystemExit("Установите зависимость: python3 -m pip install 'Telethon==1.45.0'")

    os.umask(0o077)
    PRIVATE_DIR.mkdir(mode=0o700, exist_ok=True)
    PRIVATE_DIR.chmod(0o700)
    # Сессия даёт доступ к аккаунту. Не передавайте эту папку другим людям.
    (PRIVATE_DIR / ".gitignore").write_text("*\n", encoding="utf-8")
    hash_file = PRIVATE_DIR / "api_hash"
    api_hash = hash_file.read_text(encoding="utf-8").strip() if hash_file.exists() else getpass.getpass("App api_hash (ввод скрыт): ").strip()
    if not re.fullmatch(r"[0-9a-fA-F]{32}", api_hash):
        raise SystemExit("api_hash должен содержать 32 шестнадцатеричных символа. Скопируйте его из Telegram API development tools.")
    hash_file.write_text(api_hash + "\n", encoding="utf-8")
    hash_file.chmod(0o600)

    client = TelegramClient(str(PRIVATE_DIR / "account"), API_ID, api_hash)
    try:
        await client.start(
            phone=lambda: input("Телефон Telegram с кодом страны (например +7…): ").strip(),
            code_callback=lambda: getpass.getpass("Код входа Telegram (ввод скрыт): ").strip(),
            password=lambda: getpass.getpass("Пароль двухэтапной аутентификации: "),
        )
        me = await client.get_me()
        print(f"Подключено: {me.first_name or ''} (ID {me.id}). Сообщения не отправлялись.")
        print("Сессия сохранена в .telegram-local. При следующих запусках повторный вход обычно не требуется.")
    finally:
        await client.disconnect()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        print("\nВвод отменён.")
