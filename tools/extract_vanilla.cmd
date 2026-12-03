@echo off
rem Copies the vanilla tables (loc, products, rewards, base-building parts) the Polo mod needs into C:\NMS\vanilla and
rem decompiles them. Only reads the game's PCBANKS; writes nothing to the game.
setlocal
set "BANKS=C:\Program Files (x86)\Steam\steamapps\common\No Man's Sky\GAMEDATA\PCBANKS"
set "HGPAK=C:\NMS\tools\AMUMSS\MODBUILDER\hgpaktool.exe"
set "MBINC=C:\NMS\tools\MBINCompiler\MBINCompiler.exe"
set "OUT=C:\NMS\vanilla"

"%HGPAK%" -U -f "*language/nms_loc1_english.mbin" -f "*metadata/reality/tables/nms_reality_gcproducttable.mbin" -f "*metadata/reality/tables/rewardtable.mbin" -f "*metadata/reality/tables/*basebuilding*table.mbin" -O "%OUT%" "%BANKS%"
"%MBINC%" "%OUT%"
echo.
echo Files now in %OUT%:
dir /s /b "%OUT%"
pause
