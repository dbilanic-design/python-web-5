import asyncio
import sys
from services.privat_api import PrivatBankAPI
from utils.formatter import format_result

async def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 1

    currencies = sys.argv[2:] if len(sys.argv) > 2 else ["EUR", "USD"]

    api = PrivatBankAPI()

    try:
        data = await api.get_exchange(days, currencies)
        print(format_result(data))
    except Exception as e:
        print(f"Error: {e}")


if name == "__main__":
    asyncio.run(main())
