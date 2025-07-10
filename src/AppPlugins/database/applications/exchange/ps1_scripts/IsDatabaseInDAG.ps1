param (
    [string]$User="",
    [string]$User_pwd="",
    [string]$DatabaseName=""
)

$DATA_BACKUP_AGENT_HOME = (Get-ChildItem env:DATA_BACKUP_AGENT_HOME).Value
$Location = $DATA_BACKUP_AGENT_HOME + "\DataBackup\ProtectClient\Plugins\GeneralDBPlugin\bin\applications\exchange\ps1_scripts"
Set-Location -Path $Location
[string]$common_file_path = (Get-Location).Path + "\Common.ps1"
[string]$pssession_name = "IsDatabaseInDAG"
[string]$MasterTypeDAG = "DatabaseAvailabilityGroup"

# 引用Common.ps1
. $common_file_path

if (!(NewConnection $User $User_Pwd $pssession_name)) {
    return $False
}

$db_detail = Invoke-Command -Session $Session -ScriptBlock {Get-MailboxDatabase -Identity $using:DatabaseName | Select-Object Name, MasterType}
# 若无该数据库
if (!$? -or $null -eq $db_detail) {
    ClosePSSession $pssession_name
    return $False
}

if ([string]$db_detail.MasterType -eq $MasterTypeDAG) {
    ClosePSSession $pssession_name
    return $True
}

ClosePSSession $pssession_name
return $False
