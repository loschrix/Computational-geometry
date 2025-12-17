# Skrypt do kompilacji LaTeX do PDF
# Użycie: .\compile.ps1 lub kliknij prawym i wybierz "Uruchom za pomocą programu PowerShell"

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Kompilacja zborowska_1_spr.tex" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Pierwsza kompilacja
Write-Host "[1/2] Pierwsza kompilacja..." -NoNewline
pdflatex -interaction=batchmode zborowska_1_spr.tex | Out-Null

# Druga kompilacja (dla referencji)
Write-Host "[2/2] Druga kompilacja (referencje)..." -NoNewline
pdflatex -interaction=batchmode zborowska_1_spr.tex | Out-Null

# Wyciągnij liczbę stron z log przed usunięciem
$pages = 0
if (Test-Path zborowska_1_spr.log) {
    $pdfContent = Get-Content zborowska_1_spr.log -Raw
    if ($pdfContent -match 'Output written on zborowska_1_spr\.pdf \((\d+) pages') {
        $pages = [int]$matches[1]
    }
}

# Usuń pliki pomocnicze
Write-Host "`nUsuwanie plików pomocniczych..." -NoNewline
Remove-Item *.aux, *.log, *.out, *.toc -ErrorAction SilentlyContinue

# Pokaż informacje o wygenerowanym PDF
Write-Host "`n========================================" -ForegroundColor Green
Write-Host "  PDF WYGENEROWANY POMYŚLNIE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

if (Test-Path zborowska_1_spr.pdf) {
    $pdf = Get-Item zborowska_1_spr.pdf
    
    # Pokaż liczbę stron
    if ($pages -gt 0) {
        $pageColor = if ($pages -le 10) { "Green" } else { "Red" }
        Write-Host "`nLiczba stron: " -NoNewline
        Write-Host $pages -ForegroundColor $pageColor -NoNewline
        Write-Host " / 10 (limit)" -NoNewline
        if ($pages -le 10) {
            Write-Host " ✓" -ForegroundColor Green
        } else {
            Write-Host " ✗ PRZEKROCZONO LIMIT!" -ForegroundColor Red
        }
    }
    
    Write-Host "Rozmiar: $([math]::Round($pdf.Length/1MB, 2)) MB"
    Write-Host "Ścieżka: $($pdf.FullName)"
    Write-Host "Data: $($pdf.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))"
}

Write-Host "`n========================================`n" -ForegroundColor Cyan

# Poczekaj na naciśnięcie klawisza (jeśli uruchomiono przez double-click)
if ($Host.Name -eq "ConsoleHost") {
    Write-Host "Naciśnij dowolny klawisz, aby zamknąć..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}
