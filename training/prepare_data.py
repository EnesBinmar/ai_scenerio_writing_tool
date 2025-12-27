"""
Veri Seti Hazırlama Scripti
Senaryo metinlerini fine-tuning için uygun formata dönüştürür
"""

import json
import os
import re
from typing import List, Dict


def create_training_examples() -> List[Dict]:
    """
    Farklı senaryo görevleri için eğitim örnekleri oluşturur
    """
    examples = []
    
    # ============================================
    # SAYFA ÖZETİ ÖRNEKLERİ
    # ============================================
    page_summary_examples = [
        {
            "prompt": "Bu senaryo sayfasının özetini yaz:\n\nİÇ. KAHVE DÜKKANI - GÜNDÜZ\n\nAYŞE masada oturur, kahvesini yudumlar. Kapı açılır, KEMAL girer.\n\nKEMAL\nSeni arıyordum.\n\nAYŞE\n(soğuk)\nBen seni aramıyordum.",
            "completion": "Ayşe bir kahve dükkanında otururken eski tanıdığı Kemal gelir. İkisi arasındaki gerginlik hissedilir, Ayşe soğuk davranır."
        },
        {
            "prompt": "Bu senaryo sayfasının özetini yaz:\n\nDIŞ. TERK EDİLMİŞ FABRİKA - GECE\n\nDedektif MEHMET silahını çekmiş ilerler. Arkasından bir ses gelir.\n\nSES (O.S.)\nDaha fazla ilerleme.\n\nMEHMET döner, karanlıkta bir silüet görür.",
            "completion": "Dedektif Mehmet gece terk edilmiş bir fabrikayı araştırırken gizemli bir sesle karşılaşır ve tehditvari bir şekilde durdurulur."
        },
    ]
    
    for ex in page_summary_examples:
        examples.append({
            "prompt": "Sayfa özeti yaz: " + ex["prompt"].split(":\n\n", 1)[1] if ":\n\n" in ex["prompt"] else ex["prompt"],
            "completion": ex["completion"]
        })
    
    # ============================================
    # GENEL ÖZET ÖRNEKLERİ
    # ============================================
    overall_summary_examples = [
        {
            "prompt": "Senaryonun genel özetini yaz",
            "completion": "Hikaye, İstanbul'da yaşayan genç gazeteci Elif'in, yolsuzluk skandalını ortaya çıkarma mücadelesini anlatıyor. Ana karakter, tehlikeli güçlerle karşı karşıya gelirken hem mesleğini hem de hayatını riske atıyor. Tema olarak adalet, cesaret ve fedakarlık işleniyor."
        },
        {
            "prompt": "Senaryonun genel özetini yaz",
            "completion": "Romantik komedi türündeki bu senaryo, iki rakip şefin aynı restoranda çalışmak zorunda kalmasını konu alıyor. Başlangıçtaki düşmanlık zamanla aşka dönüşürken, izleyici hem güler hem duygulanır."
        },
    ]
    
    examples.extend(overall_summary_examples)
    
    # ============================================
    # YAZIM ÖNERİSİ ÖRNEKLERİ
    # ============================================
    suggestion_examples = [
        {
            "prompt": "Şu ana kadar yazılanlar:\nAna karakter eve gelir. Kapıyı açar.\n\nDevamını öner:",
            "completion": "Işıkları açtığında her şeyin alt üst edildiğini görür. Birisi buraya girmiş. Kalbi hızla atmaya başlar, yavaşça mutfağa doğru ilerler."
        },
        {
            "prompt": "Şu ana kadar yazılanlar:\nİki karakter parkta buluşur. Konuşmaya başlarlar.\n\nDevamını öner:",
            "completion": "AHMET: Neden beni çağırdın?\nZEYNEP: (tereddütle) Sana söylemem gereken bir şey var. Ama söyleyince her şey değişecek.\nAhmet endişeyle Zeynep'e bakar."
        },
        {
            "prompt": "Şu ana kadar yazılanlar:\nMahkeme salonu. Hakim kararını açıklayacak.\n\nDevamını öner:",
            "completion": "Salon sessizliğe gömülür. Herkesin kalbi ağzında. Hakim dosyayı kapatır, gözlüklerini çıkarır.\n\nHAKİM: Mahkeme kararını vermiştir...\n\nSanık nefesini tutar."
        },
    ]
    
    examples.extend(suggestion_examples)
    
    # ============================================
    # DİYALOG ÖRNEKLERİ
    # ============================================
    dialog_examples = [
        {
            "prompt": "İki arkadaş arasında tartışma diyaloğu yaz",
            "completion": "AHMET\n(kızgın)\nYıllardır arkadaşız. Bunu bana nasıl yaparsın?\n\nMEHMET\n(savunmacı)\nBen yapmak zorundaydım, anlamıyor musun?\n\nAHMET\nZorunda mıydın? Yoksa en kolay yolu mu seçtin?\n\nMEHMET\n(sessizleşir)\n...Haklısın."
        },
        {
            "prompt": "Romantik bir itiraf diyaloğu yaz",
            "completion": "ELİF\n(çekingen)\nSana bir şey söylemem gerekiyor.\n\nCAN\nNe oldu? İyi misin?\n\nELİF\n(derin nefes)\nSenin yanındayken... kendimi farklı hissediyorum. İyi anlamda.\n\nCAN\n(gülümser)\nBen de aynı şeyi hissediyorum. Çoktan beri."
        },
    ]
    
    examples.extend(dialog_examples)
    
    # ============================================
    # SAHNE AÇIKLAMASI ÖRNEKLERİ
    # ============================================
    scene_examples = [
        {
            "prompt": "Gerilimli bir sahne açıklaması yaz",
            "completion": "İÇ. BODRRUM - GECE\n\nKaranlık, rutubetli. Tek ışık kaynağı tavandaki titreyen ampul. Su damlaları duyuluyor. KARAKTER elleri bağlı sandalyede oturur. Kapı gıcırdayarak açılır. Ağır ayak sesleri yaklaşır."
        },
        {
            "prompt": "Huzurlu bir sahne açıklaması yaz",
            "completion": "DIŞ. KÖY EVİ BAHÇESİ - SABAH\n\nGüneş yeni doğmuş. Çiçekler çiyle kaplı. Kuş sesleri. Yaşlı bir KADIN verandada çayını yudumlıyor. Uzakta dağlar görünüyor. Her şey huzur içinde."
        },
    ]
    
    examples.extend(scene_examples)
    
    return examples


