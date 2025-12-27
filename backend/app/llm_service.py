from typing import List, Optional, Any
import os
import re

class LLMService:
    model: Any
    tokenizer: Any
    use_mock: bool
    
    def __init__(self, model_name: Optional[str] = None):
        fine_tuned_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "training", "senaryo-model-v2"
        )
        
        if model_name is None:
            if os.path.exists(fine_tuned_path):
                model_name = fine_tuned_path
                print(f"✅ Fine-tuned model bulundu: {fine_tuned_path}")
            else:
                model_name = "gpt2"
                print(f"⚠️ Fine-tuned model bulunamadı, varsayılan model kullanılıyor: {model_name}")
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.use_mock = True
        self._load_model()
    
    def _load_model(self):
        try:
            from transformers import AutoTokenizer, AutoModelForCausalLM
            print(f"Loading model: {self.model_name}")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
            
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
            
            model_size = sum(p.numel() for p in self.model.parameters())
            if model_size < 500_000_000:
                print("⚠️ Küçük model tespit edildi, gelişmiş metin analizi kullanılacak")
                self.use_mock = True
            else:
                self.use_mock = False
            
            print("Model loaded successfully!")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Using smart text analysis for development")
            self.use_mock = True
    
    def generate_page_summary(self, page_content: str, page_number: int) -> str:
        """Generate summary for the current page"""
        # Her zaman akıllı analiz kullan (daha güvenilir sonuçlar için)
        return self._smart_page_summary(page_content, page_number)
    
    def generate_overall_summary(self, all_scripts: List[str]) -> str:
        """Generate overall summary of the scenario so far"""
        # Her zaman akıllı analiz kullan
        return self._smart_overall_summary(all_scripts)
    
    def generate_suggestion(self, current_input: str, previous_scripts: List[str], page_context: str) -> str:
        """Generate writing suggestion based on context"""
        # Her zaman akıllı tamamlama önerisi kullan
        return self._smart_suggestion(current_input, previous_scripts, page_context)
    
    def _generate_text(self, prompt: str, max_length: int = 150) -> str:
        """Generate text using the loaded model"""
        try:
            inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            
            outputs = self.model.generate(
                inputs.input_ids,
                max_new_tokens=max_length,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.pad_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )
            
            generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Remove the prompt from the output
            result = generated_text[len(prompt):].strip()
            return result if result else "Öneri oluşturulamadı."
            
        except Exception as e:
            print(f"Generation error: {e}")
            return "Metin oluşturulurken bir hata oluştu."
    
    def _extract_characters(self, text: str) -> List[str]:
        """Metinden karakter isimlerini çıkar"""
        characters = []
        # Büyük harfle başlayan isimleri bul (diyalog formatı: İSİM:)
        # Sadece satır başındaki veya yeni satır sonrası isimleri al
        dialog_pattern = r'(?:^|\n)([A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ]+)\s*:'
        matches = re.findall(dialog_pattern, text)
        characters.extend(matches)
        
        # Benzersiz karakterler
        unique_chars = list(set(characters))
        # "İÇ", "DIŞ" gibi sahne belirteçlerini filtrele
        filtered = [c for c in unique_chars if c not in ['İÇ', 'DIŞ', 'IC', 'DIS', 'INT', 'EXT']]
        return filtered
    
    def _extract_locations(self, text: str) -> List[str]:
        """Metinden mekan bilgilerini çıkar"""
        locations = []
        # İÇ. veya DIŞ. ile başlayan satırlar - sadece tire/çizgiden sonraki kısım
        location_pattern = r'(?:İÇ\.|DIŞ\.?|IC\.|DIS\.?)\s*[-–]\s*([A-ZÇĞİÖŞÜa-zçğıöşü\s]+?)(?:\s*[-–]|$|\n)'
        matches = re.findall(location_pattern, text, re.IGNORECASE)
        locations.extend([m.strip() for m in matches if m.strip()])
        
        return list(set(locations))
    
    def _extract_dialogs(self, text: str) -> List[tuple]:
        """Metinden diyalogları çıkar (karakter, söz) tuple listesi"""
        dialogs = []
        # KARAKTERİSİM: diyalog formatı
        dialog_pattern = r'(?:^|\n)([A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ]+)\s*:\s*(?:\([^)]*\)\s*)?(.+?)(?=\n[A-ZÇĞİÖŞÜ]|\n\n|\Z)'
        matches = re.findall(dialog_pattern, text, re.DOTALL)
        for char, dialog in matches:
            if char not in ['İÇ', 'DIŞ', 'IC', 'DIS', 'INT', 'EXT']:
                # Diyalogu temizle
                clean_dialog = dialog.strip().replace('\n', ' ')
                if clean_dialog:
                    dialogs.append((char, clean_dialog))
        return dialogs
    
    def _extract_actions(self, text: str) -> List[str]:
        """Metinden eylemleri çıkar"""
        actions = []
        # Parantez içindeki eylemler
        action_pattern = r'\(([^)]+)\)'
        matches = re.findall(action_pattern, text)
        for match in matches:
            if len(match) > 10 and not match[0].isupper():
                actions.append(match)
        return actions[:3]  # İlk 3 eylem
    
    def _get_key_sentences(self, text: str, count: int = 3) -> List[str]:
        """Metinden önemli cümleleri çıkar"""
        # Cümlelere ayır
        sentences = re.split(r'[.!?]\s+', text)
        # Boş olmayanları filtrele ve en uzunları al
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        sentences.sort(key=len, reverse=True)
        return sentences[:count]
    
    def _smart_page_summary(self, page_content: str, page_number: int) -> str:
        """Sayfa içeriğini analiz ederek özet oluştur"""
        if not page_content or len(page_content.strip()) < 10:
            return f"Sayfa {page_number} henüz boş veya çok kısa."
        
        # Karakterleri bul
        characters = self._extract_characters(page_content)
        # Mekanları bul
        locations = self._extract_locations(page_content)
        # Diyalogları çıkar
        dialogs = self._extract_dialogs(page_content)
        
        # Özet oluştur
        summary_parts = []
        
        if locations:
            summary_parts.append(f"📍 Sahne '{', '.join(locations[:2])}' mekanında geçiyor.")
        
        if characters:
            if len(characters) == 1:
                summary_parts.append(f"👤 {characters[0]} karakteri sahne alıyor.")
            elif len(characters) > 1:
                summary_parts.append(f"👥 {', '.join(characters[:4])} karakterleri arasında etkileşim var.")
        
        # Diyalog özetleri
        if dialogs:
            summary_parts.append("💬 Diyaloglar:")
            for char, text in dialogs[:3]:
                short_text = text[:60] + "..." if len(text) > 60 else text
                summary_parts.append(f"  • {char}: \"{short_text}\"")
        
        # Sahne açıklamaları (parantez içindekiler)
        actions = re.findall(r'\(([^)]+)\)', page_content)
        action_descriptions = [a for a in actions if len(a) > 5 and not a[0].isupper()]
        if action_descriptions:
            summary_parts.append(f"🎬 Eylemler: {', '.join(action_descriptions[:2])}")
        
        if not summary_parts:
            # Fallback: metnin ilk kısmını özetle
            preview = page_content[:200].strip()
            if len(page_content) > 200:
                preview += "..."
            return f"Sayfa {page_number} içeriği: {preview}"
        
        return "\n".join(summary_parts)
    
    def _smart_overall_summary(self, all_scripts: List[str]) -> str:
        """Tüm sayfaları analiz ederek genel özet oluştur"""
        if not all_scripts:
            return "Henüz yazılmış içerik bulunmamaktadır."
        
        combined_text = "\n".join(all_scripts)
        
        # Tüm karakterleri topla
        all_characters = self._extract_characters(combined_text)
        # Tüm mekanları topla  
        all_locations = self._extract_locations(combined_text)
        # Tüm diyalogları topla
        all_dialogs = self._extract_dialogs(combined_text)
        
        summary_parts = []
        
        # Başlık
        summary_parts.append("🎬 **SENARYO GENEL ÖZETİ**")
        summary_parts.append(f"📖 Toplam {len(all_scripts)} sayfa yazıldı.\n")
        
        # Karakterler
        if all_characters:
            char_list = ", ".join(all_characters[:6])
            summary_parts.append(f"👥 **Karakterler:** {char_list}")
        
        # Mekanlar
        if all_locations:
            loc_list = ", ".join(all_locations[:5])
            summary_parts.append(f"📍 **Mekanlar:** {loc_list}")
        
        # Hikaye özeti - diyaloglardan anlam çıkar
        if all_dialogs:
            summary_parts.append("\n📝 **Hikayede neler oluyor:**")
            # Karakter bazlı özet
            char_dialog_count = {}
            for char, dialog in all_dialogs:
                if char not in char_dialog_count:
                    char_dialog_count[char] = []
                char_dialog_count[char].append(dialog)
            
            for char, dialogs in list(char_dialog_count.items())[:4]:
                # Her karakterin ilk diyaloğunu göster
                first_dialog = dialogs[0][:80]
                if len(dialogs[0]) > 80:
                    first_dialog += "..."
                summary_parts.append(f"  • {char}: \"{first_dialog}\"")
        
        # Genel tema analizi
        summary_parts.append("\n🎭 **Genel atmosfer:**")
        # Basit duygu analizi
        text_lower = combined_text.lower()
        if any(w in text_lower for w in ['üzgün', 'ağla', 'gözyaş', 'acı', 'kayıp']):
            summary_parts.append("  • Duygusal/dramatik sahneler içeriyor")
        if any(w in text_lower for w in ['sinirli', 'öfke', 'kız', 'bağır']):
            summary_parts.append("  • Gerilimli diyaloglar mevcut")
        if any(w in text_lower for w in ['sevgi', 'aşk', 'mutlu', 'gülüms']):
            summary_parts.append("  • Romantik/pozitif unsurlar içeriyor")
        if any(w in text_lower for w in ['korku', 'tehlike', 'kaç', 'ölüm']):
            summary_parts.append("  • Gerilim/aksiyon ögeleri var")
        
        # Kelime sayısı
        word_count = len(combined_text.split())
        summary_parts.append(f"\n📊 Toplam {word_count} kelime yazıldı.")
        
        return "\n".join(summary_parts)
    
    def _smart_suggestion(self, current_input: str, previous_scripts: List[str], page_context: str) -> str:
        """Yazılana göre tamamlama önerisi sun - metnin devamını yazar"""
        
        # Mevcut girdiyi analiz et
        if not current_input or len(current_input.strip()) < 3:
            # Hiç yazı yok - başlangıç önerisi
            if page_context:
                return f"✍️ Sahneyi şöyle başlatabilirsiniz:\n\n{page_context[:150]}..."
            return "✍️ Sahneyi başlatmak için bir mekan ve karakter tanımlayın:\n\nİÇ. MEKAN ADI - GÜNDÜZ\n\nKARAKTER: (hareket) Diyalog..."
        
        current_input = current_input.strip()
        lines = current_input.split('\n')
        last_line = lines[-1].strip() if lines else ""
        
        # Karakterleri bul
        all_chars = self._extract_characters(current_input)
        if previous_scripts:
            all_chars.extend(self._extract_characters("\n".join(previous_scripts)))
        all_chars = list(set(all_chars))
        
        # SON SATIRA GÖRE TAMAMLAMA
        
        # 1. Karakter adı yazılmış ama diyalog yok: KARAKTERİSİM:
        if re.match(r'^[A-ZÇĞİÖŞÜ]+\s*:?\s*$', last_line):
            char_name = re.match(r'^([A-ZÇĞİÖŞÜ]+)', last_line).group(1)
            return f"✍️ {char_name} için devam:\n\n{char_name}: (düşünceli bir ifadeyle) Bunu beklemiyordum..."
        
        # 2. Karakter + parantez açık: ALİ: (
        if re.match(r'^[A-ZÇĞİÖŞÜ]+\s*:\s*\([^)]*$', last_line):
            char_match = re.match(r'^([A-ZÇĞİÖŞÜ]+)', last_line)
            char_name = char_match.group(1) if char_match else "KARAKTER"
            suggestions = [
                "derin bir nefes alarak)",
                "gözlerini kaçırarak)",
                "masaya vurarak)",
                "sessizce)",
                "gülümseyerek)",
            ]
            return f"✍️ Parantezi tamamlayın:\n\n{char_name}: ({suggestions[len(current_input) % len(suggestions)]} ..."
        
        # 3. Diyalog ortasında bırakılmış
        if re.match(r'^[A-ZÇĞİÖŞÜ]+\s*:\s*.+', last_line) and not last_line.endswith(('.', '!', '?')):
            # Devam öner
            char_match = re.match(r'^([A-ZÇĞİÖŞÜ]+)', last_line)
            char_name = char_match.group(1) if char_match else ""
            existing_text = last_line.split(':', 1)[1].strip() if ':' in last_line else ""
            
            # Son kelimeye göre akıllı tamamlama
            last_words = existing_text.split()[-3:] if existing_text else []
            last_word = last_words[-1].lower() if last_words else ""
            
            completions = {
                "ama": "bu sefer farklı olacak.",
                "ve": "artık buna katlanamıyorum.",
                "çünkü": "sen benim her şeyimsin.",
                "belki": "bir şansımız daha vardır.",
                "eğer": "bunu yaparsak geri dönüş yok.",
                "neden": "böyle davranıyorsun?",
                "nasıl": "bunu bana yapabildin?",
                "ne": "olduğunu bilmiyorum.",
            }
            
            for word, completion in completions.items():
                if last_word == word:
                    return f"✍️ Diyaloğu tamamlayın:\n\n{char_name}: {existing_text} {completion}"
            
            # Genel devam
            return f"✍️ Diyaloğu tamamlayın:\n\n{char_name}: {existing_text}... ve sonra ne söyleyecek?"
        
        # 4. Sahne açıklaması (İÇ./DIŞ.) yazılıyor
        if re.match(r'^(?:İÇ|DIŞ|IC|DIS)\.?\s*[-–]?\s*', last_line, re.IGNORECASE):
            return "✍️ Mekanı tamamlayın:\n\nİÇ. SALON - GECE\n\nveya\n\nDIŞ. SOKAK - GÜNDÜZ"
        
        # 5. Cümle/diyalog bitmiş - yeni öneri
        if last_line.endswith(('.', '!', '?')) or not last_line:
            # Bir sonraki mantıklı adımı öner
            suggestions = []
            
            if all_chars:
                # Mevcut karakterlerden biri konuşsun
                char = all_chars[len(current_input) % len(all_chars)]
                other_char = all_chars[(len(current_input) + 1) % len(all_chars)] if len(all_chars) > 1 else char
                
                suggestions = [
                    f"\n{other_char}: (şaşkınlıkla) Sen... gerçekten bunu mu düşünüyorsun?",
                    f"\n({char} ayağa kalkar ve pencereye yürür)\n\n{char}: Artık bir karar vermem gerek.",
                    f"\n{char}: (fısıldayarak) Kimse duymasın ama...",
                    f"\n(Sessizlik. İkisi de ne diyeceğini bilmez)\n\n{other_char}: Peki şimdi ne olacak?",
                ]
            else:
                suggestions = [
                    "\nKARAKTER: (sahneye girerek) Merhaba, geç kaldım mı?",
                    "\n(Kapı açılır. Beklenmedik bir misafir.)",
                    "\nANLATICI: (V.O.) Ve o an her şey değişti...",
                ]
            
            return f"✍️ Devam için öneri:\n{suggestions[len(current_input) % len(suggestions)]}"
        
        # Varsayılan öneri
        return "✍️ Yazmaya devam edin. Bir karakter adı yazıp ':' koyarak diyalog ekleyebilirsiniz."


# Singleton instance
_llm_service: Optional[LLMService] = None

def get_llm_service() -> LLMService:
    global _llm_service
    if _llm_service is None:
        _llm_service = LLMService()
    return _llm_service
