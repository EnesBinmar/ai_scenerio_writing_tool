# Senaryo Yazım Aracı - LLM Destekli

Yapay zeka destekli senaryo yazım aracı. Fine-tune edilmiş LLM modeli ile:

- **Sayfa Özeti**: Yazılan senaryonun mevcut sayfasının özetini sunar
- **Genel Senaryo Özeti**: Tüm yazılmış scriptlerin genel özetini verir
- **Yazım Önerisi**: Kullanıcının girdisinin devamı için akışa uygun öneriler sunar

## 🚀 Hızlı Başlangıç

### Gereksinimler
- Python 3.10+
- Node.js 18+
- npm veya yarn

### Kurulum

#### Windows PowerShell

```powershell
# Backend'i başlat
.\start-backend.ps1

# Yeni terminal'de frontend'i başlat
.\start-frontend.ps1
```

#### Linux/Mac

```bash
# Backend'i başlat
bash start-backend.sh

# Yeni terminal'de frontend'i başlat
bash start-frontend.sh
```

### Manuel Kurulum

#### Backend (FastAPI)

```bash
cd backend

# Virtual environment oluştur
python -m venv venv

# Aktifleştir
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Bağımlılıkları yükle
pip install -r requirements.txt

# Başlat
uvicorn app.main:app --reload --port 8000
```

Backend: http://localhost:8000  
API Docs: http://localhost:8000/docs

#### Frontend (React + Vite)

```bash
cd frontend

# Bağımlılıkları yükle
npm install

# Başlat
npm run dev
```

Frontend: http://localhost:3000

## 🎬 Kullanım

1. Uygulamayı açtığınızda senaryo şablonlarından birini seçin:
   - **Drama**: Duygusal ve derinlikli hikayeler için
   - **Komedi**: Eğlenceli ve komik senaryolar için
   - **Gerilim**: Heyecan verici ve gizemli hikayeler için

2. Sol panelde AI asistan kartlarını göreceksiniz:
   - **Genel Özet**: Tüm senaryonun özeti
   - **Sayfa Özeti**: Mevcut sayfanın özeti
   - **Yazım Önerisi**: AI'ın sunduğu devam önerileri

3. Sağ tarafta senaryo editörü bulunur:
   - Sol kısımda şablon referansı
   - Sağ kısımda yazım alanı
   - Sayfalar arası geçiş için okları kullanın

4. "Analiz Et" butonuna tıklayarak AI'dan analiz alın
5. "Kaydet" butonuyla çalışmanızı kaydedin

## 🤖 LLM Modeli

Uygulama varsayılan olarak Hugging Face'den `gpt2` modelini kullanır. Kendi fine-tune edilmiş modelinizi kullanmak için:

1. `backend/app/llm_service.py` dosyasını açın
2. `LLMService` sınıfındaki `model_name` parametresini değiştirin:

```python
def __init__(self, model_name: str = "your-model-name"):
    ...
```

### Fine-tuning için Öneriler

Senaryo yazımı için model fine-tune etmek istiyorsanız:

1. Türkçe senaryo veri seti toplayın
2. Veri setini uygun formatta hazırlayın (prompt-completion çiftleri)
3. Hugging Face Transformers veya OpenAI API kullanarak fine-tune edin
4. Modeli kaydedin ve `llm_service.py`'de yükleyin

## 📋 API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/templates` | GET | Tüm şablonları listele |
| `/templates/{id}` | GET | Belirli şablonu getir |
| `/scenarios/create` | POST | Yeni senaryo oluştur |
| `/scenarios/{id}` | GET | Senaryo detaylarını getir |
| `/scenarios/{id}/update-script` | POST | Script güncelle |
| `/ai/analyze` | POST | AI analizi al |
| `/ai/quick-summary/{id}/{page}` | GET | Hızlı özet al |

## 🛠 Teknolojiler

### Backend
- **FastAPI**: Modern, hızlı Python web framework
- **Pydantic**: Veri validasyonu
- **Transformers**: Hugging Face LLM kütüphanesi
- **PyTorch**: Deep learning framework

### Frontend
- **React 18**: UI kütüphanesi
- **Vite**: Hızlı build tool
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client
- **Lucide React**: İkon kütüphanesi

## 📝 Lisans

MIT License

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request açın
