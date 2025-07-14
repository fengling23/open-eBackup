#!/usr/bin/env bash
#set -ex
export CLOUD_BUILD_WORKSPACE="/usr1"
export branch="debug_OceanProtect_DataBackup_1.6.0_openeBackup"
export FusionCompute_Branch="$branch"
export Virtualization_Branch="$branch"
export product_branch="$branch"

export Version=1.6.RC2
export componentVersion=1.1.0
export HADOOP_BRANCH="$branch"
export GENERALDB_BRANCH="$branch"
export FILEPLUGIN_BRANCH="$branch"
export VIRTUALIZATION_BRANCH="$branch"
export FUSIONCOMPUTE_BRANCH="$branch"
export BUILD_TYPE=release

CURRENT_DIR=$(cd "$(dirname $0)" && pwd)
export AGENT_CODE_HOME=$(readlink -f "${CURRENT_DIR}/../../../")
echo AGENT_CODE_HOME=$AGENT_CODE_HOME


if [ $(uname -m) == "x86_64" ]; then
    echo "This is a x86_64 system."
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_pkg.sh OpenSource x86_64
elif [ $(uname -m) == "aarch64" ]; then
    echo "This is an aarch64 system."
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_pkg.sh OpenSource aarch64
fi
