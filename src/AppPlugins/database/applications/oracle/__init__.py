import platform

if platform.system().lower() == "windows":
    from common.logger_wins import Logger

    logger = Logger("oracle_windows.log").get_logger()
else:
    from common.logger import Logger

    logger = Logger().get_logger("oracle.log")
