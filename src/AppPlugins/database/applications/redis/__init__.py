import platform

if platform.system().lower() == "windows":
    from common.logger_wins import Logger

    log = Logger("redis_windows.log").get_logger()
else:
    from common.logger import Logger

    log = Logger().get_logger("redis.log")
