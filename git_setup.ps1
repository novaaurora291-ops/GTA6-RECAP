$ErrorActionPreference = "Continue"
Set-Location D:\GTA6_Recap
if (-not (Test-Path .git)) { git init -b main }
git remote remove origin 2>$null
git remote add origin https://github.com/novaaurora291-ops/GTA6-RECAP.git
git config user.name "GTA6 Recap PC"
git config user.email "novaaurora291-ops@users.noreply.github.com"
git fetch origin 2>&1 | Out-File -Encoding utf8 git_setup.log
git checkout -B main --track origin/main 2>&1 | Out-File -Append -Encoding utf8 git_setup.log
git status --short 2>&1 | Out-File -Append -Encoding utf8 git_setup.log
"SETUP_DONE" | Out-File -Append -Encoding utf8 git_setup.log
