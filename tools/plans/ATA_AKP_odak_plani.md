# Atatürk ve AKP ağaçları: genişletme planı

> **Yerini aldı:** uygulanacak plan `tools/plans/2.0.3-TUR.20-plan.md` (6 Aralık 2026). Bu belge ilk taslak ve gerekçeler için tutuluyor.


Yazıldı: 6 Aralık 2026. Kullanıcı isteği: Atatürk yolunu güçlendirmek ve çok daha ayrıntılı yapmak; ana ağaçtaki AKP
dönemini içerikçe zenginleştirmek. Bu belge yalnızca plan; hiçbir şey eklenmedi. İlke: var olan sistemlere bağlan
(Altı Ok sekmesi, meclis, PKK, deprem, turizm, BDDK, uzay, Türk Konseyi, belediye seçimleri), yeni panel kurma.

## 0. Bugünkü durum (ölçüldü)

| Ağaç | Odak | Satır | Not |
|---|---|---|---|
| Atatürk (`MD_TUR_ATA_X`) | 217 | 0-18 | Ekonomi, sanayi, dış politika, ilkeler, nükleer, uzay var. Olay veren odak yalnızca 5. |
| Ana ağaç (`MD_TUR_DEM`) | 348 | 0-75 | 2002-2023 AKP dönemi tek sütun (x=24): ~40 odak, yan dal çok az. |
| Liberal AKP (`MD_TUR_AK2007`) | 176 | 0-43 | Babacan/Gül alternatifi; bu planın konusu değil. |

**Atatürk yolunun eksikleri**
- Hikâye zayıf: 217 odaktan yalnızca 5'i olay açıyor. Atatürk'ün dönüşü bir haber olayı ve bir seçim; halkın, ordunun,
  dünyanın tepkisi yok.
- **Altı Ok eksik:** Altı Ok karar sekmesinde ve ağaçta Cumhuriyetçilik, Milliyetçilik, Halkçılık, Laiklik, Reformizm,
  Devrimcilik var. **Devletçilik yok**, Reformizm ile Devrimcilik aslında aynı ok (İnkılapçılık).
- Ordu zayıf: kara, deniz, hava için doktrin/kurum odağı yok denecek kadar az (silah sanayi var, ordunun kendisi yok).
- Sonu yok: 18. satırda dallar dağılıp bitiyor; bir "Cumhuriyetin ikinci yüzyılı" finali, ittifak kurma, BM gibi hedef yok.
- Güç dengesi: başlangıç ödülü çok büyük (40 sivil + 30 askerî fabrika, 3 yıllık güçlü ruh), sonra düz. "Güçlendirme"
  başta değil, oyunun ortasında ve sonunda hissedilmeli.
- Ceza merdiveni: `political_troubles_caused_by_modernity` siyasi güç maliyetine +%50 / +%35 / +%15 veriyor, ana sütunun
  4.-5. satırına kadar sürüyor. Makul, ama oyuncuya nasıl biteceği söylenmiyor.

**AKP döneminin eksikleri (ana ağaç)**
- Dış politika neredeyse yok: Sıfır Sorun, Arap Baharı, Mavi Marmara, Suriye iç savaşı, Rusya uçak krizi, Fırat Kalkanı/
  Zeytin Dalı/Barış Pınarı, Libya, Karabağ, Katar üssü.
- Büyük projeler eksik: İstanbul Havalimanı, Osmangazi ve 1915 Çanakkale köprüleri, Yavuz Sultan Selim Köprüsü, TOGG,
  şehir hastaneleri, hızlı tren (Marmaray var).
- İç siyaset atlıyor: 2010 referandumu, 17-25 Aralık, Çözüm Süreci (2013-15), 2017 başkanlık referandumu ve sisteme geçiş,
  2019 İstanbul seçimi, 2018 kur krizi.
- Ordu ve savunma sanayi AKP sütununda yok (Bayraktar ve milli gemi 2023 sonrasında var).

## 1. Atatürk yolu: güçlendirme ve yeni odaklar (~45 odak)

### 1.1 Güçlendirme (sayılar kesin değil, oyunda ayarlanacak)
- **"Atanın Mirası" büyüyen ruhu:** 3 yıllık `ATA_return_of_the_father` bittiğinde yerine kalıcı bir ruh. Her tamamlanan
  ilke odağı onu bir kademe büyütür (6 kademe). Örnek son kademe: istikrar +%15, siyasi güç +%20, araştırma +%10,
  inşaat hızı +%10. Erken patlama yerine sürekli büyüme.
