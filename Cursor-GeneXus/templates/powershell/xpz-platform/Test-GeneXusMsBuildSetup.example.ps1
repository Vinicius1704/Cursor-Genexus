<#
Sanitized template for probing GeneXus MSBuild/headless availability.
This is not an official workspace command yet.
#>

param(
    [string] $GeneXusInstallRoot,
    [string] $MsBuildPath
)

$candidates = @()
if ($MsBuildPath) {
    $candidates += $MsBuildPath
}
if ($GeneXusInstallRoot) {
    $candidates += (Join-Path -Path $GeneXusInstallRoot -ChildPath "MSBuild.exe")
}

foreach ($candidate in $candidates) {
    if (Test-Path -LiteralPath $candidate) {
        Write-Output "MSBUILD_CANDIDATE_FOUND: $candidate"
    }
}

if ($candidates.Count -eq 0) {
    Write-Output "MSBUILD_CANDIDATE_UNKNOWN: pass explicit sanitized paths when adapting this template"
}
