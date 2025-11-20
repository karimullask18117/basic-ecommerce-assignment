<#
install_prereqs.ps1

Checks for and installs common developer tools on Windows using `winget`:
- Git
- Node.js (LTS)
- GitHub CLI (gh)

Run this script from the project root in an elevated PowerShell session if possible.
#>

function Has-Command($cmd) {
    $null -ne (Get-Command $cmd -ErrorAction SilentlyContinue)
}

Write-Host "Checking prerequisites..."

$needsWinget = $false
if (-not (Has-Command winget)) {
    Write-Warning "winget not found. This script can only auto-install if winget is available."
    $needsWinget = $true
}

if (-not (Has-Command git)) {
    if (-not $needsWinget) {
        Write-Host "Installing Git via winget..."
        winget install --id Git.Git -e --source winget
    } else {
        Write-Warning "Please install Git manually: https://git-scm.com/download/win"
    }
} else { Write-Host "Git already installed: $(git --version)" }

if (-not (Has-Command node)) {
    if (-not $needsWinget) {
        Write-Host "Installing Node.js (LTS) via winget..."
        winget install --id OpenJS.NodeJS.LTS -e --source winget
    } else {
        Write-Warning "Please install Node.js LTS manually: https://nodejs.org/"
    }
} else { Write-Host "Node already installed: $(node --version)" }

if (-not (Has-Command gh)) {
    if (-not $needsWinget) {
        Write-Host "Installing GitHub CLI (gh) via winget..."
        winget install --id GitHub.cli -e --source winget
    } else {
        Write-Warning "Please install GitHub CLI manually: https://cli.github.com/"
    }
} else { Write-Host "gh already installed: $(gh --version | Select-Object -First 1)" }

Write-Host "Prerequisite install step finished. Versions:"
if (Has-Command git) { git --version }
if (Has-Command node) { node --version; npm --version }
if (Has-Command gh) { gh --version }

Write-Host ""
Write-Host 'Next steps:'
Write-Host '- If you installed Git, configure it: git config --global user.name "Your Name" and git config --global user.email "you@example.com"'
Write-Host '- To push to GitHub: run the commands provided earlier to add remote and push the main branch.'
Write-Host '- To run frontend (optional): open the frontend folder and run: npm install then npm run dev.'

exit 0
