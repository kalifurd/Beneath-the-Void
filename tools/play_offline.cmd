@echo off
rem Double-click launcher: blocks NMS from the network, starts the game, lifts the block when you quit.
rem Options (passed through): -DryRun  -Status  -Cleanup  -NoLaunch  -GameExe "path"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0play_offline.ps1" %*
