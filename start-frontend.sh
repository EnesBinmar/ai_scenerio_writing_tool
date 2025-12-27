#!/bin/bash

# Frontend başlatma scripti
echo "🎬 Senaryo Yazım Aracı - Frontend başlatılıyor..."

cd frontend

# Bağımlılıkları yükle
if [ ! -d "node_modules" ]; then
    echo "📦 Bağımlılıklar yükleniyor..."
    npm install
fi

# Geliştirme sunucusunu başlat
echo "🚀 Frontend sunucusu başlatılıyor (http://localhost:3000)..."
npm run dev
