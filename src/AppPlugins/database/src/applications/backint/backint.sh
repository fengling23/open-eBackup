#!/bin/sh

INSTALL_PATH="/usr/sap/SID/SYS/global/hdb/opt/opbackint/lib"
export LD_LIBRARY_PATH=${INSTALL_PATH}
echo $@
/usr/sap/SID/SYS/global/hdb/opt/opbackint/backint $@