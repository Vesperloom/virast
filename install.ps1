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

python -m pip install --timeout 120 --retries 10 --upgrade "virast[transcribe] @ git+https://github.com/Vesperloom/virast.git"
if ($LASTEXITCODE -ne 0) {
    Write-Host "Install failed (often a dropped download). Check your connection and run the installer again - pip reuses what it already downloaded."
    exit 1
}

# Microsoft Store Python installs scripts outside PATH; add the user Scripts dir.
$scripts = Join-Path (Split-Path (python -m site --user-site)) "Scripts"
$userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
if ($userPath -notlike "*$scripts*") {
    [Environment]::SetEnvironmentVariable('Path', ($userPath.TrimEnd(';') + ';' + $scripts), 'User')
    Write-Host "Added $scripts to your PATH. Open a new terminal to use 'virast'."
}

Write-Host "Done. Try it:"
Write-Host "   virast auto your-long-video.mp4 --language fa"
