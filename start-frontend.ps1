# Frontend başlatma scripti (Windows PowerShell)
Write-Host "🎬 Senaryo Yazım Aracı - Frontend başlatılıyor..." -ForegroundColor Cyan

Set-Location frontend

# Bağımlılıkları yükle
if (-not (Test-Path "node_modules")) {
    Write-Host "📦 Bağımlılıklar yükleniyor..." -ForegroundColor Yellow
    npm install
}

# Geliştirme sunucusunu başlat
Write-Host "🚀 Frontend sunucusu başlatılıyor (http://localhost:3000)..." -ForegroundColor Green
npm run dev
