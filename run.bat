@echo off
setlocal

if "%~1"=="" goto usage

if /I "%~1"=="assemble" (
    python -m src.assembler %2 %3 %4 %5 %6 %7 %8 %9
    goto end
)

if /I "%~1"=="run" (
    python -m src.interpreter %2 %3 %4 %5 %6 %7 %8 %9
    goto end
)

if /I "%~1"=="test" (
    python -m unittest discover -s tests -t . -v
    goto end
)

:usage
echo Usage: run.bat {assemble^|run^|test} [args...]
exit /b 1

:end
endlocal
