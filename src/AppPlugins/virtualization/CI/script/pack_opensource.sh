#!/bin/sh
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
VIRT_ROOT_DIR=$(cd $(dirname $0)/../..; pwd)
APPPLUGINS_ROOT_PATH=$(cd "${VIRT_ROOT_DIR}/.."; pwd)
FRAMEWORK_DIR=$(cd "${APPPLUGINS_ROOT_PATH}/../framework"; pwd)

main()
{
    # Execute framework package
    sh ${FRAMEWORK_DIR}/build/generate_full_pkg.sh VirtualizationPlugin
}

main "$@"
