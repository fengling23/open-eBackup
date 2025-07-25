param (
    [string]$User="",
    [string]$User_pwd="",
    [string]$DatabaseName=""
)

$DATA_BACKUP_AGENT_HOME = (Get-ChildItem env:DATA_BACKUP_AGENT_HOME).Value
$Location = $DATA_BACKUP_AGENT_HOME + "\DataBackup\ProtectClient\Plugins\GeneralDBPlugin\bin\applications\exchange\ps1_scripts"
Set-Location -Path $Location
[string]$common_file_path = (Get-Location).Path + "\Common.ps1"
[string]$pssession_name = "GetActiveCopyLocation"

. $common_file_path

if (!(NewConnection $User $User_Pwd $pssession_name)) {
    return
}

try {
    $res = Invoke-Command -Session $Session -ScriptBlock {Get-MailboxDatabase -Identity $using:DatabaseName}
} catch {
    ClosePSSession $pssession_name
    return
}
# 显示主动数据库所在服务器
ClosePSSession $pssession_name
return [string]$res.Server
