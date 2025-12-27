# 🎬 Senaryo Yazım Modeli - Fine-tuning

Bu klasör, senaryo yazımı için GPT-2 tabanlı bir modeli fine-tune etmek için gerekli dosyaları içerir.

## 📁 Dosya Yapısı

```
training/
├── fine_tune.py          # Ana eğitim scripti
├── prepare_data.py       # Veri seti hazırlama
├── requirements.txt      # Python bağımlılıkları
├── data/
│   ├── sample_scenarios.jsonl    # Örnek veri seti
│   └── custom_scenarios/         # Kendi verileriniz için
└── senaryo-model/               # Eğitilmiş model (eğitim sonrası)
```

## 🚀 Hızlı Başlangıç

### 1. Ortamı Hazırla

```bash
cd training

# Virtual environment oluştur
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate  # Windows

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### 2. Veri Setini Hazırla

```bash
# Temel veri setini oluştur
python prepare_data.py
```

### 3. Modeli Eğit

```bash
# Varsayılan ayarlarla eğit
python fine_tune.py

# Özelleştirilmiş eğitim
python fine_tune.py \
    --model_name gpt2 \
    --data_path data/training_data.jsonl \
    --output_dir ./senaryo-model \
    --epochs 5 \
    --batch_size 4 \
    --learning_rate 5e-5
```

### 4. Eğitilmiş Modeli Kullan

Eğitim tamamlandıktan sonra, `backend/app/llm_service.py` dosyasını güncelleyin:

```python
def __init__(self, model_name: str = "../training/senaryo-model"):
```

## 📊 Veri Seti Formatı

Veri seti JSONL formatında olmalıdır. Her satır bir JSON objesi:

```json
{"prompt": "Görev açıklaması", "completion": "Beklenen çıktı"}
```

### Örnek Görev Türleri:

1. **Sayfa Özeti:**
```json
{"prompt": "Bu sayfanın özetini yaz:\n[senaryo metni]", "completion": "Özet metni"}
```

2. **Yazım Önerisi:**
```json
{"prompt": "Devamını öner:\n[mevcut metin]", "completion": "Devam metni"}
```

3. **Diyalog:**
```json
{"prompt": "Diyalog yaz: [durum]", "completion": "KARAKTER1\nReplik\n\nKARAKTER2\nReplik"}
```

## 🔧 Kendi Verilerinizi Ekleme

1. `data/custom_scenarios/` klasörü oluşturun
2. Senaryo dosyalarınızı ekleyin (.txt veya .json)
3. `python prepare_data.py` çalıştırın

### TXT Format:
```
İÇ. MEKAN - GÜNDÜZ

Sahne açıklaması...

KARAKTER
Diyalog...

---

İÇ. BAŞKA MEKAN - GECE

Sonraki sahne...
```

### JSON Format:
```json
[
  {"prompt": "görev", "completion": "yanıt"},
  {"prompt": "görev2", "completion": "yanıt2"}
]
```

## ⚙️ Eğitim Parametreleri

| Parametre | Varsayılan | Açıklama |
|-----------|------------|----------|
| `--model_name` | gpt2 | Baz model |
| `--epochs` | 3 | Eğitim epoch sayısı |
| `--batch_size` | 4 | Batch boyutu |
| `--learning_rate` | 5e-5 | Öğrenme oranı |
| `--max_length` | 512 | Maksimum token |

### GPU Olmadan Eğitim

GPU yoksa eğitim CPU üzerinde yapılır (daha yavaş):
- Batch size'ı düşürün: `--batch_size 1`
- Epoch sayısını azaltın: `--epochs 2`

## 📈 Eğitim İzleme

TensorBoard ile eğitimi izleyin:

```bash
tensorboard --logdir senaryo-model/logs
```

Tarayıcıda: http://localhost:6006

## 🎯 Kaliteli Sonuçlar İçin

1. **Daha fazla veri:** En az 100-500 örnek önerilir
2. **Çeşitlilik:** Farklı türlerde örnekler ekleyin
3. **Kalite:** Örneklerin dilbilgisi doğru olmalı
4. **Tutarlılık:** Format tutarlı olmalı

## 🔄 Model Güncelleme

Yeni verilerle modeli güncellemek için:

```bash
# Yeni verileri ekle
python prepare_data.py

# Mevcut modelden devam et
python fine_tune.py \
    --model_name ./senaryo-model \
    --epochs 2
```

## 🐛 Sorun Giderme

**CUDA out of memory:**
- Batch size düşürün
- Max length azaltın

**Model çok genel yanıtlar veriyor:**
- Daha fazla epoch
- Daha fazla eğitim verisi

**Türkçe karakterler bozuk:**
- Dosyaların UTF-8 olduğundan emin olun
