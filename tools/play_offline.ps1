<#
.SYNOPSIS
  Offline launcher for Beneath the Void / Dream-Weavers / Quantum Glitch.

.DESCRIPTION
  Blocks No Man's Sky from the network with per-exe Windows Firewall rules,
  verifies the block is really on, launches the game through Steam, waits until
  NMS.exe exits, then switches the block off again so you can play online.
  The block is lifted on normal exit, Ctrl+C, an error, or closing the window.

  Why firewall and not DNS/hosts: hosts edits are machine-wide (they would also
  affect other programs and need exact hostnames), the firewall rule only
  touches NMS.exe, and "Block" rules win over any hostname the game uses.

  Rules (created if missing): "BTV Block NMS - Out" and "BTV Block NMS - In".
  They sit disabled while you are not playing.

.PARAMETER DryRun   Print what would happen; change nothing, no admin needed.
.PARAMETER Status   Show rule state and exit.
.PARAMETER Cleanup  Disable the block rules and exit (use if a run was killed).
.PARAMETER NoLaunch Block and wait for you to start NMS yourself; Ctrl+C to end.
.PARAMETER GameExe  Full path to NMS.exe if auto-detection fails.
.PARAMETER StartTimeoutSec  How long to wait for NMS.exe to appear (default 300).
#>
[CmdletBinding()]
param(
    [switch]$DryRun,
    [switch]$Status,
    [switch]$Cleanup,
    [switch]$NoLaunch,
    [string]$GameExe,
    [int]$StartTimeoutSec = 300
)

$ErrorActionPreference = 'Stop'
$RuleOut = 'BTV Block NMS - Out'
$RuleIn  = 'BTV Block NMS - In'
$SteamAppId = 275850

function Say($m, $c = 'Gray') { Write-Host "[BTV] $m" -ForegroundColor $c }

function Test-Admin {
    ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).
        IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# Self-elevate (not for dry run / status, which only read).
if (-not $DryRun -and -not $Status -and -not (Test-Admin)) {
    Say 'Needs admin to change firewall rules; re-launching elevated...' Yellow
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    foreach ($k in 'Cleanup', 'NoLaunch') { if ($PSBoundParameters[$k]) { $argList += "-$k" } }
    if ($GameExe) { $argList += @('-GameExe', "`"$GameExe`"") }
    $argList += @('-StartTimeoutSec', $StartTimeoutSec)
    Start-Process powershell.exe -Verb RunAs -ArgumentList $argList
    exit 0
}

function Find-GameExe {
    if ($GameExe) { if (Test-Path $GameExe) { return (Resolve-Path $GameExe).Path } else { throw "GameExe not found: $GameExe" } }
    $steam = $null
    foreach ($k in 'HKLM:\SOFTWARE\WOW6432Node\Valve\Steam', 'HKCU:\Software\Valve\Steam') {
        $p = Get-ItemProperty $k -ErrorAction SilentlyContinue
        if ($p) { $steam = if ($p.InstallPath) { $p.InstallPath } else { $p.SteamPath }; if ($steam) { break } }
    }
    $libs = @()
    if ($steam) {
        $libs += $steam
        $vdf = Join-Path $steam 'steamapps\libraryfolders.vdf'
        if (Test-Path $vdf) {
            foreach ($m in [regex]::Matches((Get-Content $vdf -Raw), '"path"\s+"([^"]+)"')) { $libs += ($m.Groups[1].Value -replace '\\\\', '\') }
        }
    }
    foreach ($l in $libs) {
        $exe = Join-Path $l "steamapps\common\No Man's Sky\Binaries\NMS.exe"
        if (Test-Path $exe) { return $exe }
    }
    throw "Could not find NMS.exe. Re-run with -GameExe 'D:\...\No Man''s Sky\Binaries\NMS.exe'"
}

function Get-SteamOffline {
    # Informational: Steam's own Offline Mode flag for the last user.
    try {
        $p = Get-ItemProperty 'HKCU:\Software\Valve\Steam' -ErrorAction Stop
        $vdf = Join-Path $p.SteamPath 'config\loginusers.vdf'
        $txt = Get-Content $vdf -Raw

        $m = [regex]::Match($txt, '(?s)"[0-9]{17}"\s*\{(?:(?!\}).)*?"MostRecent"\s+"1"(?:(?!\}).)*?\}')
        if ($m.Success -and $m.Value -match '"WantsOfflineMode"\s+"1"') { return $true }
        if ($m.Success) { return $false }
    } catch {}
    return $null
}

function Show-Rules {
    foreach ($n in $RuleOut, $RuleIn) {
        $r = Get-NetFirewallRule -DisplayName $n -ErrorAction SilentlyContinue
        if ($r) { Say ("{0}: Enabled={1} Action={2} Direction={3}" -f $n, $r.Enabled, $r.Action, $r.Direction) }
        else    { Say "$n: (not created yet)" }
    }
}

function Ensure-Rules($exe) {
    foreach ($spec in @(@($RuleOut, 'Outbound'), @($RuleIn, 'Inbound'))) {
        $name, $dir = $spec
        $r = Get-NetFirewallRule -DisplayName $name -ErrorAction SilentlyContinue
        if ($r) {
            $app = ($r | Get-NetFirewallApplicationFilter).Program
            if ($app -ne $exe -or $r.Action -ne 'Block' -or "$($r.Direction)" -ne $dir) {
                Say "Rule '$name' is wrong (program/action/direction); recreating." Yellow
                $r | Remove-NetFirewallRule; $r = $null
            }
        }
        if (-not $r) {
            Say "Creating rule '$name'."
            New-NetFirewallRule -DisplayName $name -Direction $dir -Action Block -Program $exe `
                -Profile Any -Enabled False -Description 'Beneath the Void offline launcher. Enabled only while playing.' | Out-Null
        }
    }
}

