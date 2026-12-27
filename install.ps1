$ErrorActionPreference = "Stop"
$dir = "$env:LOCALAPPDATA\Raqam"
New-Item -ItemType Directory -Force $dir | Out-Null
Invoke-WebRequest -UseBasicParsing "https://github.com/__REPO__/releases/latest/download/raqam-windows.exe" -OutFile "$dir\raqam.exe"
$path = [string][Environment]::GetEnvironmentVariable("Path", "User")
if (($path -split ";") -notcontains $dir) {
    [Environment]::SetEnvironmentVariable("Path", ($path.TrimEnd(";") + ";" + $dir).TrimStart(";"), "User")
}
Write-Host "Done. Open a new terminal and type: raqam"
