param (
    [string]$User="",
    [string]$User_pwd="",
    [string]$DatabaseName=""
)

<# 
    功能：查询当前服务器上某数据库是否解挂载 
    返回值：查询不到数据库和非dismounted状态都会返回False
#>

$DATA_BACKUP_AGENT_HOME = (Get-ChildItem env:DATA_BACKUP_AGENT_HOME).Value
$Location = $DATA_BACKUP_AGENT_HOME + "\DataBackup\ProtectClient\Plugins\GeneralDBPlugin\bin\applications\exchange\ps1_scripts"
Set-Location -Path $Location
[string]$common_file_path = (Get-Location).Path + "\Common.ps1"
[string]$ExchangeHost = hostname
[string]$pssession_name = "IsDatabaseDismounted"

# 引用Common.ps1
. $common_file_path

if (!(NewConnection $User $User_Pwd $pssession_name)) {
    return $False
}

try {
    $db_copy_name = $DatabaseName + "\" + $ExchangeHost
    $db_status = Invoke-Command -Session $Session -ScriptBlock {Get-MailboxDatabaseCopyStatus -identity $using:db_copy_name}
    if ($db_status.Status -ne "Dismounted") {
        return $false
    }
} catch {
    ClosePSSession $pssession_name
    return $false
}
ClosePSSession $pssession_name
return  $true
