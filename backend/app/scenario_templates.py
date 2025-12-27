from typing import Dict, List
from .models import ScenarioTemplate, ScenarioPage

# Pre-defined scenario templates
SCENARIO_TEMPLATES: Dict[str, ScenarioTemplate] = {
    "drama_template": ScenarioTemplate(
        id="drama_template",
        title="Drama Senaryo Şablonu",
        genre="Drama",
        pages=[
            ScenarioPage(
                page_number=1,
                title="AÇILIŞ SAHNESİ",
                content="""FADE IN:

DIŞ. ŞEHİR MANZARASI - GÜNDÜZ

[Şehrin genel görünümü. Kamera yavaşça aşağı iner.]

İÇ. ANA KARAKTERIN EVİ - SALON - GÜNDÜZ

[Ana karakter sahneye girer. Ortam tanıtılır.]

ANA KARAKTER
(düşünceli)
[Açılış repliği]

---
Notlar:
- Karakteri tanıtın
- Ortamı belirleyin
- Ana çatışmaya ipucu verin
"""
            ),
            ScenarioPage(
                page_number=2,
                title="ÇATIŞMANIN BAŞLANGICI",
                content="""İÇ. MEKAN - ZAMAN

[Sahne açıklaması]

ANA KARAKTER
[Diyalog]

YARDIMCI KARAKTER
[Diyalog]

[Aksiyon ve olay açıklaması]

---
Notlar:
- Ana çatışmayı ortaya koyun
- Karakterler arası ilişkileri geliştirin
- Gerilimi artırın
"""
            ),
            ScenarioPage(
                page_number=3,
                title="GELİŞME",
                content="""DIŞ/İÇ. MEKAN - ZAMAN

[Sahne değişimi ve geçiş]

[Karakterlerin eylemleri]

ANA KARAKTER (V.O.)
[İç ses/düşünce]

[Dramatik an]

---
Notlar:
- Hikayeyi ilerletin
- Yeni bilgiler ekleyin
- Karakteri zorluklarla karşılaştırın
"""
            ),
            ScenarioPage(
                page_number=4,
                title="DORUK NOKTASI",
                content="""İÇ. KRİTİK MEKAN - ZAMAN

[Gerilimin en yüksek olduğu an]

ANA KARAKTER
(yoğun duygu ile)
[Önemli replik]

[Kritik karar anı]

---
Notlar:
- En yüksek gerilim noktası
- Karakterin kararı
- Dönüm noktası
"""
            ),
            ScenarioPage(
                page_number=5,
                title="ÇÖZÜM VE KAPANIŞ",
                content="""DIŞ. FİNAL MEKANI - ZAMAN

[Olayların çözüme kavuşması]

ANA KARAKTER
[Final diyaloğu]

[Son sahne ve kapanış]

FADE OUT.

SON

---
Notlar:
- Çatışmayı çözün
- Karakterin dönüşümünü gösterin
- Tatmin edici bir son oluşturun
"""
            ),
        ]
    ),
    "comedy_template": ScenarioTemplate(
        id="comedy_template",
        title="Komedi Senaryo Şablonu",
        genre="Komedi",
        pages=[
            ScenarioPage(
                page_number=1,
                title="KOMİK AÇILIŞ",
                content="""FADE IN:

İÇ. KOMİK MEKAN - GÜNDÜZ

[Komik bir durumla açılış]

ANA KARAKTER
(şaşkın/komik ifade)
[Açılış repliği - espri potansiyeli yüksek]

[Komik aksiyon]

---
Notlar:
- Hemen gülümseten bir açılış
- Karakterin komik özelliğini tanıtın
- Ton belirleyin
"""
            ),
            ScenarioPage(
                page_number=2,
                title="KOMİK DURUM",
                content="""İÇ/DIŞ. MEKAN - ZAMAN

[Durumun karmaşıklaşması]

ANA KARAKTER
[Komik tepki]

YARDIMCI KARAKTER
[Komik diyalog]

[Yanlış anlama veya komik durum]

---
Notlar:
- Yanlış anlamalar ekleyin
- Tempo hızlı olsun
- Karakterlerin etkileşimi komik olsun
"""
            ),
            ScenarioPage(
                page_number=3,
                title="KAOS",
                content="""İÇ. MEKAN - ZAMAN

[Her şey ters gidiyor]

ANA KARAKTER
(panik/komik)
[Tepki]

[Zincirleme komik olaylar]

---
Notlar:
- Durumu absürt hale getirin
- Fiziksel komedi ekleyin
- Sürprizlerle doldurun
"""
            ),
            ScenarioPage(
                page_number=4,
                title="EN KOMİK AN",
                content="""İÇ. MEKAN - ZAMAN

[Komiğin doruk noktası]

TÜM KARAKTERLER
[Kaotik sahne]

[Büyük komik patlama]

---
Notlar:
- En büyük gülme anı
- Tüm yanlış anlamalar birleşir
- Absürtlük zirvede
"""
            ),
            ScenarioPage(
                page_number=5,
                title="MUTLU SON",
                content="""DIŞ. MEKAN - GÜNDÜZ

[Her şey düzeliyor - komik şekilde]

ANA KARAKTER
[Final espirisi]

[Mutlu ve komik kapanış]

FADE OUT.

SON

---
Notlar:
- Her şey çözülsün ama komik kalıntılar olsun
- Son bir espri bırakın
- İzleyiciyi güldürerek uğurlayın
"""
            ),
        ]
    ),
    "thriller_template": ScenarioTemplate(
        id="thriller_template",
        title="Gerilim Senaryo Şablonu",
        genre="Gerilim",
        pages=[
            ScenarioPage(
                page_number=1,
                title="GERİLİMLİ AÇILIŞ",
                content="""FADE IN:

DIŞ. KARANLIK MEKAN - GECE

[Tedirgin edici atmosfer]

[Gizemli ses veya görüntü]

ANA KARAKTER
(tedirgin)
[İlk replik - merak uyandırıcı]

---
Notlar:
- Hemen gerilim oluşturun
- Gizem unsuru ekleyin
- İzleyiciyi meraklandırın
"""
            ),
            ScenarioPage(
                page_number=2,
                title="İPUÇLARI",
                content="""İÇ. MEKAN - ZAMAN

[İlk ipuçları ortaya çıkıyor]

ANA KARAKTER
[Şüphe ve sorgulama]

[Gizemli keşif]

---
Notlar:
- Soru işaretleri oluşturun
- Yanlış yönlendirmeler ekleyin
- Gerilimi kademeli artırın
"""
            ),
            ScenarioPage(
                page_number=3,
                title="TEHLİKE",
                content="""İÇ/DIŞ. MEKAN - GECE

[Tehlike belirginleşiyor]

ANA KARAKTER
(korkmuş/kararlı)
[Gerilimli diyalog]

[Takip veya kaçış sahnesi]

---
Notlar:
- Fiziksel tehlike ekleyin
- Zaman baskısı oluşturun
- Karakteri köşeye sıkıştırın
"""
            ),
            ScenarioPage(
                page_number=4,
                title="BÜYÜK İFŞA",
                content="""İÇ. KRİTİK MEKAN - GECE

[Gerçek ortaya çıkıyor]

ANTAGONİST
[Açıklama/ifşa]

ANA KARAKTER
(şok)
[Tepki]

---
Notlar:
- Büyük twist
- Tüm ipuçları birleşir
- Şok edici gerçek
"""
            ),
            ScenarioPage(
                page_number=5,
                title="YÜZLEŞME VE SON",
                content="""DIŞ/İÇ. FİNAL MEKANI - GECE/ŞAFAK

[Son yüzleşme]

ANA KARAKTER
[Kritik karar]

[Gerilimli final]

FADE OUT.

(Opsiyonel: Son bir twist için açık kapı)

SON

---
Notlar:
- Yoğun final çatışması
- Beklenmedik çözüm
- Tatmin edici ama belki de düşündürücü son
"""
            ),
        ]
    ),
}

def get_template(template_id: str) -> ScenarioTemplate:
    """Get a scenario template by ID"""
    return SCENARIO_TEMPLATES.get(template_id)

def get_all_templates() -> List[ScenarioTemplate]:
    """Get all available templates"""
    return list(SCENARIO_TEMPLATES.values())

def get_template_ids() -> List[str]:
    """Get all template IDs"""
    return list(SCENARIO_TEMPLATES.keys())
