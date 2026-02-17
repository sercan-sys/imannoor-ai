# imannoor AI Analiz Platformu - Kurulum Kılavuzu

## 🚀 Hızlı Başlangıç

### Adım 1: Claude API Key Alın (5 dakika)

1. https://console.anthropic.com adresine gidin
2. Kayıt olun (email + şifre)
3. Sol menüden "API Keys" → "Create Key"
4. Key'i kopyalayın (örn: `sk-ant-api03-...`)
5. GÜVENLİ BİR YERE KAYDET!

**Maliyet:** İlk $5 bedava, sonra ~$3/1M token (aylık ~$10-20 tahmin)

---

### Adım 2: Streamlit Cloud'a Deploy

#### 2.1 GitHub Hesabı Oluşturun (yoksa)
- github.com → Sign Up

#### 2.2 Yeni Repository Oluşturun
1. GitHub'da "New Repository"
2. İsim: `imannoor-ai`
3. Public olarak oluşturun

#### 2.3 Dosyaları Upload Edin
Şu 3 dosyayı repo'nuza yükleyin:
- `imannoor_ai_dashboard.py`
- `requirements.txt`
- `.streamlit/secrets.toml` (aşağıda açıklandı)

#### 2.4 Secrets Dosyası Oluşturun
Repo'nuzda `.streamlit` klasörü oluşturun, içine `secrets.toml`:

```toml
ANTHROPIC_API_KEY = "sk-ant-api03-BURAYA_GERÇEK_KEY"
```

⚠️ **ÖNEMLİ:** Bu dosyayı GitHub'a YÜKLEMEYIN! (Local'de tutun)

#### 2.5 Streamlit Cloud'a Bağlayın
1. https://streamlit.io/cloud → "Sign up with GitHub"
2. "New app" → Repo'nuzu seçin
3. Main file: `imannoor_ai_dashboard.py`
4. "Advanced settings" → Secrets kısmına API key'inizi yapıştırın:
   ```
   ANTHROPIC_API_KEY = "sk-ant-api03-..."
   ```
5. "Deploy"!

🎉 **5-10 dakika sonra hazır!** URL: `your-app-name.streamlit.app`

---

### Adım 3: CSV Formatı

Dashboard iki tip CSV bekliyor:

#### Satış Verisi (`sales.csv`)
```csv
Tarih,Ürün,Lokasyon,Miktar,Birim_Fiyat,Ciro
2025-12-01,Şal Bej,İstanbul,2,3490,6980
2025-12-01,Eşarp Desenli,Ankara,1,2200,2200
...
```

**Zorunlu sütunlar:**
- `Tarih` (YYYY-MM-DD formatında)
- `Ürün` (ürün adı)
- `Lokasyon` (şehir/mağaza)
- `Miktar` (adet)
- `Ciro` (toplam TL)

**Opsiyonel:**
- `Kategori`
- `Bayi_Adı`
- `Müşteri_Tipi`

#### Envanter Verisi (`inventory.csv`)
```csv
Ürün,Lokasyon,Stok_Adedi,Depo_Kapasitesi
Şal Bej,İstanbul,150,500
Şal Kahve,Ankara,80,500
...
```

---

## 📊 Kullanım

### Dashboard'a Giriş
1. URL'nizi açın (örn: `imannoor-ai.streamlit.app`)
2. Sol sidebar'dan "Demo verisi kullan" işaretini KALDIRIN
3. "Satış CSV" ve "Envanter CSV" yükleyin
4. Analiz tipini seçin
5. Sonuçları görün!

### Analizler

**1. Satış Analizi**
- Günlük/aylık trendler
- Ürün performansı
- AI önerileri

**2. Envanter Optimizasyonu**
- Eksik/fazla stok tespiti
- Transfer önerileri
- Üretim planı

**3. 2026 Forecast**
- Aylık satış tahmini
- Güven aralıkları
- CSV indirme

**4. Lokasyon Performans**
- Şehir bazında karşılaştırma
- En iyi/en kötü performans

**5. Fiyat Optimizasyonu** (yakında)

---

## 🔧 Sorun Giderme

**Hata: "API key invalid"**
→ Streamlit Cloud → App Settings → Secrets → API key'i kontrol edin

**Hata: "CSV format hatası"**
→ Sütun isimlerini kontrol edin (BÜYÜK/küçük harf duyarlı DEĞİL)

**Dashboard yavaş**
→ Claude API bazen 5-10 saniye sürebilir, normal

**Maliyet çok yüksek**
→ Günlük 100'den fazla analiz yapıyorsanız hybrid model kullanın (Groq + Claude)

---

## 📞 Destek

Sorularınız için:
1. GitHub Issue açın
2. Email: [destek email buraya]
3. WhatsApp: [numara buraya]

---

## 🔄 Güncelleme

Yeni özellikler eklemek için:
1. GitHub repo'nuza yeni kodu push edin
2. Streamlit Cloud otomatik deploy eder
3. ~2 dakika sonra canlıda!

---

## 🎓 Video Eğitim

[Buraya ekran kaydı linki gelecek]

---

## ✅ Checklist

- [ ] Claude API key aldım
- [ ] GitHub repo oluşturdum
- [ ] Dosyaları yükledim
- [ ] Streamlit Cloud'a deploy ettim
- [ ] İlk CSV'yi yükledim
- [ ] İlk analizi yaptım

Hepsi tamam mı? **Tebrikler, sisteminiz hazır! 🎉**
