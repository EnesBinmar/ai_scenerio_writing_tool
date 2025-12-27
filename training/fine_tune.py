"""
Senaryo Yazım Modeli - Fine-tuning Script
GPT-2 tabanlı Türkçe senaryo yazım modeli eğitimi
"""

import os
import json
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from datasets import Dataset
import argparse


def load_jsonl_data(file_path: str) -> list:
    """JSONL formatındaki veri setini yükle"""
    data = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def prepare_dataset(data: list, tokenizer, max_length: int = 512):
    """Veri setini model eğitimi için hazırla"""
    
    def format_example(example):
        """Prompt ve completion'ı birleştir"""
        text = f"### Görev: {example['prompt']}\n### Yanıt: {example['completion']}<|endoftext|>"
        return text
    
    # Metinleri formatla
    texts = [format_example(ex) for ex in data]
    
    # Tokenize et
    def tokenize_function(examples):
        return tokenizer(
            examples['text'],
            truncation=True,
            max_length=max_length,
            padding='max_length',
            return_tensors=None
        )
    
    # Dataset oluştur
    dataset = Dataset.from_dict({'text': texts})
    tokenized_dataset = dataset.map(
        tokenize_function,
        batched=True,
        remove_columns=['text']
    )
    
    return tokenized_dataset


def main():
    parser = argparse.ArgumentParser(description='Senaryo modeli fine-tuning')
    parser.add_argument('--model_name', type=str, default='gpt2', 
                        help='Baz model (varsayılan: gpt2)')
    parser.add_argument('--data_path', type=str, default='data/sample_scenarios.jsonl',
                        help='Eğitim veri seti yolu')
    parser.add_argument('--output_dir', type=str, default='./senaryo-model',
                        help='Eğitilmiş model çıktı klasörü')
    parser.add_argument('--epochs', type=int, default=3,
                        help='Eğitim epoch sayısı')
    parser.add_argument('--batch_size', type=int, default=4,
                        help='Batch boyutu')
    parser.add_argument('--learning_rate', type=float, default=5e-5,
                        help='Öğrenme oranı')
    parser.add_argument('--max_length', type=int, default=512,
                        help='Maksimum token uzunluğu')
    
    args = parser.parse_args()
    
    print("=" * 50)
    print("🎬 Senaryo Yazım Modeli - Fine-tuning")
    print("=" * 50)
    
    # Cihaz kontrolü
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"📱 Cihaz: {device}")
    
    if device == "cpu":
        print("⚠️  GPU bulunamadı. Eğitim CPU üzerinde yapılacak (yavaş olabilir).")
    
    # Model ve tokenizer yükle
    print(f"\n📦 Model yükleniyor: {args.model_name}")
    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    model = AutoModelForCausalLM.from_pretrained(args.model_name)
    
    # Pad token ayarla (GPT-2 için gerekli)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
        model.config.pad_token_id = model.config.eos_token_id
    
    # Veri setini yükle
    print(f"\n📊 Veri seti yükleniyor: {args.data_path}")
    data = load_jsonl_data(args.data_path)
    print(f"   Toplam örnek sayısı: {len(data)}")
    
    # Veri setini hazırla
    print("\n🔧 Veri seti hazırlanıyor...")
    train_dataset = prepare_dataset(data, tokenizer, args.max_length)
    
    # Data collator
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False,  # Causal LM için False
    )
    
    # Eğitim argümanları
    training_args = TrainingArguments(
        output_dir=args.output_dir,
        overwrite_output_dir=True,
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        learning_rate=args.learning_rate,
        weight_decay=0.01,
        warmup_steps=100,
        logging_steps=10,
        save_steps=500,
        save_total_limit=2,
        prediction_loss_only=True,
        fp16=torch.cuda.is_available(),  # GPU varsa FP16 kullan
        report_to="tensorboard",
        logging_dir=f"{args.output_dir}/logs",
    )
    
    # Trainer oluştur
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        data_collator=data_collator,
    )
    
    # Eğitimi başlat
    print("\n🚀 Eğitim başlıyor...")
    print(f"   Epoch: {args.epochs}")
    print(f"   Batch size: {args.batch_size}")
    print(f"   Learning rate: {args.learning_rate}")
    print("-" * 50)
    
    trainer.train()
    
    # Modeli kaydet
    print(f"\n💾 Model kaydediliyor: {args.output_dir}")
    trainer.save_model(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)
    
    print("\n" + "=" * 50)
    print("✅ Eğitim tamamlandı!")
    print(f"📁 Model konumu: {args.output_dir}")
    print("=" * 50)
    
    # Test için örnek üretim
    print("\n🧪 Test üretimi:")
    model.eval()
    
    test_prompt = "### Görev: Gerilim sahnesi yaz:\n### Yanıt:"
    inputs = tokenizer(test_prompt, return_tensors="pt").to(device)
    model.to(device)
    
    with torch.no_grad():
        outputs = model.generate(
            inputs.input_ids,
            max_new_tokens=100,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id,
        )
    
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print(generated_text)


if __name__ == "__main__":
    main()
