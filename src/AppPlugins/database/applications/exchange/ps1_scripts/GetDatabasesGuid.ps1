param (
    [string]$User="",
    [string]$User_pwd="",
    [string[]]$DatabasesName
)

$DATA_BACKUP_AGENT_HOME = (Get-ChildItem env:DATA_BACKUP_AGENT_HOME).Value
$Location = $DATA_BACKUP_AGENT_HOME + "\DataBackup\ProtectClient\Plugins\GeneralDBPlugin\bin\applications\exchange\ps1_scripts"
Set-Location -Path $Location
[string]$common_file_path = (Get-Location).Path + "\Common.ps1"
[string]$pssession_name = "GetDatabasesGuid"

# 引用Common.ps1
. $common_file_path

if ($null -eq $DatabasesName) {
    ClosePSSession $pssession_name
    return $False
}

# 建立连接
if (!(NewConnection $User $User_Pwd $pssession_name)) {
    return
}

$result = @{}
foreach ($db_name in $DatabasesName) {
    $db_detail = Invoke-Command -Session $Session -ScriptBlock {Get-MailboxDatabase -identity $using:db_name | Select-Object Guid}
    $Guid = [string]$db_detail.Guid
    if (!$?) {
        $Guid = ""
    }
    $result += @{
        $db_name = $Guid
    }
}
ClosePSSession $pssession_name
return $result | ConvertTo-Json -Compress