<#
Safe helper: rename a stray D:\npm installation and remove it from User PATH.

Usage (PowerShell):
  ./scripts/fix-npm-path.ps1

What it does:
  - If D:\npm exists, renames it to D:\npm.bak.TIMESTAMP (safe rollback)
  - If D:\npm.cmd exists, renames it to D:\npm.cmd.bak.TIMESTAMP
  - Removes exact 'D:\npm' path entries from the User PATH environment variable
  - Prints `where.exe npm`, `node -v` and tries `npm -v` after the change
#>

Write-Host "Starting safe npm PATH fixer..."

$npmDir = 'D:\npm'
$npmCmd = 'D:\npm.cmd'

function SafeRename($path) {
    if (Test-Path $path) {
        $ts = (Get-Date).ToString('yyyyMMdd_HHmmss')
        $dest = "$path.bak.$ts"
        Write-Host "Renaming $path -> $dest"
        try { Rename-Item -Path $path -NewName $dest -ErrorAction Stop }
        catch { Write-Warning ("Failed to rename {0}: {1}" -f $path, $_) }
    } else {
        Write-Host "$path not found; skipping rename."
    }
}

SafeRename $npmDir
SafeRename $npmCmd

function RemoveUserPathEntry($entry) {
    $old = [Environment]::GetEnvironmentVariable('PATH','User')
    if (-not $old) { return }
    $parts = $old -split ';' | ForEach-Object { $_.Trim() } | Where-Object { $_ -ne '' }
    $filtered = $parts | Where-Object { $_ -ne $entry -and $_ -ne ($entry + '\\') }
    if ($filtered.Count -ne $parts.Count) {
        $new = $filtered -join ';'
        [Environment]::SetEnvironmentVariable('PATH', $new, 'User')
        Write-Host "Removed '$entry' from User PATH."
    } else {
        Write-Host "No User PATH entry matching '$entry' found."
    }
}

RemoveUserPathEntry $npmDir

Write-Host "Please close and re-open your PowerShell after running this script to pick up PATH changes."

Write-Host "Current resolution for npm/node:"
try { & where.exe npm 2>$null | ForEach-Object { Write-Host (" where.exe -> {0}" -f $_) } } catch {}
try { Write-Host "node: $(node -v 2>$null)" } catch {}
try { Write-Host "npm: $(npm -v 2>$null)" } catch { Write-Warning "npm still failing to run (this is expected until PATH refresh)." }

Write-Host "Done. If npm still points to D:\npm after reopening the shell, remove any remaining D:\npm entries from Machine PATH (requires admin)."
