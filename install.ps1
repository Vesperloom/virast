# VIRAST installer for Windows (PowerShell).
#   irm https://raw.githubusercontent.com/Vesperloom/virast/main/install.ps1 | iex
$ErrorActionPreference = "Stop"
Write-Host "Installing VIRAST - the open-source AI clipper for RTL languages"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python 3.10+ is required: https://www.python.org/downloads/"
    exit 1
}
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "FFmpeg not found. Install it with: winget install Gyan.FFmpeg"
}

python -m pip install --upgrade "virast[transcribe] @ git+https://github.com/Vesperloom/virast.git"

Write-Host "Done. Try it:"
Write-Host "   virast auto your-long-video.mp4 --language fa"
