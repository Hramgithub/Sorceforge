<#
  Art review of one group of books by Codex (owner 2026-12-07). Same lean run as pipeline/translate/codex_translate.ps1.
  pwsh -NoProfile -File pipeline/art/codex_review.ps1 -Group g1 -Books "book-a, book-b" [-DryRun]
#>
param(
    [Parameter(Mandatory)] [string]$Group,
    [Parameter(Mandatory)] [string]$Books,
    [string]$Template = 'codex_review.md',   # codex_orient.md — check of picture orientation (skill kb-art, §6)
    [string]$Model = 'gpt-6.2-sol',
    [string]$Effort,
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$OutputEncoding = [Text.Encoding]::UTF8
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$out = Join-Path $root '.cache\codex'
New-Item -ItemType Directory -Force $out, (Join-Path $root '.cache\art-review\crops'), (Join-Path $root '.cache\art-orient\crops') | Out-Null
$prompt = (Get-Content -LiteralPath (Join-Path $PSScriptRoot $Template) -Raw -Encoding UTF8).Replace('{BOOKS}', $Books).Replace('{GROUP}', $Group)
$name = "art-$([IO.Path]::GetFileNameWithoutExtension($Template) -replace '^codex_','')-$Group"
[IO.File]::WriteAllText((Join-Path $out "$name.prompt.md"), $prompt, [Text.UTF8Encoding]::new($false))
if ($DryRun) { "промпт: $out\$name.prompt.md"; exit 0 }

$candidates = @(
    Get-ChildItem "$env:LOCALAPPDATA\OpenAI\Codex\bin" -Recurse -Filter codex.exe -ErrorAction SilentlyContinue
    Get-Item "$env:LOCALAPPDATA\Programs\OpenAI\Codex\bin\codex.exe" -ErrorAction SilentlyContinue
    Get-Command codex -CommandType Application -ErrorAction SilentlyContinue | ForEach-Object { Get-Item $_.Source }
) | Where-Object { $_ }
if (-not $candidates) { throw 'codex.exe не найден' }
function Get-CodexVersion($exe) {
    $v = (& $exe --version 2>$null) -replace '^codex-cli\s+', ''
    try { [version](($v -split '-')[0]) } catch { [version]'0.0' }
}
$codex = $candidates | Sort-Object FullName -Unique | Sort-Object { Get-CodexVersion $_.FullName }, LastWriteTime -Descending | Select-Object -First 1
$log = Join-Path $out "$name-$(Get-Date -Format 'yyyyMMdd-HHmmss').log"
$report = Join-Path $out "$name.final.md"
$a = @('exec', '--json', '--skip-git-repo-check', '--color', 'never', '-s', 'workspace-write', '-c', 'approval_policy="never"', '-C', $root, '-o', $report)
$a += @('--disable', 'memories', '-c', 'web_search="disabled"', '-c', 'notify=[]')
$py = (Get-Command python -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1).Source
$extra = @($(if ($py) { Split-Path $py }), $(if ($py) { Join-Path (Split-Path $py) 'Scripts' })) + ($env:PATH -split ';') |
    Where-Object { $_ -and $_ -notmatch "'" } | Select-Object -Unique
$a += @('-c', "shell_environment_policy.set.PATH='$($extra -join ';')'")
foreach ($s in 'node_repl', 'filesystem', 'microsoft-docs') { $a += @('-c', "mcp_servers.$s.enabled=false") }
foreach ($p in 'documents@openai-primary-runtime', 'spreadsheets@openai-primary-runtime', 'presentations@openai-primary-runtime',
    'pdf@openai-primary-runtime', 'computer-use@openai-bundled', 'visualize@openai-bundled', 'browser@openai-bundled',
    'template-creator@openai-primary-runtime', 'codex-app-tools@openai-bundled', 'unified-computer-use@openai-bundled', 'plan@openai-bundled') {
    $a += @('-c', "plugins.`"$p`".enabled=false")
}
if ($Model) { $a += @('-m', $Model) }
if ($Effort) { $a += @('-c', "model_reasoning_effort=`"$Effort`"") }
$a += '-'
"codex $(Get-CodexVersion $codex.FullName): $name ($Books); лог $log"
$started = Get-Date
$prompt | & $codex.FullName @a *> $log
$code = $LASTEXITCODE
"codex завершился с кодом $code за $([int]((Get-Date) - $started).TotalMinutes) мин"
$in = 0; $o = 0
foreach ($line in Get-Content -LiteralPath $log -Encoding UTF8) {
    if ($line -like '{"type":"turn.completed"*') { $u = ($line | ConvertFrom-Json).usage; $in += $u.input_tokens; $o += $u.output_tokens + $u.reasoning_output_tokens }
    elseif ($line -match 'not supported|usage limit|rate limit|ERROR') { "  ! $($line.Substring(0, [Math]::Min(200, $line.Length)))" }
}
"токены Codex: вход $in, выход $o"
exit $code
