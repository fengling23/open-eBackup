#/bin/sh

SCRIPT_PATH=$(dirname ${BASH_SOURCE[0]})
CURRENT_DIR=$(cd "${SCRIPT_PATH}"; pwd)
source $SCRIPT_PATH/check_coverage.sh
if [ ! -d "${MODULE_ROOT_PATH}" ];then
    MODULE_ROOT_PATH=${CURRENT_DIR}/../../../Module
fi
if [ ! -d "${MODULE_ROOT_PATH}" ];then
    echo "ERROR" "Module path no exist"
    exit 1
fi
MODULE_ROOT_PATH=$(cd "${MODULE_ROOT_PATH}"; pwd)
NAS_HOME=$(cd "${SCRIPT_PATH}/.."; pwd)
DT_UTILS_DIR=$(cd "${MODULE_ROOT_PATH}/dt_utils"; pwd)
TEST_DIR=$(cd "${NAS_HOME}/test"; pwd)

CPPC="g++"
CC="gcc"
cc="gcc"
CFLAGS="-g $ASAN_CFLAGS -pipe -fpic -DLINUX $KMC_OPT"
cFLAGS=${CFLAGS}
OFLAGS="-g $ASAN_CFLAGS -luuid"
oFLAGS="-g $ASAN_CFLAGS -fprofile-arcs -ftest-coverage"
DFLAGS="-g $ASAN_CFLAGS -shared -luuid"
dFLAGS="-g $ASAN_CFLAGS -shared"

sh ${DT_UTILS_DIR}/build_gmock.sh "$@"
if [ $? -ne 0 ];then
    exit 1
fi
type="$1"
if [ "${type}" = "DTFUZZ" ]; then
    echo "This is DTFUZZ compile"
    dos2unix ${DT_UTILS_DIR}/build_fuzz.sh
	chmod u+x ${DT_UTILS_DIR}/build_fuzz.sh
	sh ${DT_UTILS_DIR}/build_fuzz.sh
	if [ $? -ne 0 ];then
		echo "ERROR" "Compile Osecodefuzz[${DT_UTILS_DIR}/secodefuzz] failed"
		exit 1
	fi
fi
export CPPC CC cc CFLAGS cFLAGS OFLAGS oFLAGS DFLAGS dFLAGS

cd ${TEST_DIR}
mkdir -p bin
mkdir -p log

sh ${TEST_DIR}/build.sh "$@"
if [ $? -ne 0 ];then
    exit 1
fi

echo "export LD_LIBRARY_PATH=${LD_LIBRARY_PATH}"
if [ "$1" = "gdb" ]; then
    gdb ${TEST_DIR}/build/test_nas_plugin $*
elif [ "${type}" = "DTFUZZ" ]; then
    LD_PRELOAD=/usr/lib64/libasan.so.4 ${TEST_DIR}/build/test_nas_plugin $*
else
    ${TEST_DIR}/build/test_nas_plugin $*
fi
RET=$?

which lcov
if [ $? -ne 0 ]; then
    exit $RET
fi

COMPONENT_BASE_DIR="${TEST_DIR}"
export COMPONENT_BASE_DIR
echo "COMPONENT_BASE_DIR: " ${COMPONENT_BASE_DIR}
cd ${COMPONENT_BASE_DIR}
COVERAGE_FILE=coverage_file.info
REPORT_FOLDER=coverage_report_file
rm -rf ${REPORT_FOLDER}

# 不过滤.h文件
# lcov --rc lcov_branch_coverage=1 -c -d build/nas_src -o ${COVERAGE_FILE}_tmp
# lcov --rc lcov_branch_coverage=1 -e ${COVERAGE_FILE}_tmp "${NAS_HOME}/src/*" -o ${COVERAGE_FILE} > coverage.log
# genhtml --rc genhtml_branch_coverage=1 ${COVERAGE_FILE} -o ${REPORT_FOLDER}

# 过滤.h文件以及其他指定文件
# lcov --rc lcov_branch_coverage=1 --remove ${COVERAGE_FILE} \
# '*.h' \
# "${NAS_HOME}/src/nas_service/nas_share/common/HetroCommonService.h" \
# -o filter.info > coverage.log

# 过滤掉.h文件 
lcov --rc lcov_branch_coverage=1 -c -d build/nas_src -o ${COVERAGE_FILE}_tmp
lcov --rc lcov_branch_coverage=1 -e ${COVERAGE_FILE}_tmp "${NAS_HOME}/src/*" -o ${COVERAGE_FILE}
lcov --rc lcov_branch_coverage=1 --remove ${COVERAGE_FILE} '*.h' -o filtered.info > coverage.log
genhtml --rc genhtml_branch_coverage=1 filtered.info -o ${REPORT_FOLDER}

check_coverage
if [ $? -ne 0 ]; then
    RET=1
fi

rm -rf ${COVERAGE_FILE}
rm -rf ${COVERAGE_FILE}_tmp
rm -rf filtered.info

exit $RET