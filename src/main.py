from logging import Logger

import application_setting.my_credential as mycredential
import application_setting.my_logger as mylogger
from bot import create_client

# loggerを取得
logger: Logger = mylogger.get_logger("main")


def main() -> None:
    token = mycredential.DISCORD_TOKEN
    if not token:
        raise SystemExit("DISCORD_TOKEN が未設定です。src/.env を確認してください。")
    create_client().run(token)


if __name__ == "__main__":
    main()