function Set-Block([bool]$on) {
    $state = if ($on) { 'True' } else { 'False' }
    # Also covers older manual rules named "BTV Block NMS*".
    Get-NetFirewallRule -DisplayName 'BTV Block NMS*' -ErrorAction SilentlyContinue | Set-NetFirewallRule -Enabled $state
}

function Test-BlockOn {
    foreach ($n in $RuleOut, $RuleIn) {
        $r = Get-NetFirewallRule -DisplayName $n -ErrorAction SilentlyContinue
        if (-not $r -or "$($r.Enabled)" -ne 'True' -or "$($r.Action)" -ne 'Block') { return $false }
    }
    return $true
}

# ---- Status / Cleanup / DryRun ----
if ($Status) { Show-Rules; $o = Get-SteamOffline; Say "Steam Offline Mode: $(if ($null -eq $o) {'unknown'} else {$o})"; exit 0 }

if ($Cleanup) {
    Set-Block $false
    Show-Rules
    Say 'Block lifted. Online play is allowed again.' Green
    Read-Host 'Press Enter to close'
    exit 0
}

$exe = Find-GameExe
Say "NMS.exe: $exe"

if ($DryRun) {
    Say 'DRY RUN: nothing will be changed.' Yellow
    Say "Would create/verify rules '$RuleOut' and '$RuleIn' (Block, Program=NMS.exe, Profile=Any)."
    Say 'Would enable them and verify both are enabled before launching.'
    Say $(if ($NoLaunch) { 'Would wait for you to start NMS (no launch).' } else { "Would launch steam://rungameid/$SteamAppId" })
    Say 'Would wait for NMS.exe to exit, then disable the rules (also on Ctrl+C / error / window close).'
    Show-Rules
    $o = Get-SteamOffline
    Say "Steam Offline Mode: $(if ($null -eq $o) {'unknown'} else {$o})"
    exit 0
}

# ---- Real run ----
$script:lifted = $false
function Lift-Block {
    if ($script:lifted) { return }
    try {
        Set-Block $false
        $script:lifted = $true
        Say 'Block lifted. Online play is allowed again.' Green
    } catch { Say "FAILED to lift block: $_  (run: tools\play_offline.cmd -Cleanup)" Red }
}
# Closing the console window skips finally; this event still fires.
Register-EngineEvent -SourceIdentifier PowerShell.Exiting -Action { try { Get-NetFirewallRule -DisplayName 'BTV Block NMS*' | Set-NetFirewallRule -Enabled False } catch {} } | Out-Null

try {
    if (Get-Process NMS -ErrorAction SilentlyContinue) { throw 'NMS is already running. Quit it first so the block applies from the start.' }
    Ensure-Rules $exe
    Set-Block $true
    if (-not (Test-BlockOn)) { throw 'Firewall rules are NOT active after enabling. Refusing to launch.' }
    Say 'Network block ACTIVE for NMS.exe (in + out).' Green

    $o = Get-SteamOffline
    if ($o -eq $false) { Say 'Steam is NOT in Offline Mode. Recommended: Steam > Go Offline (the firewall block still applies either way).' Yellow }
    elseif ($null -eq $o) { Say 'Could not read Steam Offline Mode setting.' Yellow }
    else { Say 'Steam Offline Mode: on.' }

    if (-not $NoLaunch) { Say 'Launching No Man''s Sky via Steam...'; Start-Process "steam://rungameid/$SteamAppId" }
    else { Say 'Start No Man''s Sky yourself now.' }

    Say "Waiting for NMS.exe (up to $StartTimeoutSec s)..."
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $p = $null
    while (-not $p -and $sw.Elapsed.TotalSeconds -lt $StartTimeoutSec) {
        Start-Sleep -Seconds 2
        $p = Get-Process NMS -ErrorAction SilentlyContinue | Select-Object -First 1
    }
    if (-not $p) { throw 'NMS.exe never started.' }
    Say 'NMS is running. Have fun; the block lifts when you quit the game.' Green
    while (Get-Process NMS -ErrorAction SilentlyContinue) {
        if (-not (Test-BlockOn)) { Say 'WARNING: block rules were switched off while playing! Re-enabling.' Red; Set-Block $true }
        Start-Sleep -Seconds 5
    }
    Say 'NMS has exited.'
}
catch { Say "ERROR: $_" Red }
finally {
    Lift-Block
    Read-Host 'Press Enter to close'
}
