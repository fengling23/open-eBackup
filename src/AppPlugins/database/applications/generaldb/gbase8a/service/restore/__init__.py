from common.const import SubJobStatusEnum
from generaldb.gbase8a.common.const import GbaseTaskLabel

prerequisite = {
    SubJobStatusEnum.FAILED.value: {
        "label_name": GbaseTaskLabel.PREREQUISITE_FAIL_LABEL,
        "log_level": 3,
        "log_info_param": []
    }
}

gen_sub = {
    SubJobStatusEnum.FAILED.value: {
        "label_name": GbaseTaskLabel.GENERATE_SUBJOB_FAIL_LABEL,
        "log_level": 3,
        "log_info_param": []
    },
    SubJobStatusEnum.COMPLETED.value: {
        "label_name": GbaseTaskLabel.GENERATE_SUBJOB_SUCCESS_LABEL,
        "log_level": 1,
        "log_info_param": []
    },
    SubJobStatusEnum.RUNNING.value: {
        "label_name": GbaseTaskLabel.EXECUTE_GENERATE_SUBJOB_LABEL,
        "log_level": 1,
        "log_info_param": []
    }
}

restore = {
    SubJobStatusEnum.FAILED.value: {
        "label_name": GbaseTaskLabel.RESTORE_SUBJOB_FAIL_LABEL,
        "log_level": 3,
        "log_info_param": []
    },
    SubJobStatusEnum.COMPLETED.value: {
        "label_name": GbaseTaskLabel.RESTORE_SUBJOB_SUCCESS_LABEL,
        "log_level": 1,
        "log_info_param": []
    },
    SubJobStatusEnum.RUNNING.value: {
        "label_name": GbaseTaskLabel.RESTORE_START_COPY_SUBJOB,
        "log_level": 1
    }
}
