param(
    [switch]$Api,
    [switch]$SkipLmStudio
)

$ErrorActionPreference = "Stop"

$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$backendScript = Join-Path $PSScriptRoot "start_search_backend.ps1"

function Write-Step {
    param([string]$Message)
    Write-Host "[local-realtime-search] $Message" -ForegroundColor Cyan
}

function Find-LmStudio {
    $candidates = @(
        (Join-Path $env:LOCALAPPDATA "Programs\LM Studio\LM Studio.exe"),
        (Join-Path $env:LOCALAPPDATA "LM Studio\LM Studio.exe"),
        (Join-Path $env:ProgramFiles "LM Studio\LM Studio.exe")
    )

    if (${env:ProgramFiles(x86)}) {
        $candidates += Join-Path ${env:ProgramFiles(x86)} "LM Studio\LM Studio.exe"
    }

    return $candidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
}

try {
    Set-Location $projectRoot
    Write-Step "Starting Docker Desktop and the local SearXNG backend."

    if ($Api) {
        & $backendScript -Api
    } else {
        & $backendScript
    }

    if ($LASTEXITCODE -ne 0) {
        throw "The backend startup script exited with code $LASTEXITCODE."
    }

    if (-not $SkipLmStudio) {
        $lmStudioRunning = @(Get-Process -Name "LM Studio" -ErrorAction SilentlyContinue).Count -gt 0
        if ($lmStudioRunning) {
            Write-Step "LM Studio is already running."
        } else {
            $lmStudioPath = Find-LmStudio
            if ($lmStudioPath) {
                Write-Step "Opening LM Studio."
                Start-Process -FilePath $lmStudioPath
            } else {
                Write-Warning "LM Studio was not found. The search backend is ready; open LM Studio manually."
            }
        }
    }

    Write-Host ""
    Write-Host "Ready:" -ForegroundColor Green
    Write-Host "  SearXNG: http://127.0.0.1:8080"
    if ($Api) {
        Write-Host "  API/UI:  http://127.0.0.1:8787"
    }
    Write-Host "  LM Studio keeps using the model you loaded; this launcher never changes it."
    exit 0
} catch {
    Write-Error "Startup failed: $($_.Exception.Message)"
    exit 1
}