def save_to_jsonl(examples: List[Dict], output_path: str):
    """Örnekleri JSONL formatında kaydet"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for example in examples:
            json.dump(example, f, ensure_ascii=False)
            f.write('\n')
    
    print(f"✅ {len(examples)} örnek kaydedildi: {output_path}")


def load_custom_scenarios(input_dir: str) -> List[Dict]:
    """
    Kullanıcının kendi senaryo dosyalarını yükle
    Desteklenen formatlar: .txt, .json
    """
    examples = []
    
    if not os.path.exists(input_dir):
        print(f"⚠️  Klasör bulunamadı: {input_dir}")
        return examples
    
    for filename in os.listdir(input_dir):
        filepath = os.path.join(input_dir, filename)
        
        if filename.endswith('.txt'):
            # Düz metin senaryo dosyası
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Sayfaları ayır (--- ile ayrılmış varsayılıyor)
            pages = content.split('---')
            for i, page in enumerate(pages):
                if page.strip():
                    examples.append({
                        "prompt": "Senaryo sayfası analiz et",
                        "completion": page.strip()
                    })
        
        elif filename.endswith('.json'):
            # JSON formatında örnekler
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if isinstance(data, list):
                examples.extend(data)
            elif isinstance(data, dict) and 'examples' in data:
                examples.extend(data['examples'])
    
    print(f"📁 {len(examples)} örnek yüklendi: {input_dir}")
    return examples


def main():
    print("=" * 50)
    print("📊 Veri Seti Hazırlama")
    print("=" * 50)
    
    # Temel örnekleri oluştur
    examples = create_training_examples()
    print(f"\n📝 {len(examples)} temel örnek oluşturuldu")
    
    # Kullanıcı verileri varsa ekle
    custom_dir = "data/custom_scenarios"
    if os.path.exists(custom_dir):
        custom_examples = load_custom_scenarios(custom_dir)
        examples.extend(custom_examples)
    
    # Kaydet
    output_path = "data/training_data.jsonl"
    save_to_jsonl(examples, output_path)
    
    print(f"\n📊 Toplam örnek sayısı: {len(examples)}")
    print("\n💡 Daha fazla örnek eklemek için:")
    print(f"   1. '{custom_dir}' klasörüne .txt veya .json dosyaları ekleyin")
    print("   2. Bu scripti tekrar çalıştırın")


if __name__ == "__main__":
    main()
