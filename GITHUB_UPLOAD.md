# GitHub'a Yükleme Talimatları

## 1. Git Kurulumu

Git for Windows'u indirin ve kurun:
https://git-scm.com/download/win

VEYA

GitHub Desktop kullanın (daha kolay):
https://desktop.github.com/

## 2. GitHub'da Repo Oluşturma

1. GitHub.com'a gidin ve giriş yapın
2. Sağ üst köşedeki '+' ikonuna tıklayın
3. 'New repository' seçin
4. Repository adı: `scenario-writing-tool` (veya istediğiniz isim)
5. Description: `AI-powered scenario writing tool with LLM assistance`
6. Public veya Private seçin
7. **"Initialize this repository with" bölümünden HİÇBİR ŞEYİ SEÇMEYİN** (README, .gitignore, license)
8. 'Create repository' butonuna tıklayın

## 3. GitHub Desktop ile Yükleme (Kolay Yöntem)

1. GitHub Desktop'ı açın
2. File > Add Local Repository
3. Proje klasörünü seçin: `C:\Users\ebinm\Desktop\source_codes\scenerio_prediction_llm_model\scenerio_prediction_llm_model`
4. "Create repository" seçeneğini seçin
5. Sol altta Summary kısmına: "Initial commit - Scenario writing tool"
6. "Commit to main" butonuna tıklayın
7. "Publish repository" butonuna tıklayın
8. Oluşturduğunuz GitHub repository'yi seçin
9. "Publish repository"

## 4. Komut Satırı ile Yükleme (Git kuruluysa)

Proje klasöründe PowerShell'i açın ve:

```powershell
cd C:\Users\ebinm\Desktop\source_codes\scenerio_prediction_llm_model\scenerio_prediction_llm_model

# Git başlat
git init

# Dosyaları ekle
git add .

# İlk commit
git commit -m "Initial commit: AI-powered scenario writing tool"

# GitHub repo'nuzu bağlayın (KULLANICI_ADINIZ ve REPO_ADINIZ'ı değiştirin)
git remote add origin https://github.com/KULLANICI_ADINIZ/REPO_ADINIZ.git

# Ana branch'i main olarak ayarla
git branch -M main

# GitHub'a yükle
git push -u origin main
```

## 5. Gelecek Güncellemeler İçin

### GitHub Desktop ile:
1. Değişiklikleri yap
2. Sol altta Summary'ye açıklama yaz
3. "Commit to main"
4. "Push origin"

### Komut satırı ile:
```powershell
git add .
git commit -m "Güncelleme açıklamanız"
git push
```

## Not
- `.gitignore` dosyası sayesinde `venv/`, `node_modules/` ve model dosyaları GitHub'a yüklenmeyecek
- Model dosyaları çok büyük olduğu için (.gitignore'da belirtilmiş)
- README.md dosyası otomatik olarak GitHub'da görüntülenecek