- **Modernlik sorunlarına çıkış ipucu:** ruh açıklamalarına "hangi odakla azalır" satırı (TUR.15'teki gibi).
- **Ordu kurumları** (1.3) ve **ittifaklar** (1.4) yolun ortasına ve sonuna güç ekler.

### 1.2 Altı Ok'u tamamla (6-8 odak, ilkeler dalı x≈70-88)
- **Principle: Statism / İlke: Devletçilik** (yeni): Altı Ok sekmesinde `UNLOCK_STATISM` kararı; KİT'ler, devlet bankası
  (`TUR_state_bank` sekmesi), Sümerbank/Etibank benzeri devlet şirketleri. Ödül: sivil fabrika, `industrial_capacity_factory`.
- Reformizm + Devrimcilik → **İlke: İnkılapçılık** olarak birleştirilsin mi? (Ağaçtaki iki odak kalır, karar sekmesindeki adlar düzelir.) Kullanıcı kararı.
- **Altı Okun Tamamlanması** (final): altı ilke odağı da bitince; "Atanın Mirası" son kademe + süper olay (`TUR_super_events.gui`).

### 1.3 Kemalist ordu (yeni dal, ~12 odak, x≈5-20 boş alan)
- Harbiye'yi Yeniden Düzenle → kara doktrini bonusu (`add_tech_bonus`, ordu tecrübesi).
- Çanakkale Ruhu → savunma ve morali artıran ruh.
- Sakarya Doktrini (derin savunma) / Büyük Taarruz Doktrini (manevra): karşılıklı dışlayan iki doktrin odağı.
- Mavi Vatan Donanması → var olan "Mavi Vatan" odağına bağla; tersane, MİLGEM, denizaltı (TUR.13'te gerçek gemi adları geldi).
- Türk Hava Kuvvetleri: Vecihi Hürkuş Uçak Okulu → Hürjet/KAAN bonusu (teçhizat adları TUR.12'de var).
- Seferberlik Yasası → askere alınabilir nüfus, `add_equipment` ile küçük stok.

### 1.4 Dış politika finali (~8 odak, x≈42-62)
- **Balkan Antantı'nı Kur:** var olan "Balkan Paktı" ve Romanya/Bulgaristan garantilerinin devamı; `create_faction`.
- **Sadabat Paktı 2.0:** var olan "Modern Sadabat" barış odağının devamı; İran, Irak, Afganistan ile ittifak ya da garanti.
- **Yurtta Sulh, Cihanda Sulh:** tarafsız yol için BM Güvenlik Konseyi daimî üyelik kampanyası (olay zinciri, ilişki ödülleri).
- **Hatay ve Musul sorunu:** Musul'u barışçıl (referandum olayı) ya da askerî yoldan isteme seçeneği.

### 1.5 Hikâye olayları (~10 olay, bazıları odaklara bağlı)
- Atatürk Samsun'da / Anıtkabir'de / Meclis'te: dönüşten sonraki ilk aylar için 3 olay (istikrar, savaş desteği, parti popülerliği).
- Muhalefetin tepkisi, ordunun ikilemi, dünyanın tepkisi (Yunanistan, ABD, Rusya'dan birer olay; ilişki değişiklikleri).
- 29 Ekim 2023: Cumhuriyet'in 100. yılı süper olayı (var olan "Turkey's Centenary" odağına bağla).
- **Ardıl sorunu:** Atatürk'ün sağlığı ve ardılı (plan maddesi TUR.13'ten açık). Bir İnönü benzeri ardıl karakter ve
  devir olayı; kilit (`ATA_locked_party`) CHP'de kaldığı için ağaç bozulmaz.

## 2. Ana ağaç: AKP dönemi (~45 odak, x=24 sütununun iki yanına)

Hepsi tarihî sırayla ana sütundaki ilgili düğümün altına yan dal olarak; ana sütun değişmez.

### 2.1 Dış politika dalı (2002-2020, ~14 odak, sütunun solu x≈15-22)
- Stratejik Derinlik → **Sıfır Sorun Politikası** (komşularla ilişki, ticaret).
- AB Müzakereleri Başladı (2005) → var olan "AB ile Yakın Bağlar" odağına bağla.
- Mavi Marmara (2010) → İsrail ilişkisi düşer, İslam dünyasında nüfuz.
- **Arap Baharı** → Suriye iç savaşı seçimi: muhalefeti destekle / Esad'la uzlaş (karşılıklı dışlayan).
- Rusya Uçak Krizi (2015) → yaptırım olayı; ardından **Rusya ile Barış** (S-400, Türk Akımı; var olan F-35 paneliyle etkileşim).
- **Fırat Kalkanı → Zeytin Dalı → Barış Pınarı**: Kuzey Suriye operasyonları (PKK saldırganlığını düşürür, savaş hedefleri/durum çekirdekleri yok, nüfuz ve ordu tecrübesi).
- Libya'ya Destek (2020), Karabağ'a Destek (2020, var olan Azerbaycan kararlarıyla), Katar Üssü.

### 2.2 Büyük projeler dalı (~12 odak, sütunun sağı x≈30-40, var olan altyapı dalıyla birleşir)
- İstanbul Havalimanı, Yavuz Sultan Selim Köprüsü, Osmangazi Köprüsü, 1915 Çanakkale Köprüsü, Avrasya Tüneli: her biri
  bina + altyapı, bazıları turizm puanı (`TUR_tourism_quantity`).
- **Şehir Hastaneleri** ve Sağlıkta Dönüşüm: sağlık maliyeti, istikrar.
- **TOGG:** sivil sanayi, araştırma; **Hızlı Tren** (Ankara-İstanbul, Ankara-Konya).
- Kanal İstanbul tartışması: var olan "Kanal İstanbul'u Durdur" ile çatallanan bir seçim.

### 2.3 İç siyaset ve kriz dalı (~12 odak, ana sütunun hemen yanında)
- **2010 Anayasa Referandumu** (var olan olay `Turkey.69`'a bağla).
- **Çözüm Süreci (2013-15):** PKK sistemine bağlanır; başarılı giderse PKK saldırganlığı düşer, Temmuz 2015 tırmanışı
  yumuşar, başarısız olursa sert. Var olan "Kürtlere Haklar", "TRT 6" odaklarıyla tek zincir.
- **17-25 Aralık 2013:** Gülen çatışmasını erken başlatan olay ve seçim (var olan Gülen odaklarının öncesi).
- **2017 Başkanlık Referandumu → Başkanlık Sistemine Geçiş:** cumhurbaşkanlığı seçim paneliyle bağ; siyasi güç ve meclis değişkenleri.
- **2018 Kur Krizi** (Ağustos 2018): faiz/borç sistemine gerçek bir kriz, çıkışı odaklar ve BDDK kararlarıyla.
- **2019 İstanbul Seçimi:** belediye seçim paneline (`TUR_municipality_race`) bağlı, sonucu değiştiren bir odak/olay.

### 2.4 Savunma sanayi dalı (~7 odak, sol askerî bölümle birleşir)
- SİHA Programı (2014 öncesi Bayraktar TB2 hazırlığı, var olan "Turkish Drones"a bağla), ASELSAN/ROKETSAN Yatırımları,
  MİLGEM, Altay'ın devamı, Yerli Motor Programı. Ödüller: araştırma bonusları, askerî fabrika, teçhizat adlarıyla uyumlu.

## 3. Uygulama kuralları (her iki ağaç için)
- Yerleşim `tools/focus_layout.py` ile; boş sütunlar önce ölçülür. Yeni odaklar mümkünse 35 gün (küçük) / 45-55 gün (büyük).
- Her odağa: İngilizce ad ve açıklama (ı ş ğ yok), Türkçe paket satırı, arama filtresi, AI ağırlığı (`tools/add_ai_weights.py` kalıbı).
- İkonlar: var olan `GFX_focus_TURNEW_*` ve `tn_*` setinden; yeni ikon gerekirse TUR.12'deki kalıp.
- Savaş ve toprak odaklarında `bypass` ve hedef ülke kontrolleri (TUR.14'te 34 savaş odağına eklendi).
- Her yeni ruhun bir kalkış yolu olmalı; `tools/reach_scan.py` sonrası çalıştırılır.
- Toplu oyun testi: Atatürk yolunu 2001-2010, AKP yolunu 2002-2020 en az bir kez hızlı oyna.

## 4. Kullanıcı kararı gerekenler
1. Reformizm ve Devrimcilik tek ok (İnkılapçılık) olarak birleşsin mi?
2. Atatürk yolunda Musul için askerî seçenek olsun mu, yalnızca barışçıl mı?
3. AKP dış politika dalında Suriye operasyonları toprak versin mi (yalnızca nüfuz ve tecrübe önerildi)?
4. Kaç sürüme bölünsün? Öneri: TUR.16 = Atatürk (1.1-1.3 + Altı Ok), TUR.17 = Atatürk finali + AKP dış politika ve
   projeler, TUR.18 = AKP iç siyaset ve savunma.

## 5. Önerilen sıra
1. Atatürk: Devletçilik + "Atanın Mirası" büyüyen ruhu (az iş, his çok).
2. Atatürk: Kemalist ordu dalı ve hikâye olayları.
3. AKP: büyük projeler (en kolay, en görünür) ve Çözüm Süreci (PKK sistemine bağlı, oynanışı değiştirir).
4. AKP: dış politika dalı, ardından iç siyaset ve savunma.
5. Atatürk finali: Balkan Antantı / Sadabat / BM, Altı Okun Tamamlanması süper olayı.

## 6. Ana ağaç: Kıbrıs, askerî dal ve kısa yollar (6 Aralık, kullanıcı bildirimi)

**Sorun:** "Düşmanlarımıza Meydan Oku" sekmesi (demokratik olmayan her hükümete açık) Kıbrıs, Ege adaları ve Trakya
savaşlarını 100 siyasi güç ve 210 günde veriyordu. Paylaşılan Kıbrıs/Ege odak dalı aynı savaşa 5 odakta (~260 gün),
hazırlıklarıyla ulaşıyor, bu yüzden oyuncu dalı atlıyordu ve dal anlamsızlaşıyordu.

**Yapıldı (yerel commit, yayınlanmadı):**
- "Kıbrıs'ta Savaşı Yeniden Başlat" artık Kıbrıs dalında **Doğrudan** ya da **Dolaylı Müdahale** bitince açılıyor.
  "Ege Adalarını Güvenceye Al" ve "Trakya'da Sınır Çatışması" ise Ege dalında **Dönüşü Olmayan Yol** bitince açılıyor.
  Karar yine odak süresi harcamadan paralel ilerleyebilir, yani dalın yerini almıyor, onu hızlandırıyor.
- Dalı olmayan dört ağaç (darbe `MD_TUR_COUP`, MHP `MD_TUR_MHPs`, askerî `MD_TUR_MIL`, TKP `MD_TUR_COM`) kararları eskisi gibi kullanır.
- `tools/reach_scan.py`'ye C5 eklendi: odak dalıyla aynı hedefe savaş veren kararlar.

**Kullanıcı kararı:** "Kürt Hareketlerini Yok Et" kararı Irak Kürdistanı'na (`KUR`) savaşı 100 siyasi güç / 210 günde
veriyor; 9 ağaç aynı savaşa kendi odaklarıyla gidiyor. Tek bir paylaşılan dal yok, bu yüzden kapı koymak her ağaçta
ayrı odak seçmeyi gerektirir. Seçenekler: (a) olduğu gibi kalsın, (b) yalnızca o 9 ağaçta kapatılsın, diğerlerinde kalsın,
(c) 2004 PKK dönüşüne ya da PKK saldırganlığına bağlansın.

**Ana ağacın askerî dalı (x≈5-17, ~22 odak):** boş değil ama ince. Ödüller çoğunlukla doktrin indirimi ve teknoloji bonusu.
- Uyumsuzluk: "Akdeniz Tatbikatı" kara doktrini indirimi veriyor, deniz olmalı. (Küçük düzeltme.)
- Öneriler (6-8 odak): ISAF / NATO Afganistan görevi (ordu tecrübesi, ABD ilişkisi), F-16 ve Leopard modernizasyonu
  (teçhizat adlarıyla uyumlu), MİLGEM ve milli gemi zinciri (TUR.13 gemi adları), Profesyonel Ordu reformu
  (askere alma yasası seçimi), 2016 sonrası Milli Savunma Üniversitesi (ordu sadakati, darbe riski).
- Türk Birliği dalı (75 odak) dolu; ayrıca ele alınmadı.

**Genel kural (bundan sonra):** bir karar, bir odak dalının sonucunu veriyorsa ya dala bağlanır (kapı) ya da dalın
olmadığı ağaçlara sınırlanır. Her sürümden önce `reach_scan.py` C5 okunur.
