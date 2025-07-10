import platform

if platform.system().lower() == "windows":
    from common.logger_wins import Logger

    log = Logger("clickhouse_win.log").get_logger()
else:
    from common.logger import Logger

    log = Logger().get_logger("clickhouse.log")
