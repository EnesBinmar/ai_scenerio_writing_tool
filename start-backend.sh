#!/bin/bash

# Backend başlatma scripti
echo "🎬 Senaryo Yazım Aracı - Backend başlatılıyor..."

cd backend

# Virtual environment kontrolü
if [ ! -d "venv" ]; then
    echo "📦 Virtual environment oluşturuluyor..."
    python3 -m venv venv
fi

# Virtual environment aktifleştir
source venv/bin/activate

# Bağımlılıkları yükle
echo "📦 Bağımlılıklar yükleniyor..."
pip install -r requirements.txt

# Sunucuyu başlat
echo "🚀 Backend sunucusu başlatılıyor (http://localhost:8000)..."
uvicorn app.main:app --reload --port 8000
