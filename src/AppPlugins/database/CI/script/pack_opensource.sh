#!/bin/bash
#
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
#
FILE_ROOT_DIR=$(cd $(dirname $0)/../..; pwd)
APPPLUGINS_ROOT_PATH=$(cd "${FILE_ROOT_DIR}/.."; pwd)
FRAMEWORK_DIR=$(cd "${APPPLUGINS_ROOT_PATH}/../framework"; pwd)

execute_pack_script() {

    sh ${FRAMEWORK_PATH}/build/generate_full_pkg.sh GeneralDBPlugin
    echo "execute pack script end"
}

main() {
    echo "#######################################################################################################"
    echo "Start pack GeneralDbPlugin."
    echo "#######################################################################################################"

    execute_pack_script

    echo "#######################################################################################################"
    echo "GeneralDbPlugin pack success."
    echo "#######################################################################################################"
}

main "$@"
