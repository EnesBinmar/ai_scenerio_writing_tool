# Backend başlatma scripti (Windows PowerShell)
Write-Host "Backend baslatiliyor..." -ForegroundColor Cyan

Set-Location backend

# Virtual environment kontrolü
if (-not (Test-Path "venv")) {
    Write-Host "Virtual environment olusturuluyor..." -ForegroundColor Yellow
    python -m venv venv
}

# Virtual environment aktifleştir
Write-Host "Virtual environment aktiflestirilyor..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

# Bağımlılıkları yükle
Write-Host "Bagimlilklar yukleniyor..." -ForegroundColor Yellow
pip install -r requirements.txt

# Sunucuyu başlat
Write-Host "Backend sunucusu baslatiliyor (http://localhost:8000)..." -ForegroundColor Green
uvicorn app.main:app --reload --port 8000
