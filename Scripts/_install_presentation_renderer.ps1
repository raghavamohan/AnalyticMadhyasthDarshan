param(
    [string]$Profile = "libreoffice-production",
    [string]$CacheDirectory = "",
    [switch]$DownloadOnly
)

$ErrorActionPreference = "Stop"

$manifestPath = Join-Path $PSScriptRoot "presentation-pipeline.json"
$manifest = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
$renderer = $manifest.rendererProfiles.$Profile
if ($null -eq $renderer) {
    throw "Unknown presentation renderer profile: $Profile"
}
if ($renderer.engine -ne "libreoffice") {
    throw "Installer supports LibreOffice profiles only; $Profile uses $($renderer.engine)"
}
$urls = @(@($renderer.installer.url, $renderer.installer.archiveUrl) | Where-Object { $_ })
if (-not $urls -or -not $renderer.installer.sha256) {
    throw "Renderer profile $Profile has no pinned installer URLs/SHA-256"
}

if (-not $CacheDirectory) {
    $base = if ($env:RUNNER_TEMP) { $env:RUNNER_TEMP } else { [IO.Path]::GetTempPath() }
    $CacheDirectory = Join-Path $base "presentation-renderers"
}
$cache = [IO.Path]::GetFullPath($CacheDirectory)
New-Item -ItemType Directory -Force -Path $cache | Out-Null
$installer = Join-Path $cache "LibreOffice-$($renderer.version)-x86_64.msi"
$expected = $renderer.installer.sha256.ToLowerInvariant()

if (Test-Path -LiteralPath $installer) {
    $cached = (Get-FileHash -Algorithm SHA256 -LiteralPath $installer).Hash.ToLowerInvariant()
    if ($cached -ne $expected) {
        Remove-Item -LiteralPath $installer -Force
    }
}
if (-not (Test-Path -LiteralPath $installer)) {
    # The first address redirects to a mirror and serves the current release only;
    # the archive keeps every release. Try both twice: a second request can reach
    # another mirror. The checksum decides what is accepted, not the address.
    # Windows names the tool curl.exe; the tests also run on Linux, as curl.
    $curl = (Get-Command -Name curl.exe, curl -CommandType Application -ErrorAction SilentlyContinue |
        Select-Object -First 1).Source
    if (-not $curl) {
        throw "curl is needed to download LibreOffice"
    }
    $partial = "$installer.partial"
    $problems = @()
    foreach ($url in $urls + $urls) {
        Write-Host "Downloading pinned LibreOffice $($renderer.version) installer from $(([Uri]$url).Host)"
        try {
            # Give up on a server that stays below 500 kB/s for a minute, instead
            # of holding the job until it times out.
            $answer = & $curl --fail --location --silent --show-error --connect-timeout 30 `
                --speed-limit 500000 --speed-time 60 --write-out "%{http_code}" --output $partial $url
            if ($LASTEXITCODE -ne 0) {
                throw "download failed (HTTP $answer, curl exit code $LASTEXITCODE)"
            }
            $received = (Get-FileHash -Algorithm SHA256 -LiteralPath $partial).Hash.ToLowerInvariant()
            if ($received -eq $expected) {
                Move-Item -LiteralPath $partial -Destination $installer
                break
            }
            $problems += "${url}: SHA-256 $received"
        }
        catch {
            $problems += "${url}: $($_.Exception.Message)"
        }
        if (Test-Path -LiteralPath $partial) {
            Remove-Item -LiteralPath $partial -Force
        }
    }
    if (-not (Test-Path -LiteralPath $installer)) {
        throw "No address served the pinned LibreOffice installer:`n$($problems -join "`n")"
    }
}
$actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $installer).Hash.ToLowerInvariant()
if ($actual -ne $expected) {
    throw "LibreOffice installer SHA-256 mismatch: expected $expected, got $actual"
}
if ($DownloadOnly) {
    Write-Host "Verified the LibreOffice $($renderer.version) installer; not installing it"
    exit 0
}

$sofficeExe = Join-Path $env:ProgramFiles "LibreOffice\program\soffice.exe"
$soffice = Join-Path $env:ProgramFiles "LibreOffice\program\soffice.com"
$installedVersion = ""
if (Test-Path -LiteralPath $soffice) {
    $versionOutput = & $soffice --version
    if ($versionOutput -match "(\d+\.\d+\.\d+\.\d+)") {
        $installedVersion = $Matches[1]
    }
}
if ($installedVersion -ne $renderer.version) {
    $arguments = @(
        "/i",
        "`"$installer`"",
        "/qn",
        "/norestart",
        "ALLUSERS=1"
    )
    $process = Start-Process -FilePath "msiexec.exe" -ArgumentList $arguments `
        -Wait -PassThru -WindowStyle Hidden
    if ($process.ExitCode -notin @(0, 3010)) {
        throw "LibreOffice installer failed with exit code $($process.ExitCode)"
    }
}

if (-not (Test-Path -LiteralPath $sofficeExe) -or -not (Test-Path -LiteralPath $soffice)) {
    throw "LibreOffice executable/console launcher not found after installation"
}
$versionOutput = & $soffice --version
$versionMatch = [regex]::Match([string]$versionOutput, "(\d+\.\d+\.\d+\.\d+)")
if (-not $versionMatch.Success) {
    throw "Could not parse LibreOffice version: $versionOutput"
}
$actualVersion = $versionMatch.Groups[1].Value
if ($actualVersion -ne $renderer.version) {
    throw "Installed LibreOffice $actualVersion; profile requires $($renderer.version)"
}
Write-Host "Installed verified $Profile (LibreOffice $($renderer.version))"
