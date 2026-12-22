# 2020-2026 araştırması: modda ne var, ne eklenebilir

22 Aralık 2026. Bu dosya nottur. Güncelleme: ilk 15 konu ve kalan 45 konu aynı gün moda eklendi (`Turkey.768`-`823`, 10 odak).

## 1. Kısa özet

| | Sayı |
|---|---|
| İncelenen konu | 422 |
| Modda var | 350 (338 tarihli olay, 12 odak ya da sistem) |
| Yarım | 23 |
| Yok, eklenebilir | 37 |
| Eklenmemeli | 12 |
| Tarihi yanlış olay (düzeltme) | 3 |

Yarım ve yok olan 60 konunun 47 tanesi ayrıntılı, düşük öncelikli 13 tanesi kısaltılmış olarak 3. bölümün sonunda.

**İlk 15, öncelik sırasıyla**

| # | Konu | Biçim | Neden önce bu |
|---|---|---|---|
| 1 | F-35 kapısı aralanıyor (2026) | Seçenekli olay | 724 bir yere varmıyor, bu ona sonuç veriyor |
| 2 | PKK çerçeve yasası ve MGK teyidi (2026) | Odak | Süreç dalı komisyonda bitiyor |
| 3 | İran füzeleri ve Patriotlar (2026) | Seçenekli olay | NATO ile Tahran arasında gerçek seçim |
| 4 | Hürmüz enerji şoku (2026) | Olay + süreli ruh | MD'nin `HORMUZ_BLOCKED` bayrağı hazır, Türkiye tepkisi yok |
| 5 | NATO Ankara Zirvesi (2026) | Odak | `TUR_akp_nordic_nato` dalının doğal sonu |
| 6 | Mutlak butlan ve Yeni Parti (AKP iktidarında) (2026) | İki olay | AKP oyuncusu yılın en büyük siyasi olayını görmüyor |
| 7 | Fon krizi (2026) | Olay + süreli ruh | Hangi iktidar olursa olsun çalışır, ekonomi danışmanıyla uyumlu |
| 8 | TUSAŞ saldırısı (2024) | Seçenekli olay | 752 ile aynı haftada, süreç-misilleme gerilimi |
| 9 | ABD'nin CAATSA yaptırımı (olay ayağı) (2020) | Olay | Yaptırım şu an yalnız odak seçilirse geliyor |
| 10 | EYT: emeklilikte yaşa takılanlar (2023) | Seçenekli olay | Oy ile bütçe arasında temiz bir takas |
| 11 | Mekke Paktı ve Doha imzaları (2026) | Odak + seçenek | 2026'nın en büyük dış politika adımı |
| 12 | SDG'nin Şam'a katılması (2026) | Odak | Esad sonrası dalın ikinci adımı |
| 13 | Yıllık enflasyon %85,5 (2022) | Seçenekli olay | KKM ile Şimşek arasındaki boşluk |
| 14 | KAAN'ın ilk uçuşu (2024) | Olay | Kızılelma ve HÜRJET var, KAAN yok |
| 15 | HDP kapatma davası (2021) | Seçenekli olay | 495 davadan söz ediyor, dava yok |

**Yeni içerikten önce: üç tarih düzeltmesi.** Pencere hem `events/Turkey.txt` hem `common/scripted_effects/TUR_polled_event_dispatcher.txt` içinde değişmeli.

| Olay | Şimdiki pencere | Gerçek tarih | Kaynak |
|---|---|---|---|
| Turkey.305 Soylu'nun istifası | 13.4.2021 - 13.5.2021 | 12 Nisan 2020 | https://www.evrensel.net/haber/401999/icisleri-bakani-suleyman-soylu-istifa-etti-erdogan-kabul-etmedi |
| Turkey.457 Paludan'ın Kur'an yakması | 26.1.2022 - 26.2.2022 | 21 Ocak 2023 | https://www.aljazeera.com/news/2023/1/21/turkey-cancels-swedish-minister-visit-over-right-wing-protest |
| Turkey.653 Antalya teleferik kazası | 21.2.2024 - 21.3.2024 | 12 Nisan 2024 | https://medyascope.tv/2024/04/12/antalyada-teleferik-kazasi-1-olu-7-yarali/ |

**Maddelerde geçen kısaltmalar**

- **[HERKES]:** `tag = TUR`, tarih penceresi, `has_capitulated = no`.
- **[AKP]:** [HERKES] + `neutrality_neutral_muslim_brotherhood_are_in_power = yes` + `NOT` bloğu: `has_government = fascism`, `TUR_MAFIATIC_TR`, `ERDOGAN_NOT_ACHIEVED`.
- **Olay ekleme:** olay `events/Turkey.txt` içine, aynı tetik dispatcher dosyasına, `immediate = { set_country_flag = TUR_evf_Turkey_N }`. En yüksek 700'lü numara 767; yeni olaylar `Turkey.768`'den sırayla başlar (eklemeden önce yeniden bakın). Haber olayları `Turkey_news.52`'den.
- **Metin:** EN `localisation/english/events_TUR_l_english.yml`, TR `turkish_pack/localisation/english/replace/zz_TR_events_TUR_l_english.yml`. Olay başlıklarında ı, ş, ğ yazılmaz; bu yüzden aşağıdaki TR başlıklarda i, s, g var.
- **Odak ekleme:** spec dosyasına yazılıp `tools/gen_focus.py` ile üretilir. small / medium / large = 35 / 45 / 55 gün.
- **Parti desteği:** 12 AKP, 3 CHP, 20 MHP. **Görüş:** `new_embassies`, `military_cooperation`, `note_of_protest`, `diplomatic_insults` modda hazır. Hazine sayıları milyar dolar.
- **Sayıların ölçüsü:** 667 −100 siyasi güç ve 275 günlük ruh; 668 hazine −10; 716 −0.02 istikrar; 723 +15 siyasi güç, CHP +0.01; 754 +0.03 istikrar, +50 siyasi güç; `TUR_akp_nordic_nato` +75 siyasi güç; `TUR_akp_caatsa_idea` −%5 silah üretimi, 730 gün. Öneriler bu aralıkta.

## 2. Modda var

### Odaklar ve sistemler

| Konu | Tarih | Yer |
|---|---|---|
| COVID-19 salgını ve aşı | 2020-2022 | COVID paneli, `TUR_the_vaccination`, `TUR_buy_chinese_vaccines` |
| Albayrak'ın istifası | 8 Kas 2020 | `TurkeyF.9` (odak üzerinden) |
| Bahar Kalkanı (İdlib) | Şub-Mar 2020 | `TUR_akp_spring_shield`, olay 163 |
| Pazarkule sınır krizi | Şub-Mar 2020 | `TUR_akp_pazarkule` |
| KKM ve Şimşek programı | Ara 2021, Haz 2023 | `TUR_akp_kkm`, `TUR_akp_simsek_program` |
| Tahıl koridoru ve Montrö | 2022 | `TUR_akp_grain_corridor`, `TUR_akp_montreux`, 439/763, 428 |
| Finlandiya-İsveç'in NATO üyeliği | 2022-2024 | `TUR_akp_nordic_nato`, 436, 635 |
| İsrail'le ticaretin durması | 2024 | `TUR_akp_gaza_trade_halt`, 762 |
| Esad'ın düşüşü | 8 Ara 2024 | 751 (duruma bağlı), `TUR_akp_post_assad_syria` |
| Terörsüz Türkiye, PKK'nın feshi, komisyon | 2024-2025 | 752-756, `TUR_akp_terror_free_turkey`, `TUR_akp_pkk_dissolves`, `TUR_akp_peace_commission` |
| 2024 yerel seçimi, İmamoğlu dosyası | 2024-2025 | `TUR_akp_2024_local`, `TUR_akp_imamoglu_case`, 651, 667 |
| CHP'nin mutlak butlan ve yeni parti yolu | 2026 | `CHP_nullity_case`, `CHP_found_new_party` (yalnız CHP ağacı) |

### Tarihli olaylar

Başlıklar oyundaki hâliyle, tarih olay penceresinin başlangıcıdır (gerçek günden birkaç gün sapabilir). Hepsi `events/Turkey.txt` içinde.

<details><summary><b>2020</b>: 32 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 1 Oca | Merkez Bankasi Faizi 3,4'e Ayarladi | Turkey.397 |
| 1 Oca | Merkez Bankasi Faizi 4,5'e Ayarladi | Turkey.398 |
| 6 Oca | MIT'in Yeni Binasi | Turkey.159 |
| 8 Oca | Gazprom TürkAkim Projesini Tamamladi | Turkey.445 |
| 10 Oca | Koronavirüs Bilim Kurulu'nun Olusturulmasi | Turkey.160 |
| 15 Oca | Vikipedi Yasagini Kaldirdik | Turkey.161 |
| 24 Oca | 2020 Elazig Depremi | Turkey.179 |
| 24 Oca | 2020 Elazig Depremi | Turkey.470 |
| 5 Şub | Pegasus Hava Yollari 2193 Sefer Sayili Uçus | Turkey.162 |
| 23 Şub | 2020 Iran-Türkiye Depremleri | Turkey.178 |
| 27 Şub | Suriye Saldirisi! | Turkey.163 |
| 9 Mar | DEVA'nin Kurulusu | Turkey.202 |
| 11 Mar | Türkiye'de Ilk COVID-19 Vakasi | Turkey.164 |
| 23 Nis | Türkiye Büyük Millet Meclisi'nin 100. Yil Dönümü | Turkey.165 |
| 5 May | Dolar 7,2'ye Yükseldi | Turkey.271 |
| 14 Haz | 2020 Bingöl Depremi | Turkey.177 |
| 15 Haz | Erdogan "Kader" Konusmasini Yapti | Turkey.620 |
| 26 Haz | #OYMOYYOK Etiketi | Turkey.359 |
| 3 Tem | Bir Patlama Meydana Geldi! | Turkey.166 |
| 6 Tem | Gelibolu'da Orman Yangini | Turkey.167 |
| 10 Tem | Ayasofya Meselesi | Turkey.168 |
| 1 Ağu | Prompter Kazasi | Turkey.360 |
| 21 Ağu | Karadeniz'de Dogalgaz Bulduk | Turkey.169 |
| 21 Ağu | Kariye Kilisesi Meselesi | Turkey.170 |
| 17 Eyl | Türkiye'nin Ilk Uçan Arabasi Tanitildi | Turkey.171 |
| 19 Eyl | Memleket Partisi'nin Kurulusu | Turkey.203 |
| 27 Eyl | Azerbaycan'a Destek! | Turkey.172 |
| 11 Eki | Hatay'da Orman Yangini | Turkey.173 |
| 17 Eki | Karadeniz'de Yeni Dogalgaz Bulduk | Turkey.174 |
| 26 Eki | Dolar 8,05'e Yükseldi | Turkey.272 |
| 30 Eki | 2020 Ege Denizi Depremi | Turkey.175 |
| 30 Eki | 2020 Ege Denizi Depremi | Turkey.469 |

</details>

<details><summary><b>2021</b>: 62 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 1 Oca | Yeni Anayasa Için Hazirliklar | Turkey.209 |
| 4 Oca | Bogaziçi Protestolari | Turkey.211 |
| 8 Oca | Türksat 5A Firlatildi | Turkey.212 |
| 14 Oca | Uber Geri Döndü | Turkey.308 |
| 17 Şub | 15 Temmuz Kahramani Ali Demir IYI Parti'ye Katildi | Turkey.299 |
| 2 Mar | Insan Haklari Eylem Plani | Turkey.213 |
| 3 Mar | IYI Parti'nin Konusmasi | Turkey.205 |
| 4 Mar | Tatvan Helikopter Kazasi | Turkey.220 |
| 16 Mar | Sedat Peker'in Videolari | Turkey.337 |
| 20 Mar | Türkiye Istanbul Sözlesmesi'nden Çekildi | Turkey.221 |
| 20 Mar | Recep Tayyip Erdogan'in Konusmasi | Turkey.225 |
| 4 Nis | 104 Emekli Amiralin Bildirisi | Turkey.219 |
| 7 Nis | Çin'in Ankara Büyükelçisi Bakanliga Çagrildi | Turkey.282 |
| 10 Nis | CHP'nin Pankartlari | Turkey.222 |
| 11 Nis | Twitter'da Aleyhimize Tepki | Turkey.223 |
| 11 Nis | Ülke Genelinde Protestolar | Turkey.224 |
| 13 Nis | Süleyman Soylu Istifa Etti | Turkey.305 |
| 24 Nis | ABD Ermeni Soykirimini Tanidi | Turkey.547 |
| 4 May | Devlet Bahçeli 100 Maddelik Anayasayi Açikladi | Turkey.298 |
| 5 May | Eski Genelkurmay Baskani Ilker Basbug Hakkinda Dava Açildi | Turkey.297 |
| 11 May | Israil'e Protestolar | Turkey.281 |
| 22 May | AKP'den CHP'ye Karsi Animasyonlu Propaganda | Turkey.320 |
| 23 May | Binali Yildirim Açiklama Yapti | Turkey.307 |
| 1 Haz | Deniz Salyasi Marmara Denizi'ni Istila Etmeye Basladi | Turkey.317 |
| 6 Haz | Devlet Bahçeli'nin Açiklamasi | Turkey.304 |
| 1 Tem | Mehmet Aydin Teslim Oldu | Turkey.339 |
| 8 Tem | Akinci SIHA Irtifa Rekoru Kirdi | Turkey.330 |
| 9 Tem | Recep Tayyip Erdogan Diyarbakir'i Ziyaret Etti | Turkey.335 |
| 14 Tem | Hayvanlari Koruma Kanunu | Turkey.334 |
| 15 Tem | Melih Bulu Görevden Alindi | Turkey.336 |
| 19 Tem | Cumhurbaskani Recep Tayyip Erdogan Müjdeyi Verdi | Turkey.331 |
| 21 Tem | Afganistan'daki Türk Görevi | Turkey.341 |
| 28 Tem | Tanju Özcan Siginmacilara Karsi Konustu | Turkey.332 |
| 28 Tem | Teröristlerle Çatisma | Turkey.338 |
| 28 Tem | Türkiye'nin Dört Bir Yaninda Orman Yanginlari | Turkey.346 |
| 30 Tem | PKK Yanginlari Çikardigini Kabul Etti | Turkey.350 |
| 30 Tem | Izmir'deki HDP Binasina Saldiri | Turkey.352 |
| 30 Tem | Kürt Aileye Provokatif Saldiri | Turkey.353 |
| 31 Tem | Mete Gazoz Olimpiyat Sampiyonu Oldu | Turkey.354 |
| 1 Ağu | Muharrem Ince Istifa Etti | Turkey.323 |
| 1 Ağu | Türkiye'den Yunanistan'a Tepki | Turkey.358 |
| 11 Ağu | Karadeniz Sular Altinda | Turkey.496 |
| 25 Ağu | Ekrem Imamoglu CHP'de Güçleniyor | Turkey.324 |
| 25 Ağu | "Hudut Namustur" Pankartlari | Turkey.361 |
| 26 Ağu | Zafer Partisi'nin Kurulusu | Turkey.433 |
| 1 Eyl | Yangin Söndürüldü | Turkey.351 |
| 6 Eyl | Erdogan Yeni Kitabini Yayimladi | Turkey.369 |
| 7 Eyl | Mansur Yavas IYI Parti'de Güçleniyor | Turkey.325 |
| 12 Eyl | Erdogan Erken Seçim Için Bastiriyor | Turkey.326 |
| 14 Eyl | Mansur Yavas 2021 Dünya Belediye Baskani Ödülü'nü Kazandi | Turkey.505 |
| 26 Eyl | Merkez Bankasi Faizi 12'ye Indirdi | Turkey.451 |
| 17 Eki | Recep Tayyip Erdogan Afrika Turuna Basladi | Turkey.368 |
| 22 Eki | Merkez Bankasi Faizi 16'ya Indirdi | Turkey.382 |
| 1 Kas | CHP'nin Yeni Cumhurbaskani Adayi | Turkey.204 |
| 17 Kas | CHP ve IYI Parti Erken Seçim Çagrisi Yapti | Turkey.388 |
| 17 Kas | Binali Türk Konseyi'nin "Aksakal"i Oldu | Turkey.389 |
| 17 Kas | Akaryakittaki Büyük Zamlar Kuyruklara Yol Açti | Turkey.391 |
| 3 Ara | CHP'den TÜIK Binasi Önünde Protesto | Turkey.509 |
| 4 Ara | CHP'nin Mersin Mitingi | Turkey.400 |
| 5 Ara | Türkiye Barolar Birligi Yeni Baskanini Seçti | Turkey.402 |
| 7 Ara | Dolar 13,50 Lirayi Gördü | Turkey.404 |
| 25 Ara | Dolar 16,42 Lirayi Gördü | Turkey.405 |

</details>

<details><summary><b>2022</b>: 41 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 1 Oca | Türk Lirasi Canlaniyor | Turkey.409 |
| 1 Oca | Erken Seçim Konusunda Anlasma | Turkeys.9206 |
| 19 Oca | Kenan Yasar Anayasa Mahkemesi'ne Seçildi | Turkey.413 |
| 24 Oca | Kar Istanbul'u Esir Aldi | Turkey.418 |
| 24 Oca | Devlet Bahçeli Dikkat Çekti | Turkey.456 |
| 26 Oca | Rasmus Paludan Türk Büyükelçiligi Önünde Kur'an Yakti | Turkey.457 |
| 3 Şub | Atatürk Heykeline Yapilan Saldiriya Halkin Tepkisi | Turkey.420 |
| 3 Şub | Erken Seçimler | Turkeys.9207 |
| 11 Şub | Alti Muhalefet Lideri Birlesti | Turkey.422 |
| 12 Şub | "Altili Masa"nin Kurulusu | Turkey.459 |
| 27 Şub | Montrö Açiklamasi | Turkey.428 |
| 28 Şub | 28 Subat Mutabakat Metni | Turkey.423 |
| 10 Mar | Antalya Diplomasi Forumu'nda Baris Görüsmeleri | Turkey.426 |
| 12 Mar | Bayraktar Kizilelma MIUS Halka Tanitildi | Turkey.425 |
| 22 Mar | Furkan Vakfi'na Polis Saldirisi | Turkey.427 |
| 22 Mar | ESK Et Fiyatlarina Dev Zam Yapti | Turkey.432 |
| 22 Mar | Finlandiya ve Isveç NATO'ya Katilmak Istiyor | Turkey.436 |
| 26 Mar | Istanbul Bogazi'nda Mayin Tespit Edildi | Turkey.431 |
| 30 Mar | Istanbul'da Baris Görüsmeleri | Turkey.429 |
| 7 Nis | ABD F-16 Satmaya Hazirlaniyor | Turkey.430 |
| 17 Nis | Pençe-Kilit Harekâti | Turkey.760 |
| 5 May | Zafer Partisi Lideri Içisleri Bakanina Düello Teklif Etti | Turkey.435 |
| 22 May | Türk Disisleri Bakani Israil'i Ziyaret Etti | Turkey.444 |
| 27 May | Kiliçdaroglu SADAT'a Yüklendi | Turkey.434 |
| 17 Haz | Türk-Yunan Deniz Siniri Krizi | Turkey.443 |
| 28 Haz | Türkiye NATO'da Pazarlik Yapiyor | Turkey.437 |
| 15 Tem | Çesme Ormani Yaniyor | Turkey.438 |
| 20 Tem | Tahil Koridoru Görüsmeleri | Turkey.439 |
| 20 Tem | Turkey Adini Türkiye Olarak Degistirdi | Turkey.442 |
| 22 Tem | Karadeniz Tahil Girisimi | Turkey.763 |
| 31 Tem | KPSS Krizi | Turkey.448 |
| 4 Eki | Yeni Bir Medya Yasasi Açiklandi | Turkey.449 |
| 11 Eki | CHP Medya Yasasinin Iptali Için Dilekçe Verdi | Turkey.450 |
| 20 Eki | Merkez Bankasi Faizi 10,5'e Indirdi | Turkey.452 |
| 16 Kas | Istanbul Istiklal Caddesi'nde Bombali Saldiri | Turkey.453 |
| 20 Kas | Pençe-Kiliç Harekâti | Turkey.761 |
| 22 Kas | Mansur Yavas Ankapark'i Açmayi Kabul Etti | Turkey.499 |
| 28 Kas | Ümit Özdag Mayinlarla Geldi | Turkey.544 |
| 28 Kas | Gemi Tartismasi | Turkey.545 |
| 14 Ara | Ekrem Imamoglu'na Suç Isnadi | Turkey.535 |
| 30 Ara | Sinan Ates Suikasti | Turkey.454 |

</details>

<details><summary><b>2023</b>: 100 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 1 Oca | Türk Uzay Programi | Turkey.273 |
| 1 Oca | Merkez Bankasi Faizi 9,5'e Indirdi | Turkey.530 |
| 12 Oca | Özgür Özel Içisleri Bakanina Yüklendi | Turkey.455 |
| 23 Oca | Nebatinomi | Turkey.543 |
| 28 Oca | "Altili Masa"nin Ortak Politikalar Mutabakat Metni Yayimlandi | Turkey.461 |
| 1 Şub | Çesitli Konsolosluklardan Uyarilar | Turkey.460 |
| 2 Şub | Ümit Özdag ve Muharrem Ince Ittifak Kurdu | Turkey.473 |
| 4 Şub | Kiliçdaroglu Bir Gençle Konustu | Turkey.462 |
| 6 Şub | Pazarcik Depremi | Turkey.464 |
| 6 Şub | Pazarcik Depremi | Turkey.467 |
| 6 Şub | Pazarcik Depremi | Turkey.468 |
| 11 Şub | Deniz Baykal'in Vefati | Turkey.465 |
| 23 Şub | Görünmeyen Finansal Çalkanti: Faiz 8,5'e Indirildi | Turkey.531 |
| 24 Şub | Tribünlerde Hükümet Karsiti Protestolar | Turkey.475 |
| 1 Mar | Ukrayna ve Finlandiya Türk Birligi'ne Gözlemci Oldu | Turkey.386 |
| 1 Mar | HDP YSP'ye Dönüstü | Turkey.495 |
| 3 Mar | IYI Parti Altili Masadan Kalkti | Turkey.471 |
| 4 Mar | Özdag-Ince Ittifakinin Sonu | Turkey.474 |
| 6 Mar | IYI Parti Altili Masaya Geri Döndü | Turkey.476 |
| 6 Mar | Kiliçdaroglu Millet Ittifaki'nin Cumhurbaskani Adayi Oldu | Turkey.477 |
| 11 Mar | ATA Ittifaki Sinan Ogan’i Aday Gösterdi | Turkey.742 |
| 14 Mar | TOGG Gündelik Hayata Giriyor | Turkey.484 |
| 15 Mar | Adiyaman'da Sel | Turkey.479 |
| 16 Mar | HDP ve TIP Yeni Bir Ittifak Kurdu | Turkey.548 |
| 18 Mar | Gaziantep'te Siddetli Dolu | Turkey.480 |
| 18 Mar | HÜRJET'in Ilk Uçusu | Turkey.485 |
| 19 Mar | Ilk Bor Karbür Tesisi | Turkey.486 |
| 23 Mar | HÜDA PAR AK Parti'nin Safina Katildi | Turkey.483 |
| 24 Mar | Yeniden Refah ve AK Parti Ittifaki | Turkey.481 |
| 24 Mar | HÜDA PAR'a Saldirilar | Turkey.617 |
| 4 Nis | IYI Parti Binasina Saldiri | Turkey.513 |
| 4 Nis | HDP Seçimi Ilk Turda Bitirmeyi Planliyor | Turkey.514 |
| 7 Nis | Mahir Akkoyun Tutuklandi | Turkey.489 |
| 9 Nis | TCG Anadolu | Turkey.487 |
| 9 Nis | Muharrem Ince'den Uzay Madenciligi Vaadi | Turkey.501 |
| 10 Nis | DSP AK Parti'nin Yaninda | Turkey.515 |
| 13 Nis | Kizilay Skandali | Turkey.488 |
| 13 Nis | IYI Parti Fahrettin Altun'a Yüklendi | Turkey.490 |
| 13 Nis | Cem Saygi Skandali | Turkey.500 |
| 15 Nis | Süleyman Soylu Muhalefete Yüklendi | Turkey.491 |
| 15 Nis | IMECE Uzaya Gönderildi | Turkey.504 |
| 17 Nis | Istanbul Finans Merkezi | Turkey.503 |
| 18 Nis | Zafer Partisi'nin Kampanyasi | Turkey.512 |
| 19 Nis | Mansur Yavas'tan Sert PKK Çikisi | Turkey.492 |
| 20 Nis | Mehmet Simsek AK Parti'yi Geri Çevirdi | Turkey.482 |
| 20 Nis | Pazarcik Hortumu | Turkey.510 |
| 21 Nis | Erdogan'in Dogal Gaz Politikasi | Turkey.506 |
| 21 Nis | AK Parti Güdümlü Kiliçdaroglu Saldirisi | Turkey.507 |
| 27 Nis | Akkuyu Nükleer Santrali'nin Açilis Töreni | Turkey.519 |
| 29 Nis | Ali Yesildag'in Skandal Açiklamalari | Turkey.532 |
| 30 Nis | Süleyman Soylu: 14 Mayis Bir Darbe Girisimi | Turkey.518 |
| 1 May | Erdogan Ilk Türk Uzay Yolcularini Açikladi | Turkey.516 |
| 1 May | Erdogan'in Sagligina Dair Yeni Endiseler | Turkey.517 |
| 1 May | TIP'in 1 Mayis Mitingleri | Turkey.521 |
| 4 May | Erdogan Yeni Petrol Rezervlerini Açikladi | Turkey.520 |
| 4 May | The Economist Erdogan'a Yüklendi | Turkey.533 |
| 5 May | Seçim Güvenligine Dair Endiseler | Turkey.528 |
| 5 May | HÜDA PAR Seçim Standina Halk Saldirisi | Turkey.529 |
| 7 May | CHP'nin ve Kiliçdaroglu'nun 2023 Mitingleri | Turkey.522 |
| 7 May | AKP'nin ve Erdogan'in 2023 Mitingleri | Turkey.523 |
| 7 May | Istanbul Borsasi'nda Kötü Gidisat | Turkey.537 |
| 8 May | Erzurum Saldirisi! | Turkey.534 |
| 8 May | Kemal Dervis'in Vefati | Turkey.542 |
| 11 May | Erdogan Televizyonda Gençlerle Konustu | Turkey.536 |
| 11 May | Muharrem Ince Yaristan Çekildi | Turkey.539 |
| 11 May | Yenilenen Kiz Kulesi | Turkey.540 |
| 11 May | Muharrem Ince Yaristan Çekilmedi | Turkey.743 |
| 12 May | Kerem Kinik Istifaya Zorlandi | Turkey.541 |
| 13 May | 2023 Seçim Kampanyasinin Sonu | Turkey.546 |
| 14 May | Büyük 2023 Seçimleri | Turkey.550 |
| 14 May | Muharrem Ince Tarafsizligini Açikladi | Turkey.554 |
| 15 May | Sinan Ogan Destegi Için Pazarlik Sinyali Verdi | Turkey.549 |
| 22 May | Sinan Ogan Erdogan'a Destegini Açikladi | Turkey.552 |
| 24 May | Ümit Özdag Kiliçdaroglu'na Destegini Açikladi | Turkey.553 |
| 25 May | Kemal Kiliçdaroglu Babala TV'de | Turkey.551 |
| 28 May | Büyük 2023 Seçimlerinin Ikinci Turu | Turkey.555 |
| 1 Haz | Dolar 23,60'a Yükseldi | Turkey.565 |
| 3 Haz | Erdogan'in Üçüncü Dönemi | Turkey.558 |
| 3 Haz | Erdogan Politikalarini Yeniden Liberallestiriyor | Turkey.559 |
| 9 Haz | TDP CHP'ye Katildi | Turkey.562 |
| 13 Haz | MKE Patlamasi | Turkey.560 |
| 15 Haz | Muhalefet Kendini Sorguluyor | Turkey.561 |
| 22 Haz | Merkez Bankasi Faizi 15'e Yükseltti | Turkey.610 |
| 8 Tem | Kocaeli'deki TMO Silosunda Patlama | Turkey.623 |
| 19 Tem | Imamoglu'nun Gizli Planlari | Turkey.615 |
| 22 Tem | Merkez Bankasi Faizi 17,5'e Yükseltti | Turkey.611 |
| 27 Tem | Tanju Özcan CHP'den Ihraç Edildi | Turkey.616 |
| 23 Ağu | Merkez Bankasi Faizi 25'e Yükseltti | Turkey.624 |
| 10 Eyl | Ali Yerlikaya Uyusturucu Operasyonlari Baslatti! | Turkey.628 |
| 6 Eki | Incirlik ABD Üssü'ne Protesto | Turkey.626 |
| 9 Eki | Yargitay AYM Kararina Uymayi Reddetti | Turkey.627 |
| 19 Eki | Degisim ve Adalet Yürüyüsü | Turkey.606 |
| 22 Eki | Merkez Bankasi Faizi 30'a Yükseltti | Turkey.630 |
| 26 Eki | Merkez Bankasi Faizi 35'e Yükseltti | Turkey.631 |
| 27 Eki | 16 Ögrenciyi Tasiyan Asansör Düstü | Turkey.632 |
| 28 Eki | AKP'nin Filistin'e Destek Mitingi | Turkey.625 |
| 29 Eki | Türkiye'nin Ilk Yüzyili | Turkey.208 |
| 5 Kas | CHP'nin 38. Olagan Kurultayi | Turkey.629 |
| 24 Kas | Merkez Bankasi Faizi 40'a Yükseltti | Turkey.643 |
| 24 Ara | Merkez Bankasi Faizi 42,5'e Yükseltti | Turkey.644 |

</details>

<details><summary><b>2024</b>: 32 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 2 Oca | Yürüyüsün Ardindan Gerginlik | Turkey.634 |
| 13 Oca | Kuzey Irak'ta Terör Saldirisi | Turkey.641 |
| 18 Oca | Türkiye'nin Ilk Astronotu | Turkey.638 |
| 24 Oca | Merkez Bankasi Faizi 45'e Yükseltti | Turkey.645 |
| 25 Oca | TBMM Isveç'in NATO Üyeligini Onayladi | Turkey.635 |
| 29 Oca | ISID'den Kiliseye Saldiri | Turkey.640 |
| 30 Oca | Milletvekili Can Atalay'in Vekilligi Düsürüldü | Turkey.639 |
| 31 Oca | Demirtas Nobel'e Aday Gösterildi | Turkey.637 |
| 1 Şub | P&G Fabrikasina Silahli Baskin | Turkey.642 |
| 12 Şub | Anagold Faciasi | Turkey.646 |
| 16 Şub | Danistay Karari | Turkey.647 |
| 17 Şub | Yeni Ordu Forsu | Turkey.648 |
| 21 Şub | Belçika'da PKK Yandaslarindan Provokasyon | Turkey.652 |
| 21 Şub | Antalya'da Ölümcül Teleferik Kazasi | Turkey.653 |
| 24 Şub | Karabük Üniversitesi'nde Saglik Skandali | Turkey.650 |
| 21 Mar | Merkez Bankasi Faizi 50'ye Yükseltti | Turkey.649 |
| 31 Mar | 2024 Türkiye Yerel Seçimleri | Turkey.651 |
| 17 Nis | Merkez Bankasi Faizi 46'ya Yükseltti | Turkey.700 |
| 1 May | IYI Parti Müsavat Dervisoglu'nu Yeni Genel Baskani Seçti | Turkey.689 |
| 2 May | Türkiye Israil ile Ticareti Durdurdu | Turkey.762 |
| 30 Haz | Türkiye'de Mülteci Karsiti Olaylar | Turkey.702 |
| 24 Tem | Merkez Bankasi Faizi 43'e Indirdi | Turkey.701 |
| 2 Ağu | Türk Hükümeti Instagram'i Geçici Olarak Yasakladi | Turkey.654 |
| 13 Ağu | Eskisehir'de Biçakli Saldiri | Turkey.703 |
| 11 Eyl | Ortak Türk Alfabesi | Turkey.660 |
| 9 Eki | Türk Hükümeti Discord'u Yasakladi | Turkey.655 |
| 9 Eki | Ahmet Özer'in Tutuklanmasi | Turkey.656 |
| 11 Eki | Türkiye'de Kuzey Isiklari | Turkey.688 |
| 14 Eki | Bir Türk Nobel Ödülü Kazandi | Turkey.659 |
| 22 Eki | Bahçeli: Öcalan Meclis'te Konussun | Turkey.752 |
| 19 Ara | Erdogan Sisi ile Baristi ve Anlasma Yapti | Turkey.691 |
| 26 Ara | Merkez Bankasi Faizi 47,5'e Indirdi | Turkey.697 |

</details>

<details><summary><b>2025</b>: 68 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 2 Oca | Bahçeli Imrali Heyetiyle Görüstü | Turkey.661 |
| 10 Oca | Yeni Yol | Turkey.662 |
| 13 Oca | Riza Akpolat'in Tutuklanmasi | Turkey.706 |
| 20 Oca | Ümit Özdag'in Tutuklanmasi | Turkey.663 |
| 20 Oca | Bolu Grand Otel Yangini | Turkey.664 |
| 23 Oca | Merkez Bankasi Faizi 45'e Indirdi | Turkey.698 |
| 1 Şub | "Yenidogan" Çetesi | Turkey.665 |
| 24 Şub | Türk Hükümeti Van Belediye Baskanini Görevden Aldi | Turkey.658 |
| 27 Şub | Öcalan PKK'ya Silah Birakma Çagrisi Yapti | Turkey.753 |
| 1 Mar | Zorlu Holding CEO'su Istifaya Zorlandi | Turkey.666 |
| 6 Mar | Merkez Bankasi Faizi 42,5'e Indirdi | Turkey.699 |
| 19 Mar | Ekrem Imamoglu'nun Tutuklanmasi | Turkey.667 |
| 19 Mar | Morgan Stanley Borsa Istanbul'dan Ayrildi | Turkey.668 |
| 20 Mar | Ismail Saymaz'in Tutuklanmasi | Turkey.684 |
| 21 Mar | Istanbul Barosu Yönetimi Görevden Alindi | Turkey.670 |
| 25 Mar | 2025 Türkiye Protestolari | Turkey.694 |
| 25 Mar | Saraçhane Mitingleri | Turkey.695 |
| 1 Nis | CHP'nin 2025 Mitingleri | Turkey.693 |
| 2 Nis | 2 Nisan Boykot Kampanyasi | Turkey.672 |
| 4 Nis | Alaattin Köseler'in Tutuklanmasi | Turkey.707 |
| 19 Nis | CHP'nin Yozgat'taki Ikonik Mitingi | Turkey.696 |
| 23 Nis | 2025 Istanbul Depremi | Turkey.686 |
| 4 May | Ana Muhalefet Liderine Saldiri | Turkey.673 |
| 12 May | PKK Kendini Feshetti | Turkey.754 |
| 12 Haz | Radar Gözetimi Skandali | Turkey.715 |
| 17 Haz | Ümit Özdag'in Tahliyesi | Turkey.687 |
| 21 Haz | Fatih Altayli'nin Tutuklanmasi | Turkey.683 |
| 24 Haz | Muharrem Ince CHP'ye Geri Döndü | Turkey.681 |
| 30 Haz | LeMan Protestolari | Turkey.674 |
| 1 Tem | CHP'nin Yeni Cumhurbaskani Adayi | Turkey.478 |
| 1 Tem | Tunç Soyer'in Tutuklanmasi | Turkey.675 |
| 5 Tem | Antalya, Adana ve Adiyaman'in CHP'li Belediye Baskanlari Gözaltina Alindi | Turkey.676 |
| 6 Tem | Metan Gazi 12 Türk Askerinin Canini Aldi | Turkey.677 |
| 8 Tem | TÜRKSAT 6A | Turkey.685 |
| 9 Tem | Sözcü TV Ekranlari Karartti | Turkey.678 |
| 9 Tem | Yapay Zekâ Sohbet Botu Grok Türkiye'de Engellendi | Turkey.679 |
| 10 Tem | Özgür Kabadayi'nin Tutuklanmasi | Turkey.680 |
| 11 Tem | Süleymaniye'de Silahlar Yakildi | Turkey.755 |
| 12 Tem | Erdogan Yeni Koalisyonunu Açikladi | Turkey.682 |
| 28 Tem | Bursa'da Orman Yangini | Turkey.705 |
| 1 Ağu | Sahte Diploma Skandali | Turkey.709 |
| 5 Ağu | Milli Dayanisma Komisyonu | Turkey.756 |
| 8 Ağu | Çanakkale'de Orman Yangini | Turkey.711 |
| 10 Ağu | Balikesir Depremi | Turkey.712 |
| 15 Ağu | Aydin Belediye Baskani Çerçioglu Saf Degistirdi | Turkey.713 |
| 19 Ağu | Inan Güney'in Tutuklanmasi | Turkey.714 |
| 19 Ağu | CHP Istanbul Meselesi | Turkey.737 |
| 8 Eyl | Gürsel Tekin Meselesi | Turkey.727 |
| 11 Eyl | Merkez Bankasi Faizi 40,5'e Indirdi | Turkey.739 |
| 30 Eyl | ABD Ziyaretinde Skandal | Turkey.738 |
| 22 Eki | Babacan ve Simsek Görüsmede | Turkey.718 |
| 23 Eki | Merkez Bankasi Faizi 39,5'e Indirdi | Turkey.740 |
| 27 Eki | Bayrampasa Krizi | Turkey.728 |
| 29 Eki | Gebze'de Bina Çökmesi Felaketi | Turkey.716 |
| 25 Kas | Imrali Ziyareti Tartismasi | Turkey.729 |
| 26 Kas | Mahkemenin Fatih Altayli Karari | Turkey.725 |
| 27 Kas | Papa Ankara'yi Ziyaret Etti | Turkey.736 |
| 29 Kas | Özgür Özel Kurultayda Yeniden Seçildi | Turkey.730 |
| 29 Kas | Papa Volkswagen Arena'da | Turkey.731 |
| 3 Ara | Barzani Türkiye'yi Ziyaret Etti | Turkey.721 |
| 12 Ara | Millî Köpek Parklari Girisimi | Turkey.722 |
| 12 Ara | Imamoglu Hâkim Karsisinda | Turkey.723 |
| 12 Ara | Merkez Bankasi Faizi 38'e Indirdi | Turkey.741 |
| 14 Ara | Kirim Konvoyuna Pusu | Turkey.717 |
| 16 Ara | GAIN'e El Konulmasi | Turkey.726 |
| 19 Ara | Rus Orlan IHA'sinin Sizmasi | Turkey.732 |
| 20 Ara | Sadettin Saran'in Gözaltina Alinmasi | Turkey.733 |
| 23 Ara | Ankara'da Libya Uçagi Düstü | Turkey.719 |

</details>

<details><summary><b>2026</b>: 3 olay</summary>

| Tarih | Konu | Olay |
|---|---|---|
| 1 Oca | THY Boeing Satin Aldi | Turkey.734 |
| 7 Oca | F-35'e Dönüs Müzakereleri | Turkey.724 |
| 7 Oca | Yeni Kota Kararlari | Turkey.735 |

</details>

## 3. Eksik veya yarım

### 2020

#### Oruç Reis ve Limnos çarpışması

**10-12 Ağustos 2020** · öncelik **orta** · iş **küçük**

Türkiye 10 Ağustos'ta Navtex ilan edip Oruç Reis'i Meis güneyine gönderdi. 12 Ağustos'ta Yunan Limnos ile refakatçi TCG Kemalreis çarpıştı; iki taraf manevra sorumluluğunu farklı anlatıyor. Kaynak: [1](https://www.janes.com/defence-intelligence-insights/defence-news/turkey-continues-to-chart-eastern-mediterranean-area-disputed-with-greece-following-frigate-collision), [2](https://www.marinelink.com/news/greek-turkish-warships-minicollision-amid-480936)

- **Modda:** Yarım: `TUR_akp_blue_homeland` odağı doktrini anlatıyor, 443 yalnızca 2022 gerilimi. Kriz olayı yok. Aranan: Oruç Reis, Limnos, Navtex.
- **Biçim:** Seçenekli olay: kriz oyuncuya gelir, ama gerilimi artırmak ya da gemiyi çekmek oyuncunun kararıdır.
- **Nereye:** `events/Turkey.txt`, pencere 2020.8.12 - 2020.9.12. İsteğe bağlı bağ: `TUR_akp_blue_homeland` tamamsa sert seçenek +0.01 savaş desteği fazla verir.
- **Koşullar:** [AKP] + `GRE = { exists = yes }` + `NOT = { has_war_with = GRE }`
- **Metin:** TR Oruç Reis Krizi. "Araştırma gemimizi durdurmaya çalışan bir Yunan firkateyni Kemalreis'e çarptı. Atina ittifakları, Berlin masayı, donanma ise emri bekliyor." / EN *The Oruc Reis Standoff*
- **Seçenekler ve etkiler:**
  - Gemi görevine devam etsin: +0.02 savaş desteği, donanma deneyimi +5, GRE'ye `diplomatic_insults` görüş değiştiricisi.
  - Gemiyi limana çek, Berlin'le konuş: +50 siyasi güç, −0.01 savaş desteği, GRE'ye `new_embassies`.

#### Kapalı Maraş açılıyor, Tatar seçiliyor

**8 ve 18 Ekim 2020** · öncelik **orta** · iş **küçük**

KKTC 8 Ekim'de Kapalı Maraş sahilini 46 yıl sonra halka açtı; BM Güvenlik Konseyi geri dönülmesini istedi. 18 Ekim'de Ersin Tatar cumhurbaşkanı seçildi. Kaynak: [1](https://www.ksat.com/gallery/news/2020/10/08/after-46-years-cypriot-ghost-towns-beach-opens-to-public/), [2](https://www.dailysabah.com/politics/ghost-town-varosha-in-turkish-cyprus-to-open-after-46-years/news), [3](https://www.aljazeera.com/news/2025/10/19/turkish-cypriots-elect-tufan-erhurman-in-northern-cyprus-polls)

- **Modda:** Yok. `TR_north_cyprus` genel Kıbrıs odağı; 331 Erdoğan'ın 2021 'müjdesi'. Aranan: Maraş, Varosha, Tatar. (18 Ekim günü aramada ikinci kaynakla teyit edilmedi; metne yalnızca ay yazılsın.)
- **Biçim:** Olay: KKTC'nin adımı, Ankara destekliyor.
- **Nereye:** `events/Turkey.txt`, pencere 2020.10.8 - 2020.11.8.
- **Koşullar:** [AKP] + `CYP = { exists = yes }` + Türkiye Kıbrıs'ın tamamını almamış olmalı
- **Metin:** TR Maraş Yeniden Açiliyor. "1974'ten beri dikenli telin ardında duran sahile ilk ziyaretçiler girdi. Rum yönetimi bunu uluslararası hukukun ihlali sayıyor." / EN *Varosha Opens Its Beach*
- **Seçenekler ve etkiler:**
  - İki devletli çözümün arkasındayız: +0.02 savaş desteği, +25 siyasi güç, CYP ve GRE'ye `diplomatic_insults`.

#### ABD'nin CAATSA yaptırımı (olay ayağı)

**14 Aralık 2020** · öncelik **yüksek** · iş **küçük**

ABD, S-400 alımı nedeniyle SSB'ye ve dört yöneticisine CAATSA 231 yaptırımı uyguladı. Bir NATO üyesine uygulanan ilk CAATSA kararı; Ekim 2020'deki S-400 test atışının ardından geldi. Kaynak: [1](https://www.janes.com/defence-intelligence-insights/defence-news/us-government-sanctions-turkey-over-s-400-buy), [2](https://bianet.org/english/world/236008-us-sanctions-turkey-s-arms-purchasing-agency-over-s-400s)

- **Modda:** Yarım: `TUR_akp_caatsa` odağı var, ama yaptırımı oyuncu odak seçerse yiyor; seçmezse hiç gelmiyor. Aranan: CAATSA.
- **Biçim:** Olay: yaptırım başa gelir. Odak 'yanıt' olarak kalır.
- **Nereye:** `events/Turkey.txt`, pencere 2020.12.14 - 2021.1.14. Var olan `TUR_akp_caatsa_idea` (−%5 silah fabrikası hızı, −%2 araştırma) 730 gün verilir; odak alınmışsa olay atlanır.
- **Koşullar:** [AKP] + S-400 alınmış olmalı (şu an iz bırakan bayrak yok: `Turkey.340` olayına `set_country_flag = TUR_has_s400` eklenmeli) + `NOT = { has_idea = TUR_akp_caatsa_idea }`
- **Metin:** TR CAATSA Yaptirimlari. "Washington, Rus füzelerinin bedelini kesti: Savunma Sanayii Başkanlığı'na ihracat lisansı yok." / EN *CAATSA Sanctions*
- **Seçenekler ve etkiler:**
  - Kendi yolumuza gideriz: `TUR_akp_caatsa_idea` 730 gün, +0.02 savaş desteği.
  - Müzakere masasını açık tut: aynı ruh 365 gün, −50 siyasi güç.

### 2021

#### Gara operasyonu ve 13 rehine

**10-14 Şubat 2021** · öncelik **orta** · iş **küçük**

Pençe-Kartal 2 harekâtında Gara'daki bir mağarada PKK'nın alıkoyduğu 13 Türk vatandaşının cenazesi bulundu. Ankara infaz edildiklerini söyledi, PKK hava saldırısında öldüklerini öne sürdü. Kaynak: [1](https://www.aljazeera.com/news/2021/2/14/turkey-completes-northern-iraq-operation-against-pkk-minister), [2](https://aa.com.tr/en/middle-east/13-turkish-citizens-executed-by-pkk-found-dead-in-niraq-terror-cave/2144377)

- **Modda:** Yok. `TUR_akp_claw` odağı ve 760/761 sonraki harekâtlar. Aranan: Gara, rehine, Claw-Eagle.
- **Biçim:** Olay: olay günü haberi, seçimsiz; ölüm nedeni resmî açıklamaya atıfla yazılır.
- **Nereye:** `events/Turkey.txt`, pencere 2021.2.14 - 2021.3.14.
- **Koşullar:** [HERKES] + `has_country_flag = TUR_pkk_campaign_started` + `NOT = { has_country_flag = TUR_PKK_tamed }`
- **Metin:** TR Gara. "Milli Savunma Bakanlığı, Gara'daki mağarada alıkonulan 13 vatandaşın naaşına ulaşıldığını açıkladı. Ülke yasta, Meclis'te kurtarma planı tartışılıyor." / EN *Gara*
- **Seçenekler ve etkiler:**
  - Hesabı sorulacak: +0.03 savaş desteği, −0.02 istikrar, `TUR_PKK_aggro` +5.

#### HDP kapatma davası

**17 Mart 2021 (kabul 21 Haziran 2021; hazine yardımı blokesi 5 Ocak - 9 Mart 2023)** · öncelik **yüksek** · iş **küçük**

Yargıtay Başsavcısı HDP'nin kapatılması için dava açtı. AYM iddianameyi 21 Haziran'da oybirliğiyle kabul etti; 2023'te hazine yardımını bloke edip iki ay sonra kaldırdı. Parti 2023 seçimine Yeşil Sol listesiyle girdi. Kaynak: [1](https://www.aljazeera.com/news/2021/6/21/turkeys-top-court-puts-pro-kurdish-third-largest-party-on-trial), [2](https://bianet.org/haber/constitutional-court-lifts-blocking-of-treasury-aid-to-hdp-275440)

- **Modda:** Yarım: 495 (Yeşil Sol Parti) davadan söz ediyor, dava olayı yok; MHP ağacında `AU_disband_kurdish_parties` bambaşka bir yol. Aranan: kapatma davası, closure case.
- **Biçim:** Seçenekli olay: dava başa gelir, hükümetin tavrı seçimdir. Seçim 495'e bayrakla bağlanır.
- **Nereye:** `events/Turkey.txt`, pencere 2021.3.17 - 2021.4.17; bayrak `TUR_hdp_case_open`. 495'in metni bayrağa göre değişmez, yalnızca koşulu gevşetilir.
- **Koşullar:** [AKP] + `NOT = { has_completed_focus = AU_disband_kurdish_parties }`
- **Metin:** TR HDP'ye Kapatma Davasi. "Yargıtay Başsavcısı, Meclis'in üçüncü büyük partisinin kapatılmasını istedi. Karar Anayasa Mahkemesi'nin." / EN *The Closure Case Against the HDP*
- **Seçenekler ve etkiler:**
  - Yargının işine karışmayız: +0.01 MHP (indeks 20), −0.02 istikrar, `TUR_PKK_aggro` +5.
  - Parti kapatmaya karşıyız: −50 siyasi güç, +0.01 istikrar, MHP −0.01.

#### Merkez Bankası başkanı bir gecede değişti

**8 Kasım 2020 - 20 Mart 2021** · öncelik **orta** · iş **küçük**

Albayrak 8 Kasım 2020'de istifa etti. Kasım'da atanan Naci Ağbal, 200 baz puanlık faiz artışından iki gün sonra 20 Mart 2021'de görevden alındı; lira bir ara %15'ten fazla değer kaybetti. Kaynak: [1](https://www.axios.com/2021/03/22/turkey-central-bank-firing-confidence-lira), [2](https://www.aljazeera.com/news/2020/11/10/turkey-appoints-former-deputy-pm-elvan-as-finance-minister)

- **Modda:** Yarım: Albayrak istifası `TurkeyF.9` ile bir odaktan geliyor; Ağbal'ın azli yok. Aranan: Ağbal, Merkez Bankası başkanı.
- **Biçim:** Olay: 404/405 kur olaylarının öncesini bağlar.
- **Nereye:** `events/Turkey.txt`, pencere 2021.3.20 - 2021.4.20.
- **Koşullar:** [AKP] + `NOT = { has_idea = TUR_akp_simsek_idea }`
- **Metin:** TR Geceyarisi Kararnamesi. "Faizi iki puan artıran Merkez Bankası Başkanı, cuma gecesi yayımlanan kararla görevden alındı. Pazartesi piyasalar açılmadan herkes ekran başında." / EN *The Midnight Decree*
- **Seçenekler ve etkiler:**
  - Düşük faiz, yüksek büyüme: hazine −10 (668 ile aynı ölçek), +50 siyasi güç.
  - Başkanı görevde tut: −75 siyasi güç, +0.01 istikrar.

#### On büyükelçi krizi

**18-25 Ekim 2021** · öncelik **yüksek** · iş **küçük**

On ülkenin büyükelçisi Osman Kavala'nın serbest bırakılmasını istedi; Erdoğan 'istenmeyen adam' ilan edilmeleri talimatı verdiğini söyledi. 25 Ekim'de elçilikler Viyana Sözleşmesi'ne bağlılık açıkladı, kriz söndü; lira rekor düşük gördü. Kaynak: [1](https://www.aljazeera.com/news/2021/10/25/erdogan-chairs-turkish-cabinet-to-discuss-expulsion-of-envoys), [2](https://bianet.org/haber/erdogan-backs-down-our-intention-is-never-to-cause-a-crisis-252350)

- **Modda:** Yok. Aranan: büyükelçi, Kavala, persona non grata.
- **Biçim:** Seçenekli olay: gerçek bir 'sınır dışı et / geri adım' anı.
- **Nereye:** `events/Turkey.txt`, pencere 2021.10.23 - 2021.11.23; 404 (dolar 13,50) öncesine oturur.
- **Koşullar:** [AKP] + `has_idea = NATO_member`
- **Metin:** TR On Büyükelçi. "On ülkenin elçisi tek bildiriyle bir tutuklunun serbest bırakılmasını istedi. Dışişleri 'istenmeyen adam' listesini hazır tutuyor." / EN *The Ten Ambassadors*
- **Seçenekler ve etkiler:**
  - Hepsini sınır dışı et: +0.03 savaş desteği, hazine −10, USA/GER/FRA'ya `diplomatic_insults`.
  - Açıklamalarını kabul et: +25 siyasi güç, −0.01 savaş desteği.

#### BAE fonu: Körfez'le normalleşme

**24 Kasım 2021** · öncelik **orta** · iş **küçük**

Muhammed bin Zayed yıllar sonra Ankara'ya geldi; BAE Türkiye için 10 milyar dolarlık yatırım fonu açıkladı. Ziyaret, liranın bir günde %15'e varan düşüşünün ertesine denk geldi. Kaynak: [1](https://www.aljazeera.com/economy/2021/11/24/turkey-uae-sign-financial-cooperation-deals-as-ties-warm), [2](https://www.thenationalnews.com/uae/government/2021/11/24/uae-establishes-10bn-fund-to-support-turkey-investments)

- **Modda:** Yarım: `TUR_akp_normalization` dört ülkeyle görüş artırıyor, ekonomik karşılığı ve olayı yok. Aranan: BAE, bin Zayed.
- **Biçim:** Olay: odağın somut meyvesi.
- **Nereye:** `events/Turkey.txt`, pencere 2021.11.24 - 2021.12.24.
- **Koşullar:** [AKP] + `has_completed_focus = TUR_akp_normalization` + `UAE = { exists = yes }`
- **Metin:** TR Körfez Sermayesi Döndü. "Yıllarca karşı cephelerdeydik. Bugün Abu Dabi veliahdı on milyar dolarlık bir fonla Ankara'da." / EN *Gulf Money Returns*
- **Seçenekler ve etkiler:**
  - Hoş geldiler: hazine +5 (fonun tamamı bir günde gelmedi), UAE ile iki yönlü `new_embassies`.

### 2022

#### Amasra maden faciası

**14 Ekim 2022** · öncelik **orta** · iş **küçük**

Bartın Amasra'daki TTK ocağında grizu patlaması: çoğu haberde 43 madenci (bazı kaynaklarda 41). 24 Mart 2025'te ilk derece mahkemesi 20 sanığa hapis cezası verdi, üç sanık beraat etti. Kaynak: [1](https://www.ntv.com.tr/turkiye/amasra-maden-faciasi-davasinda-karar,PbsWa6V78k2TXu7zfxKDlg), [2](https://medyascope.tv/2025/03/24/amasra-maden-faciasi-davasinda-karar-aciklandi/)

- **Modda:** Yok. Soma ve İliç var. Aranan: Amasra, grizu, maden.
- **Biçim:** Seçenekli olay: afet + denetim kararı.
- **Nereye:** `events/Turkey.txt`, pencere 2022.10.14 - 2022.11.14; 646 (İliç) ile aynı kalıp.
- **Koşullar:** [HERKES]
- **Metin:** TR Amasra. "Akşam saatlerinde ocakta patlama oldu. Aileler kuyu başında haber bekliyor." / EN *Amasra*
- **Seçenekler ve etkiler:**
  - Bütün ocaklar denetlensin: −0.02 istikrar, hazine −0.5.
  - Üretim sürsün: −0.04 istikrar.

#### Yıllık enflasyon %85,5

**3 Kasım 2022 (Ekim verisi)** · öncelik **yüksek** · iş **küçük**

TÜİK Ekim 2022 yıllık enflasyonunu %85,51 açıkladı, 24 yılın zirvesi. ENAG aynı ay için %185 hesapladı. Kaynak: [1](https://www.cnbc.com/2022/11/03/turkeys-inflation-tops-85percent-as-erdogan-continues-to-rule-out-interest-rate-hikes.html), [2](https://al-monitor.com/originals/2022/11/turkish-inflation-hits-855-doubts-linger-over-official-data)

- **Modda:** Yok. Faiz ve kur olayları var, enflasyon zirvesi yok; 509 TÜİK tartışması 2021. Aranan: yüzde 85, 85,5, enflasyon.
- **Biçim:** Seçenekli olay: KKM ile Şimşek programı arasındaki eksik halka.
- **Nereye:** `events/Turkey.txt`, pencere 2022.11.3 - 2022.12.3.
- **Koşullar:** [AKP] + `NOT = { has_idea = TUR_akp_simsek_idea }`
- **Metin:** TR Yüzde 85,5. "Etiketler haftada iki kez değişiyor. TÜİK yıllık enflasyonu yüzde 85,51 açıkladı; pazardaki herkes daha fazlasını söylüyor." / EN *85.5 Percent*
- **Seçenekler ve etkiler:**
  - Ücretlere ara zam: hazine −5, +0.02 istikrar.
  - Faiz sebep, enflasyon sonuç: +25 siyasi güç, −0.03 istikrar, AKP −0.01.

#### Tayfun'un ilk atışı

**18 Ekim 2022** · öncelik **orta** · iş **küçük**

Yerli balistik füze Tayfun Rize'den ateşlendi ve Karadeniz'de 561 km gitti. Erdoğan 11 Aralık'ta füzenin Atina'yı korkuttuğunu söyledi. Kaynak: [1](https://www.dailysabah.com/politics/eu-affairs/erdogan-says-ballistic-missile-tayfun-scares-greece-warns-against-militarization), [2](https://www.armscontrol.org/index%2Ephp/node/13344)

- **Modda:** Yarım: ekipman adı olarak var, olay yok; `TUR_akp_roketsan` doğal bağ. Aranan: Tayfun, balistik.
- **Biçim:** Olay: 425 (Kızılelma) ve 485 (HÜRJET) dizisinin eksiği.
- **Nereye:** `events/Turkey.txt`, pencere 2022.10.18 - 2022.11.18.
- **Koşullar:** [HERKES]; `has_completed_focus = TUR_akp_roketsan` varsa ek ordu deneyimi
- **Metin:** TR Tayfun Atildi. "Rize'den kalkan füze 456 saniye uçtu. Menzili duyan ilk başkent Atina oldu." / EN *Tayfun Takes Off*
- **Seçenekler ve etkiler:**
  - Gurur günü: +0.02 savaş desteği, ordu deneyimi +5, GRE'ye `note_of_protest`.

### 2023

#### EYT: emeklilikte yaşa takılanlar

**3 Mart 2023** · öncelik **yüksek** · iş **küçük**

7438 sayılı kanun, 8 Eylül 1999 ve öncesinde sigortalı olanların yaş şartını kaldırdı; ilk aşamada 2 milyon 250 bin kişinin yararlanması bekleniyordu. Kaynak: [1](https://www.bloomberght.com/emeklilikte-yasa-takilanlara-iliskin-kanun-resmi-gazetede-2326246), [2](https://www.ntv.com.tr/turkiye/son-dakika-haberi-eytduzenlemesi-yasalasti,TzhlBA-_SECLyG2JNiDqHw)

- **Modda:** Yok. `CHP_retirees_first` CHP dönemi emekli odağı. Aranan: EYT, yaşa takılan, emeklilik.
- **Biçim:** Seçenekli olay: seçim öncesi gerçek bütçe-oy değişimi. Süreli ruh gider kalemini taşır.
- **Nereye:** `events/Turkey.txt`, pencere 2023.1.10 - 2023.3.10; yeni süreli ruh `TUR_eyt_idea` `common/ideas/TUR_akp_late.txt` içine, 730 gün (kendiliğinden kalkar).
- **Koşullar:** [AKP]
- **Metin:** TR EYT. "Primini doldurup yaşını bekleyen iki milyondan fazla insan yıllardır meydanlarda. Seçime aylar kala dosya masada." / EN *Stuck on Age: The EYT Law*
- **Seçenekler ve etkiler:**
  - Yaş şartını kaldır: +0.04 istikrar, AKP +0.02, `TUR_eyt_idea` (vergi geliri −%4) 730 gün.
  - Bütçe kaldırmaz: −0.03 istikrar, AKP −0.02, +50 siyasi güç.

#### Filenin Sultanları şampiyon

**Temmuz ve 3 Eylül 2023** · öncelik **orta** · iş **küçük**

Kadın voleybol takımı önce Milletler Ligi'ni Çin'i, sonra Avrupa Şampiyonası'nı Sırbistan'ı 3-2 yenerek kazandı. Kaynak: [1](https://www.cnnturk.com/spor/voleybol/turkiye-sirbistan-voleybol-final-maci-filenin-sultanlari-avrupa-sampiyonu-oldu-2039871), [2](https://medyascope.tv/2023/09/04/2023-cev-kadinlar-avrupa-voleybol-sampiyonasinda-sampiyon-turkiye-filenin-sultanlarinin-sampiyonluk-yolculugu/)

- **Modda:** Yok. 354 Mete Gazoz tek olimpiyat olayı. Aranan: voleybol, volleyball.
- **Biçim:** Olay: 100. yıldan (208) önce moral olayı.
- **Nereye:** `events/Turkey.txt`, pencere 2023.9.3 - 2023.10.3.
- **Koşullar:** [HERKES]
- **Metin:** TR Filenin Sultanlari. "Beşinci set, son sayı, ardından İstiklal Marşı. Cumhuriyetin yüzüncü yılında kupa evde." / EN *Sultans of the Net*
- **Seçenekler ve etkiler:**
  - Tebrikler: +0.02 istikrar, +15 siyasi güç.

#### İçişleri Bakanlığı'na saldırı

**1 Ekim 2023** · öncelik **orta** · iş **küçük**

Meclis'in açılış günü iki saldırgan Ankara'da Emniyet Genel Müdürlüğü girişine saldırdı; iki polis hafif yaralandı. Bakanlık saldırganların PKK üyesi olduğunu açıkladı, aynı gece Irak'ın kuzeyi vuruldu. Kaynak: [1](https://yetkinreport.com/2023/10/01/meclisin-acilis-gunu-ankarada-teror-saldirisi/), [2](https://medyascope.tv/2023/10/04/ankaradaki-egmye-saldirinin-ikinci-faili-de-belli-oldu/)

- **Modda:** Yok. Aranan: İçişleri, Emniyet Genel Müdürlüğü, 1 Ekim.
- **Biçim:** Olay, tek seçenek; TUSAŞ saldırısıyla aynı kalıp.
- **Nereye:** `events/Turkey.txt`, pencere 2023.10.1 - 2023.11.1.
- **Koşullar:** [HERKES] + PKK bayrakları (Gara maddesindeki gibi)
- **Metin:** TR Ankara'da Saldiri. "Meclis'in açılacağı sabah bakanlığın kapısında bir patlama. Jetler gece havalandı." / EN *Attack in Ankara*
- **Seçenekler ve etkiler:**
  - Hedefleri vur: +0.02 savaş desteği, −0.01 istikrar, `pkk_presence` −5.

#### Atina Bildirgesi

**7 Aralık 2023** · öncelik **orta** · iş **küçük**

Erdoğan ve Miçotakis Atina'da 'Dostane İlişkiler ve İyi Komşuluk' bildirgesini imzaladı; metin hukukî bağlayıcılığı olmadığını açıkça yazıyor. Kaynak: [1](https://www.primeminister.gr/en/2023/12/07/33195), [2](https://iletisim.gov.tr/english/haberler/detay/turkiye-and-greece-sign-athens-declaration-on-good-neighborly-relations)

- **Modda:** Yok. 443 gerilimi anlatıyor, yumuşama yok. Aranan: Atina, Miçotakis, bildirge.
- **Biçim:** Seçenekli olay: Oruç Reis olayının kapanışı.
- **Nereye:** `events/Turkey.txt`, pencere 2023.12.7 - 2024.1.7.
- **Koşullar:** [AKP] + `NOT = { has_war_with = GRE }`
- **Metin:** TR Atina Bildirgesi. "Ege'de it dalaşlarının yerini bir imza alıyor. Adalar ve kıta sahanlığı dosyası ise rafta bekliyor." / EN *The Athens Declaration*
- **Seçenekler ve etkiler:**
  - İmzala: GRE ile iki yönlü `new_embassies`, +0.01 istikrar, +25 siyasi güç.
  - Mavi Vatan'dan taviz yok: +0.02 savaş desteği, GRE'ye `note_of_protest`.

### 2024

#### F-16 satışına onay

**26 Ocak 2024** · öncelik **yüksek** · iş **küçük**

Türkiye'nin İsveç onay belgesi Washington'a ulaşınca ABD, 40 yeni F-16 ve 79 modernizasyon kitini içeren 23 milyar dolarlık satışı Kongre'ye bildirdi. Aynı gün Yunanistan'a F-35 satışı da onaylandı. Kaynak: [1](https://www.aljazeera.com/news/2024/1/27/us-approves-sale-of-f-16-fighter-jets-to-turkey), [2](https://www.pbs.org/newshour/world/u-s-approves-sale-of-fighter-jets-to-turkey-and-greece-after-turkey-ratifies-swedens-entry-to-nato)

- **Modda:** Yarım: 430 (2022 talebi) ve 635 (İsveç onayı) var, karşılığı gelmiyor. Aranan: F-16, 23 milyar.
- **Biçim:** Seçenekli olay: 635'in ödülü ve faturası.
- **Nereye:** `events/Turkey.txt`, pencere 2024.1.26 - 2024.2.26. `TUR_mil_f16_upgrade` odağı tamamsa indirimli.
- **Koşullar:** [AKP] + `has_country_flag = TUR_evf_Turkey_635` + `NOT = { has_war_with = USA }`
- **Metin:** TR F-16'lara Onay. "İsveç imzası yola çıktı, saatler sonra Kongre'ye bildirim gitti. Yunanistan'ın payına F-35 düştü." / EN *The F-16s Are Approved*
- **Seçenekler ve etkiler:**
  - Paketi al: hazine −10, hava deneyimi +25, USA ile `new_embassies`.
  - Yalnızca modernizasyon kitleri: hazine −3, hava deneyimi +10.

#### KAAN'ın ilk uçuşu

**21 Şubat 2024** · öncelik **yüksek** · iş **küçük**

Milli Muharip Uçak KAAN Mürted'den havalanıp 13 dakika, 8 bin feette uçtu. Endonezya 11 Haziran 2025'te 48 KAAN için anlaştı, sözleşme 26 Temmuz 2025'te imzalandı. Yeni prototipin ilk uçuşu ise 2026 içinde henüz haber olmadı. Kaynak: [1](https://tubitak.gov.tr/tr/haber/milli-muharip-ucagi-kaan-ilk-ucusunu-gerceklestirdi), [2](https://www.cnnturk.com/turkiye/galeri/kaan-gok-vatanda-8-bin-feette-13-dakika-2088056), [3](https://breakingdefense.com/2025/06/indonesia-and-turkey-ink-deal-for-48-kaan-fighter-jets/)

- **Modda:** Yarım: ekipman adı KAAN; ilk uçuş ve ihracat yok. 425 Kızılelma, 485 HÜRJET, 487 TCG Anadolu var. Aranan: KAAN, Milli Muharip.
- **Biçim:** Olay (uçuş) + ikinci kısa olay (Endonezya).
- **Nereye:** `events/Turkey.txt`, pencereler 2024.2.21 - 2024.3.21 ve 2025.7.26 - 2025.8.26.
- **Koşullar:** [HERKES]; ikinci olay için Endonezya'nın MD etiketi uygulamada kontrol edilmeli
- **Metin:** TR KAAN Gökyüzünde. "Mürted pistinde sabah 08.50. On üç dakika sonra Türkiye kendi savaş uçağını uçurmuş ülkelerden biri." / EN *KAAN Takes to the Sky*
- **Seçenekler ve etkiler:**
  - (Uçuş) Gök vatan bizim: +0.03 savaş desteği, +0.01 istikrar, hava deneyimi +10.
  - (Endonezya) 48 uçağa imza: hazine +2 (peşinat varsayımı; ödeme takvimi açıklanmadı), +25 siyasi güç.

#### Kalkınma Yolu

**22 Nisan 2024** · öncelik **orta** · iş **küçük**

Bağdat'ta Türkiye, Irak, Katar ve BAE, Basra'dan Türkiye'ye uzanan 1.200 km'lik kara ve demiryolu için dörtlü mutabakat imzaladı. Bütçe yaklaşık 17 milyar dolar, ilk aşama hedefi 2028. Kaynak: [1](https://www.iletisim.gov.tr/English/haberler/detay/turkiye-iraq-qatar-and-uae-sign-development-road-memorandum-of-understanding), [2](https://www.middleeasteye.net/news/turkey-iraq-qatar-and-uae-sign-transportation-deal-would-connect-gulf-europe)

- **Modda:** Yok. Aranan: Kalkınma Yolu, Development Road, Faw.
- **Biçim:** Odak: bilinçli, uzun soluklu politika.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_development_road`, önkoşul `TUR_akp_gaza_trade_halt`, konum (2,40) (boş).
- **Koşullar:** `date > 2024.4.22`, IRQ var, IRQ ile savaş yok
- **Metin:** TR Kalkınma Yolu. "Basra'nın limanını Türkiye'nin raylarına bağlayan bir hat. Süveyş kapandığında Avrupa'nın aklına gelecek yol." / EN *The Development Road*
- **Seçenekler ve etkiler:**
  - Ödül: hazine −5, Şırnak ya da Mardin'e altyapı +1, IRQ/QAT/UAE ile `new_embassies`. Maliyet: medium.

#### Sokak hayvanları yasası

**30 Temmuz 2024** · öncelik **orta** · iş **küçük**

Meclis 7527 sayılı kanunu kabul etti; kanun 2 Ağustos'ta yürürlüğe girdi. AYM 7 Mayıs 2025'te iptal istemini reddetti. CHP'li belediyeler uygulamayacaklarını söyledi. Kaynak: [1](https://bianet.org/haber/aym-sokaktaki-hayvanlarla-ilgili-duzenlemenin-iptalini-gorusecek-307198), [2](https://medyascope.tv/2025/05/07/aym-sokak-hayvanlariyla-ilgi-yasanin-iptal-istemini-reddetti/)

- **Modda:** Yok. 334 (2021 Hayvan Hakları Kanunu) var; bunun devamı olur. Aranan: sokak hayvan, köpek.
- **Biçim:** Seçenekli olay.
- **Nereye:** `events/Turkey.txt`, pencere 2024.7.30 - 2024.8.30.
- **Koşullar:** [AKP]
- **Metin:** TR Sokak Hayvanlari Yasasi. "Bir yanda köpek saldırısında çocuğunu kaybedenler, bir yanda mama kabı taşıyanlar. Meclis ikiye bölündü." / EN *The Stray Animals Law*
- **Seçenekler ve etkiler:**
  - Yasayı geçir: +50 siyasi güç, −0.02 istikrar.
  - Kısırlaştır ve barınak kur: hazine −0.5, −25 siyasi güç, +0.01 istikrar.

#### Kılıçlı yemin ve teğmenler

**Ağustos 2024 (ihraç kararı 31 Ocak 2025)** · öncelik **yüksek** · iş **küçük**

Kara Harp Okulu mezuniyetinden sonra teğmenler kılıçlarını çekip 'Mustafa Kemal'in askerleriyiz' dedi. MSB beş teğmeni ve üç disiplin amirini ihraç etti; Ocak 2026'da idare mahkemesi teğmenlerden birinin ihracını iptal etti. Kaynak: [1](https://medyascope.tv/2025/01/31/tegmenlerle-ilgili-karar-aciklandi/), [2](https://www.birgun.net/haber/mahkemeden-kilicli-yemin-karari-tegmen-deniz-demirtasin-tsk-den-ihraci-iptal-edildi-686598)

- **Modda:** Yok. `TUR_mil_defence_university` odağı yakın komşu. Aranan: teğmen, kılıç, Harp Okulu.
- **Biçim:** Seçenekli olay: ordu-siyaset ekseninde gerçek bir tercih. İsimler yazılmaz.
- **Nereye:** `events/Turkey.txt`, pencere 2024.8.30 - 2024.9.30; ikinci olay gerekmez, `days` ile 150 gün sonra sonuç metni verilebilir.
- **Koşullar:** [AKP]
- **Metin:** TR Kiliçli Yemin. "Tören bitti, kameralar dönüyordu. Genç subaylar kılıçlarını havaya kaldırıp resmî metinde olmayan bir yemin etti." / EN *The Oath of the Swords*
- **Seçenekler ve etkiler:**
  - Disiplin kurulu karar versin: +25 siyasi güç, −0.03 savaş desteği, ordu deneyimi −5, CHP +0.01.
  - Onlar bu ordunun evladı: +0.02 savaş desteği, −50 siyasi güç, AKP −0.01.

#### BRICS başvurusu

**2 Eylül 2024 (ortak ülke teklifi Ekim-Kasım 2024)** · öncelik **orta** · iş **küçük**

Kremlin Türkiye'nin BRICS'e tam üyelik başvurusu yaptığını açıkladı. Kazan zirvesinden sonra Ankara'ya 'ortak ülke' statüsü önerildi; Ankara'nın kabul edip etmediği netleşmedi. Kaynak: [1](https://www.al-monitor.com/originals/2024/11/brics-offers-turkey-partner-country-status-turkish-trade-minister-says), [2](https://www.belfercenter.org/research-analysis/middle-powers-and-multipolar-international-order-turkey-and-brics)

- **Modda:** Yok. Aranan: BRICS.
- **Biçim:** Seçenekli olay: NATO üyesiyken Doğu'ya bakmak.
- **Nereye:** `events/Turkey.txt`, pencere 2024.9.2 - 2024.10.2.
- **Koşullar:** [AKP] + `has_idea = NATO_member`; SOV ve CHI ile savaş yok. MD'nin kendi BRICS üyelik ruhu varsa verilmez, yalnızca görüş değişir.
- **Metin:** TR BRICS'in Kapisinda. "NATO üyesi bir ülke BRICS'e başvurdu. Washington açıklama bekliyor, Moskova gülümsüyor." / EN *Knocking on the BRICS Door*
- **Seçenekler ve etkiler:**
  - Başvuruyu sürdür: SOV/CHI ile `new_embassies`, USA'ya `note_of_protest`, +25 siyasi güç.
  - Ortaklıkla yetin: +50 siyasi güç.
  - Vazgeç: USA ile `new_embassies`, −25 siyasi güç.

#### Fethullah Gülen'in ölümü

**20 Ekim 2024** · öncelik **orta** · iş **küçük**

15 Temmuz'dan sorumlu tutulan Gülen 83 yaşında Pensilvanya'da öldü. Hükümet örgütle mücadelenin süreceğini söyledi. Kaynak: [1](https://www.npr.org/2024/10/21/nx-s1-5159564/fethullah-gulen-turkish-opposition-death), [2](https://www.cbsnews.com/news/fethullah-gulen-u-s-based-cleric-accused-of-masterminding-2016-coup-attempt-in-native-turkey-has-died/)

- **Modda:** Yarım: `MIT_suicide_the_gulen` alternatif suikast odağı var, gerçek ölüm yok. Aranan: Gülen'in ölümü.
- **Biçim:** Olay, tek seçenek.
- **Nereye:** `events/Turkey.txt`, pencere 2024.10.20 - 2024.11.20.
- **Koşullar:** [HERKES] + `NOT = { has_completed_focus = MIT_suicide_the_gulen }`
- **Metin:** TR Pensilvanya'dan Haber. "Bir zamanlar devletin her katında adamı olan vaiz, sürgünde öldü. İade dosyası hiç sonuçlanmamıştı." / EN *News from Pennsylvania*
- **Seçenekler ve etkiler:**
  - Dosya kapanmadı: +0.01 istikrar, +15 siyasi güç.

#### TUSAŞ saldırısı

**23 Ekim 2024** · öncelik **yüksek** · iş **küçük**

Kahramankazan'daki TUSAŞ tesisine iki saldırgan girdi; 5 kişi öldü, 22 kişi yaralandı. PKK üstlendi. Türkiye aynı gece Irak ve Suriye'de onlarca hedefi vurdu. Saldırı, Bahçeli'nin Öcalan çağrısından bir gün sonra geldi. Kaynak: [1](https://www.aljazeera.com/news/2024/10/24/attack-on-aerospace-company-near-turkeys-ankara-what-we-know), [2](https://bianet.org/haber/bomb-attack-targets-turkeys-aerospace-agency-casualties-reported-301028)

- **Modda:** Yok; oysa 752 (Bahçeli çağrısı) ile `TUR_akp_terror_free_turkey` tam bu tarihte. Aranan: TUSAŞ, Kahramankazan.
- **Biçim:** Seçenekli olay: süreç ile misilleme arasındaki gerilim.
- **Nereye:** `events/Turkey.txt`, pencere 2024.10.23 - 2024.11.23.
- **Koşullar:** [HERKES] + `NOT = { has_country_flag = TUR_PKK_tamed }`; ikinci seçenek yalnız `has_country_flag = TUR_evf_Turkey_752` iken
- **Metin:** TR TUSAS'a Saldiri. "KAAN'ın üretildiği tesisin kapısında silah sesleri. Bir gün önce barıştan söz ediliyordu." / EN *The Attack on TUSAS*
- **Seçenekler ve etkiler:**
  - Hedefleri vur: +0.03 savaş desteği, `pkk_presence` −10, −0.01 istikrar.
  - Süreç provokasyona kurban gitmez: +0.02 istikrar, −50 siyasi güç, `TUR_PKK_aggro` −5.

#### Somali-Etiyopya: Ankara Bildirisi

**11 Aralık 2024** · öncelik **orta** · iş **küçük**

Erdoğan'ın arabuluculuğunda Somali ve Etiyopya birbirinin egemenliğini tanıyan ve denize erişim için teknik görüşme öngören Ankara Bildirisi'ni açıkladı. Kaynak: [1](https://mfa.gov.tr/etiyopya-federal-demokratik-cumhuriyeti-ve-somali-federal-cumhuriyeti-nin-ankara-bildirisi.en.mfa), [2](https://www.aljazeera.com/news/2024/12/12/somalia-ethiopia-agree-on-compromise-to-end-tension-turkish-leader-says)

- **Modda:** Yok. `TUR_akp_somalia`, `TUR_akp_turksom` odakları bunun zemini; 368 Afrika turu. Aranan: Etiyopya, Ankara Bildirisi.
- **Biçim:** Olay: önceki odakların diplomatik meyvesi.
- **Nereye:** `events/Turkey.txt`, pencere 2024.12.11 - 2025.1.11.
- **Koşullar:** [AKP] + `has_completed_focus = TUR_akp_turksom` + SOM ve ETH var, birbirleriyle savaşta değil
- **Metin:** TR Ankara Bildirisi. "Uzun görüşmelerden sonra iki lider aynı kürsüde. Bab el-Mendeb'in güneyinde söz bir süre Ankara'nın." / EN *The Ankara Declaration*
- **Seçenekler ve etkiler:**
  - Arabulucu Türkiye: +50 siyasi güç, SOM ve ETH ile `new_embassies`.

### 2025

#### İstanbul'da Rusya-Ukrayna görüşmesi

**16 Mayıs 2025** · öncelik **yüksek** · iş **küçük**

Taraflar 2022'den sonra ilk kez Dolmabahçe'de doğrudan görüştü; ateşkes çıkmadı ama 1000'e 1000 esir takası kararlaştırıldı. 31 Ekim 2026'da Zelenski İstanbul'da yeni bir üçlü formatı konuştu. Kaynak: [1](https://www.themoscowtimes.com/2025/05/16/russia-and-ukraine-hold-direct-talks-for-first-time-since-2022-a89098), [2](https://www.aljazeera.com/news/2025/5/16/russia-ukraine-talks-end-in-less-than-two-hours-with-no-ceasefire-deal), [3](https://www.aljazeera.com/news/2026/10/31/turkiyes-erdogan-urges-russia-and-ukraine-to-stop-black-sea-attacks)

- **Modda:** Yarım: 429 (2022 görüşmeleri), 439/763 tahıl var. Aranan: Dolmabahçe 2025, esir takası.
- **Biçim:** Olay. 429 kalıbı.
- **Nereye:** `events/Turkey.txt`, pencere 2025.5.16 - 2025.6.16. `TUR_akp_grain_corridor` tamamsa siyasi güç iki katı.
- **Koşullar:** [AKP] + `SOV = { has_war_with = UKR }` + Türkiye iki tarafla da savaşta değil
- **Metin:** TR Yeniden Dolmabahçe. "Üç yıl sonra aynı masa. Barış yok, ama iki bin insan evine dönüyor." / EN *Back at Dolmabahce*
- **Seçenekler ve etkiler:**
  - Kapımız açık: +50 siyasi güç, SOV ve UKR ile `new_embassies`.

#### Çelik Kubbe envantere giriyor

**27 Ağustos 2025 (Siper Blok I: Ocak 2026; ilk konuşlanma EFES-2026)** · öncelik **yüksek** · iş **küçük**

47 araçlık, 460 milyon dolarlık ilk Çelik Kubbe paketi TSK'ya teslim edildi. Mayıs 2026'da EFES tatbikatında ilk kez konuşlandı, Haziran 2026'da Aselsan 900 milyon dolarlık ek sözleşme aldı. Kaynak: [1](https://www.pbs.org/newshour/world/erdogan-unveils-turkeys-new-steel-dome-integrated-air-defense-system), [2](https://quwa.org/turkey/turkish-defence-news/turkiye-deploys-steel-dome-layered-air-defence-architecture-for-the-first-time-at-efes-2026/), [3](https://breakingdefense.com/2026/06/aselsan-lands-900m-deal-to-help-turkey-build-steel-dome-air-defense-systems/)

- **Modda:** Yarım: yalnızca `TUR_sam_missile_equipment_10` adı 'Çelik Kubbe'. Aranan: Çelik Kubbe, steel dome, Siper.
- **Biçim:** Odak: bilinçli savunma yatırımı, tek seferlik kalıcı kazanç (yeni ruh gerekmez).
- **Nereye:** `tools/focus_specs/akp_defence.toml` → `TUR_akp_steel_dome`, önkoşul `TUR_akp_aselsan` ve `TUR_akp_roketsan`, konum (67,20)/(67,21) çevresi (uygulamada bağlantı çizgisi kontrol).
- **Koşullar:** `date > 2024.8.6` yerine güvenli olan `date > 2025.8.27`
- **Metin:** TR Çelik Kubbe. "Radar, füze ve top aynı ağda. Ankara'nın, İstanbul'un ve sınırın üstüne katman katman bir çatı." / EN *Steel Dome*
- **Seçenekler ve etkiler:**
  - Ödül: hazine −5, 1244 ve 159'a +1 uçaksavar (`anti_air_building`), `CAT_surface_to_air_missiles` araştırma bonusu ×1 (`TAK_buy_s400` örneği). Maliyet: medium.

#### Kuzey Kıbrıs'ta Erhürman dönemi

**19 Ekim 2025** · öncelik **orta** · iş **küçük**

Federasyon yanlısı Tufan Erhürman %62,8 ile kazandı, Tatar %35,8'de kaldı. Erdoğan kutladı; Bahçeli KKTC Meclisi'ni sonucu reddetmeye çağırdı. 2026'da iki lider BM'yle iki üçlü görüşme yaptı, geniş format toplanmadı. Kaynak: [1](https://www.aljazeera.com/news/2025/10/19/turkish-cypriots-elect-tufan-erhurman-in-northern-cyprus-polls), [2](https://bianet.org/haber/erdogan-congratulates-northern-cypriot-president-elect-while-his-ally-calls-for-rejection-of-election-312690), [3](https://cyprus-mail.com/2026/01/28/tripartite-talks-end-without-agreement-no-enlarged-meeting-planned)

- **Modda:** Yok. Aranan: Erhürman, KKTC seçim, federasyon.
- **Biçim:** Seçenekli olay: AKP-MHP farkını oyuncuya hissettirir.
- **Nereye:** `events/Turkey.txt`, pencere 2025.10.19 - 2025.11.19.
- **Koşullar:** [AKP] + CYP var
- **Metin:** TR Lefkosa'da Degisim. "Sandıktan federasyon çıktı. Ankara tebrik mesajını yazarken ortağı itirazını yazıyor." / EN *A New Course in Nicosia*
- **Seçenekler ve etkiler:**
  - Tebrik et: +0.01 istikrar, CYP ve GRE ile `new_embassies`, MHP −0.01.
  - Çizgimiz iki devlet: +0.01 savaş desteği, MHP +0.01, CYP'ye `note_of_protest`.

#### Eurofighter anlaşması

**27 Ekim 2025** · öncelik **yüksek** · iş **küçük**

Türkiye ile Birleşik Krallık 20 Typhoon için anlaşma imzaladı. BAE Systems Türk uçaklarının üretimine 2026'da başladı; yeni uçakların teslimi 2030. Kaynak: [1](https://euro-sd.com/2025/10/major-news/47423/uk-turkish-typhoon-deal-signed/), [2](https://quwa.org/turkey/turkish-defence-news/bae-systems-begins-manufacturing-turkiyes-eurofighter-typhoon-fighters/)

- **Modda:** Yarım: ekipman adı var, anlaşma yok. Aranan: Eurofighter, Typhoon.
- **Biçim:** Seçenekli olay: 724 (F-35 müzakeresi) öncesinde alternatif sunar.
- **Nereye:** `events/Turkey.txt`, pencere 2025.10.27 - 2025.11.27.
- **Koşullar:** [AKP] + ENG var, savaşta değil
- **Metin:** TR Typhoon'lara Imza. "F-35 kapısı kapalıyken Londra kapıyı açtı. KAAN yetişene kadar boşluğu Typhoon dolduracak." / EN *Typhoons for Turkey*
- **Seçenekler ve etkiler:**
  - İmzala: hazine −10, hava deneyimi +25, ENG ile `new_embassies`.
  - KAAN'ı bekle: hava deneyimi +10, +25 siyasi güç.

#### C-130 kazası

**11 Kasım 2025** · öncelik **orta** · iş **küçük**

Azerbaycan'dan dönen C-130 Gürcistan'da düştü, 20 asker öldü. Filo geçici olarak yere indirildi; nihai kaza raporuna ulaşılamadı. Kaynak: [1](https://www.cbsnews.com/news/turkish-military-cargo-plane-crashes-in-neighboring-georgia-killing-20-troops), [2](https://avweb.com/aviation-news/turkey-confirms-20-dead-in-c-130-crash/)

- **Modda:** Yok. 719 (Libya heyeti uçağı) var. Aranan: C-130, Gürcistan.
- **Biçim:** Olay, sade dil, nedenden söz etmez.
- **Nereye:** `events/Turkey.txt`, pencere 2025.11.11 - 2025.12.11; 677 (12 asker) kalıbı.
- **Koşullar:** [HERKES] + `NOT = { has_war_with = GEO }`
- **Metin:** TR Yirmi Sehit. "Azerbaycan'dan dönen nakliye uçağı Gürcistan'da düştü. Kara kutu Ankara'da inceleniyor." / EN *Twenty Fallen*
- **Seçenekler ve etkiler:**
  - Milletin başı sağ olsun: −0.01 istikrar, +0.01 savaş desteği.

#### Karadeniz'de vurulan gemiler

**28 Kasım 2025 - 2026** · öncelik **orta** · iş **küçük**

Kairos ve Virat tankerleri Türkiye'nin münhasır ekonomik bölgesinde vuruldu, Ukrayna üstlendi. 5 Haziran 2026'da Duru 67 balıkçı teknesi Kırım'ın batısında saldırıda battı, bir balıkçı öldü (fail açıklanmadı). 31 Ekim 2026'da Erdoğan iki tarafa durma çağrısı yaptı. Kaynak: [1](https://aljazeera.com/news/2025/12/2/russian-tanker-struck-off-turkiye-as-ukraine-targets-shadow-fleet), [2](https://tr.euronews.com/2026/06/05/karadenizde-turk-teknesine-saldiri-batan-teknede-bir-denizci-hayatini-kaybetti), [3](https://www.aljazeera.com/news/2026/10/31/turkiyes-erdogan-urges-russia-and-ukraine-to-stop-black-sea-attacks)

- **Modda:** Yarım: 428/`TUR_akp_montreux`, 431 (mayın), 732 (Orlan İHA) var. Aranan: gölge filo, tanker, balıkçı.
- **Biçim:** Seçenekli olay.
- **Nereye:** `events/Turkey.txt`, pencere 2025.11.28 - 2025.12.28.
- **Koşullar:** [HERKES] + `SOV = { has_war_with = UKR }` + Türkiye savaşta değil
- **Metin:** TR Tankerler Yaniyor. "Kefken açıklarında iki tanker alev aldı. Savaş artık karasularımızın bir adım ötesinde." / EN *Burning Tankers*
- **Seçenekler ve etkiler:**
  - Donanma refakat etsin: donanma deneyimi +10, hazine −0.5, +0.01 savaş desteği.
  - İki tarafa da nota: +25 siyasi güç, UKR ve SOV'a `note_of_protest`.

### 2026

#### SDG'nin Şam'a katılması

**18-30 Ocak 2026** · öncelik **yüksek** · iş **küçük**

Ocak'taki çatışmaların ardından SDG ve Şam 30 Ocak'ta SDG'nin Suriye ordusuna ve devletine katılmasında anlaştı. Ankara anlaşmayı destekledi. Kaynak: [1](https://www.aljazeera.com/news/2026/1/30/kurdish-led-sdf-agrees-integration-with-syrian-government-forces), [2](https://bianet.org/haber/turkey-backs-syria-sdf-integration-deal-315737)

- **Modda:** Yarım: 751 ve `TUR_akp_post_assad_syria` Esad'ın düşüşünü anlatıyor; MD'nin `SyriaFocus.0-5` olayları Rojava entegrasyonunu Suriye tarafında işliyor. Türkiye ayağı yok. Aranan: SDG, entegrasyon.
- **Biçim:** Odak: `TUR_akp_post_assad_syria` ardılı.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_syria_integration`, önkoşul `TUR_akp_post_assad_syria`, konum (14,39) (boş).
- **Koşullar:** `date > 2026.1.30`, Türkiye Suriye'yle savaşta değil; Rojava ülkesi hâlâ ayrıysa odak bekler
- **Metin:** TR Tek Suriye, Tek Ordu. "Sınırın güneyindeki silahlı güç Şam'ın üniformasını giyiyor. Ankara yıllardır bunu istiyordu." / EN *One Syria, One Army*
- **Seçenekler ve etkiler:**
  - Ödül: +0.03 savaş desteği, +50 siyasi güç, `TUR_PKK_aggro` −10, Suriye ile `military_cooperation`. Maliyet: medium.

#### İran füzeleri ve Patriotlar

**4, 9, 13 ve 30 Mart 2026** · öncelik **yüksek** · iş **orta**

İran'a yönelik savaş sırasında dört balistik füze Türkiye'ye yöneldi; Hatay ve Gaziantep çevresinde NATO savunması önledi. İran Türkiye'yi hedef aldığını reddetti, Malatya'ya Patriot takviyesi geldi. Kaynak: [1](https://www.aljazeera.com/news/2026/3/9/turkiye-says-iranian-ballistic-missile-intercepted-by-nato-air-defences), [2](https://news.usni.org/2026/03/04/nato-shoots-down-iranian-missile-headed-for-turkey), [3](https://www.aljazeera.com/news/2026/3/13/turkiye-says-nato-defences-intercepted-third-missile-from-iran)

- **Modda:** Yok. MD'de `israel_news.12` (ABD-İsrail'in İran'a saldırısı) var, Türkiye'ye yansıması yok. Aranan: İran füze, Patriot, Kürecik.
- **Biçim:** Seçenekli olay: NATO üyeliği ile tarafsızlık arasındaki seçim.
- **Nereye:** `events/Turkey.txt`, pencere 2026.3.4 - 2026.4.4. Koşul tarih yerine savaşa bağlı da olabilir: `PER = { has_war = yes }` (alternatif tarih için daha doğru).
- **Koşullar:** [HERKES] + `has_idea = NATO_member` + `PER = { has_war = yes }` + Türkiye PER ile savaşta değil
- **Metin:** TR Gökyüzünde Iran Füzesi. "Doğu Akdeniz'de önlenen füzenin parçaları Dörtyol'a düştü. Tahran 'hedef Türkiye değildi' diyor." / EN *An Iranian Missile Overhead*
- **Seçenekler ve etkiler:**
  - NATO'dan batarya iste: +0.02 savaş desteği, Malatya ve Hatay'a +1 uçaksavar, PER'e `note_of_protest`.
  - Tahran'la doğrudan konuş: +50 siyasi güç, PER ile `new_embassies`, USA'ya `note_of_protest`.

#### Hürmüz enerji şoku

**Mart - Ağustos 2026** · öncelik **yüksek** · iş **orta**

Savaşın Hürmüz'ü kapatması Türkiye'nin enerji faturasına Ember'e göre 14 milyar doların üzerinde yük bindirme riski yarattı; Merkez Bankası indirimleri durdurup faizi %37'de tuttu. Kaynak: [1](https://ember-energy.org/latest-insights/hormuz-crisis-could-cost-turkiye-14-billion/), [2](https://www.atlanticcouncil.org/blogs/turkeysource/turkey-has-survived-the-energy-crisis-it-still-needs-a-more-deliberate-economic-strategy/)

- **Modda:** Yok. MD'de `HORMUZ_BLOCKED` küresel bayrağı, `iranian_events.910/911` ve petrol fiyatı var; Türkiye tepkisi yok. Aranan: Hürmüz.
- **Biçim:** Olay + süreli ruh. Ruh iki yoldan kalkar: 365 gün dolunca ya da boğaz açılınca.
- **Nereye:** `events/Turkey.txt`; tetik tarih değil `has_global_flag = HORMUZ_BLOCKED`. Ruh `TUR_hormuz_shock_idea` → `common/ideas/TUR_akp_late.txt`; `cancel = { NOT = { has_global_flag = HORMUZ_BLOCKED } }`.
- **Koşullar:** [HERKES], herhangi bir iktidar; Türkiye'nin İran'ı yenmediği oyun
- **Metin:** TR Hürmüz Kapandi. "Boğazdan tanker geçmiyor. Pompadaki tabela her gece değişiyor, doğalgaz faturası kışı bekliyor." / EN *Hormuz Is Closed*
- **Seçenekler ve etkiler:**
  - Faturayı devlet üstlensin: hazine −10, ruh hafif (vergi geliri −%2).
  - Zammı yansıt: ruh tam (vergi geliri −%2, istikrar −%3).
  - `TUR_akp_sakarya_gas_idea` varsa 'Karadeniz gazı yetişti': hazine −4, ruh hafif.

#### 15 yaş altına sosyal medya sınırı

**22 Nisan 2026** · öncelik **orta** · iş **küçük**

Meclis, 15 yaş altına sosyal medya hesabını sınırlayan ve doğum iznini 24 haftaya çıkaran kanunu kabul etti. Kaynak: [1](https://www.ntv.com.tr/gundem/sosyal-medyaya-15-yas-siniri-yasa-teklifi-mecliste-kabul-edildi-dogum-izni-24-haftaya-cikacak-1721237), [2](https://www.tbmm.gov.tr/Haber/sosyal-medyaya-ve-dogum-iznine-yone-20260422053754)

- **Modda:** Yok. 654 Instagram, 655 Discord, 679 Grok engelleri var. Aranan: 15 yaş, sosyal medya.
- **Biçim:** Seçenekli olay: engelleme dizisinin yasal finali.
- **Nereye:** `events/Turkey.txt`, pencere 2026.4.22 - 2026.5.22.
- **Koşullar:** [AKP]
- **Metin:** TR On Bes Yas Siniri. "Hesap açmak için artık yaş doğrulaması gerekiyor. Aileler rahat, gençler VPN arıyor." / EN *The Under-15 Rule*
- **Seçenekler ve etkiler:**
  - Yasayı geçir: +25 siyasi güç, +0.01 istikrar.
  - Yalnız doğum izni kalsın: +0.01 istikrar, hazine −0.5.

#### Ermenistan'la ticaret ve TRIPP

**13 Mayıs ve 15 Aralık 2026** · öncelik **yüksek** · iş **küçük**

Türkiye 13 Mayıs'ta Ermenistan'la doğrudan ticaretin önündeki engeli kaldırdı; sınır kapısı hâlâ kapalı. 15 Aralık'ta ABD, Ermenistan, Azerbaycan, Türkiye, Kazakistan ve Özbekistan TRIPP koridoru bildirisini imzaladı. Kaynak: [1](https://oc-media.org/turkey-opens-bilateral-trade-with-armenia-after-decades-of-closure/), [2](https://wtop.com/news/2026/05/turkey-removes-a-restriction-on-direct-trade-with-armenia-to-improve-ties/), [3](https://www.whitehouse.gov/presidential-actions/2026/12/the-trump-route-for-international-peace-and-prosperity-accords-declaration)

- **Modda:** Yarım: `TUR_akp_armenia_protocols` 2009'da kalıyor; MHP'de `AU_zangezur_corridor`. Aranan: Ermenistan ticaret, TRIPP, Zengezur.
- **Biçim:** Odak: Zürih protokollerinin 17 yıl sonraki devamı.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_armenia_trade`, önkoşul `TUR_akp_armenia_protocols`, konum (2,24) (uygulamada boşluk kontrolü).
- **Koşullar:** `date > 2026.5.13`, ARM ve AZE var, birbirleriyle savaşta değil, AZE Türkiye'ye düşman değil
- **Metin:** TR Kapı Aralanıyor. "Alican'ın öte yanına ilk kamyonlar gidiyor. Önce ticaret, sonra kapı, en son hafıza." / EN *The Door Opens a Crack*
- **Seçenekler ve etkiler:**
  - Ödül: +0.01 istikrar, +50 siyasi güç, ARM ile `new_embassies`, Kars ya da Iğdır'a altyapı +1; AZE `new_embassies`. Maliyet: medium.

#### Mutlak butlan ve Yeni Parti (AKP iktidarında)

**21 Mayıs ve 24 Temmuz 2026** · öncelik **yüksek** · iş **orta**

İstinaf mahkemesi CHP'nin 2023 kurultayını yok saydı, Kılıçdaroğlu'nu göreve döndürdü; borsa %6 düşüp devre kesici çalıştı. Özel, 24 Temmuz'da 90 dolayında milletvekiliyle Yeni Parti'yi kurdu. Kaynak: [1](https://www.irishtimes.com/world/europe/2026/05/21/turkey-court-rules-to-oust-opposition-leader-in-latest-blow-to-erdogan-challengers/), [2](https://bianet.org/haber/turkeys-investment-fund-crisis-in-10-questions-phantom-returns-and-a-market-meltdown-323646), [3](https://www.aljazeera.com/news/2026/7/28/new-party-why-turkiye-opposition-suffered-a-split-and-what-that-means), [4](https://www.pbs.org/newshour/world/deposed-leader-of-turkish-opposition-announces-new-party-to-challenge-erdogan)

- **Modda:** Yarım: CHP ağacında `CHP_nullity_case` → `CHP_found_new_party` dalı var; AKP oynayan hiç görmüyor. 717/723/737 öncesini anlatıyor. Aranan: mutlak butlan.
- **Biçim:** İki olay: karar ve bölünme. CHP oyuncusunda kapalı.
- **Nereye:** `events/Turkey.txt`, pencereler 2026.5.21 - 2026.6.21 ve 2026.7.24 - 2026.8.24; ikinci, birincinin bayrağını ister. Haber etkisi için 667'deki gibi `Turkey_news.52`.
- **Koşullar:** [AKP] + `NOT = { has_completed_focus = CHP_nullity_case }` + CHP kapatılmamış
- **Metin:** TR Mutlak Butlan / Yeni Parti. "Mahkeme, ana muhalefetin iki buçuk yıl önceki kurultayını hiç yapılmamış saydı. Genel merkezin kapısında iki genel başkan var." / EN *Absolute Nullity / The New Party*
- **Seçenekler ve etkiler:**
  - (Karar) Yargı kararıdır: hazine −10, −0.03 istikrar, CHP −0.02.
  - (Bölünme) İkiye bölündüler: +50 siyasi güç, CHP −0.01, −0.01 istikrar.

#### NATO Ankara Zirvesi

**7-8 Temmuz 2026** · öncelik **yüksek** · iş **orta**

NATO liderleri Ankara'da toplandı; bildiride Ukrayna'ya 70 milyar avro yer aldı. Trump CAATSA yaptırımlarının kaldırılacağını ve F-35 satışını değerlendireceğini söyledi. Kaynak: [1](https://foreignpolicy.com/2026/07/08/nato-ankara-summit-declaration-full-text-trump-ukraine-russia/), [2](https://breakingdefense.com/2026/07/six-take-aways-from-the-2026-nato-summit/), [3](https://www.aljazeera.com/2026/7/7/trump-says-will-lift-sanctions-on-turkiye-consider-selling-f-35s)

- **Modda:** Yok. `TUR_akp_nordic_nato` ve 635 zinciri zirveye hazır zemin. Aranan: zirve, NATO Ankara.
- **Biçim:** Odak (ev sahipliği) + bitince gelen seçenekli olay (gündem). Dünya haberi `Turkey_news.53`.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_ankara_summit`, önkoşul `TUR_akp_nordic_nato`, konum (11,39) (boş).
- **Koşullar:** `has_idea = NATO_member`, `date > 2026.7.7`, USA ile savaş yok
- **Metin:** TR NATO Ankara Zirvesi. "Otuz iki lider Beştepe'de. Masada Ukrayna var, koridorda F-35." / EN *The Ankara Summit*
- **Seçenekler ve etkiler:**
  - (Gündem) Yaptırımları konuş: `TUR_akp_caatsa_idea` varsa kaldır, −50 siyasi güç.
  - (Gündem) Terörle mücadele paragrafı: `TUR_PKK_aggro` −5, +0.02 savaş desteği.
  - Odak ödülü: +100 siyasi güç, +0.02 istikrar, hazine −0.5. Maliyet: medium.

#### F-35 kapısı aralanıyor

**14-15 Aralık 2026** · öncelik **yüksek** · iş **küçük**

Trump G20'de Türkiye'nin F-35 almaya 'tam olarak uygun' olduğunu ve S-400'lerden vazgeçtiğini söyledi. Ankara S-400'lerin akıbetini doğrulamadı; Kongre'ye sertifika, 90 günlük bekleme ve CAATSA süreci duruyor. Kaynak: [1](https://www.aljazeera.com/news/2026/12/15/trump-says-erdogans-turkiye-to-finally-get-f-35s-what-changed-at-g20), [2](https://al-monitor.com/originals/2026/12/trump-says-turkey-qualifies-f-35-jets-after-s-400-pledge)

- **Modda:** Yarım: 724 (Ocak 2026 müzakeresi) −50 siyasi güçle bitip hiçbir yere varmıyor; `f-35_plan` ruhu `Turkey.340` ile siliniyor ve geri gelemiyor. Aranan: F-35, S-400.
- **Biçim:** Seçenekli olay: 724'ün karşılığı.
- **Nereye:** `events/Turkey.txt`, pencere 2026.12.14 - 2027.1.14.
- **Koşullar:** [AKP] + `has_country_flag = TUR_evf_Turkey_724` + `has_idea = NATO_member` + `NOT = { has_idea = f-35_plan }`
- **Metin:** TR S-400'e Karsi F-35. "Beyaz Saray 'hak ettiniz' diyor, Kongre 'önce belge' diyor. Karar Ankara'nın: hangar mı, batarya mı?" / EN *F-35s for the S-400s*
- **Seçenekler ve etkiler:**
  - S-400'leri elden çıkar (yalnız S-400 alındıysa; bunun için CAATSA maddesindeki `TUR_has_s400` bayrağı gerekir): `f-35_plan` geri gelir, `TUR_akp_caatsa_idea` kalkar, SOV'a `diplomatic_insults`, hazine −5.
  - S-400 kalsın, KAAN yetişir: +0.03 savaş desteği, SOV ile `military_cooperation`, USA'ya `note_of_protest`.

#### Mekke Paktı ve Doha imzaları

**7 Ağustos, 21 Ekim, 13 Kasım 2026** · öncelik **yüksek** · iş **orta**

Türkiye, Suudi Arabistan ve Pakistan birine saldırıyı hepsine saldırı sayan Mekke Ortak Savunma Anlaşması'nı imzaladı. Ekim'de Endonezya ve Katar'ın katıldığı Bedir mutabakatı (sanayi ve eğitim), Kasım'da Katar'la karşılıklı savunma anlaşması geldi. Kaynak: [1](https://www.aljazeera.com/news/2026/8/7/turkiye-saudi-arabi-pakistan-sign-joint-defence-agreement-whats-in-it), [2](https://breakingdefense.com/2026/08/saudi-arabia-turkey-pakistan-ink-joint-defense-agreement/), [3](https://www.aljazeera.com/news/2026/11/13/turkiye-and-qatar-sign-mutual-defence-agreement)

- **Modda:** Yok. `TUR_akp_qatar` üs odağı var. Aranan: Mekke, savunma paktı, Pakistan.
- **Biçim:** Odak + seçenek. Oyunda gerçek garanti (`give_guarantee`) savaş zinciri açabileceği için yalnızca oyuncu isterse verilir.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_mecca_pact`, önkoşul `TUR_akp_qatar`, konum (5,36) çevresi.
- **Koşullar:** `date > 2026.8.7`, SAU ve PAK var, birbirleriyle ve Türkiye'yle savaşta değil
- **Metin:** TR Mekke Paktı. "Üç ordu, tek madde: birine saldırı hepsine saldırıdır. NATO üyesi bir ülke için bu, ikinci bir şemsiye." / EN *The Mecca Pact*
- **Seçenekler ve etkiler:**
  - Ödül: +0.03 savaş desteği, SAU/PAK/QAT ile iki yönlü `military_cooperation`, +50 siyasi güç. Maliyet: large.
  - İsteğe bağlı olay: 'Şemsiyeyi genişlet' QAT'a garanti verir; 'kâğıt üstünde kalsın' +50 siyasi güç.

#### PKK çerçeve yasası ve MGK teyidi

**10-11 Ağustos 2026 (kamp tahliyesi 8 Ekim ve Kasım)** · öncelik **yüksek** · iş **orta**

Meclis, silah bırakan PKK üyelerinin dönüşünü düzenleyen kanunu 468 oyla kabul etti; uygulama, silah bırakmanın MGK'ca teyidine bağlı. Örgüt 26 Ekim 2025'te Türkiye'den çekildiğini duyurmuş, 2026 sonbaharında Irak'taki üslerini boşaltmıştı. Teyit kararı henüz haber olmadı. Kaynak: [1](https://www.jurist.org/news/2026/08/turkiye-enacts-conditional-legal-framework-for-pkk-members-as-terror-free-turkiye-process-advances/), [2](https://www.aljazeera.com/news/2026/8/11/turkiye-approves-pardon-like-bill-for-thousands-of-pkk-fighters), [3](https://www.al-monitor.com/originals/2026/11/turkey-says-pkk-evacuated-14-more-bases-northern-iraq)

- **Modda:** Yarım: 752-756 ve `TUR_akp_peace_commission` komisyonda bitiyor. Aranan: çerçeve yasa, teyit, MGK.
- **Biçim:** Odak (yasa) + seçenekli olay (teyit). Teyit gerçekte olmadığı için oyuncunun kararı olarak yazılır.
- **Nereye:** `tools/focus_specs/akp_history.toml` → `TUR_akp_framework_law`, önkoşul `TUR_akp_peace_commission`, konum (56,37) (boş). Teyit olayı odak bitince 60 gün sonra.
- **Koşullar:** `date > 2026.8.10`, `has_country_flag = TUR_PKK_tamed`
- **Metin:** TR Çerçeve Yasa / MGK Teyidi. "468 el kalktı. Yasa hazır, ama ilk maddesi bir kurulun iki cümlesini bekliyor: silahlar bırakılmıştır." / EN *The Framework Law / Confirmation*
- **Seçenekler ve etkiler:**
  - Odak ödülü: +0.04 istikrar, +50 siyasi güç, MHP +0.01. Maliyet: medium.
  - (Teyit) MGK teyit etsin: +0.03 istikrar, güneydoğu eyaletlerinde altyapı +1, −0.02 savaş desteği.
  - (Teyit) Henüz erken: +0.02 savaş desteği, −0.02 istikrar.

#### Irak paketi: Kerkük-Ceyhan ve Başika

**1 Ağustos ve 23-24 Eylül 2026** · öncelik **orta** · iş **küçük**

1973 tarihli boru hattı anlaşması 27 Temmuz'da bitti, 1 Ağustos'ta bir yıllık yeni anlaşma imzalandı. Eylül'de Türkiye Başika üssünü kademeli devretmeyi, Irak Sincar güvenliğinde iş birliğini kabul etti. Kaynak: [1](https://www.aljazeera.com/economy/2026/8/1/turkiye-and-iraq-sign-one-year-oil-pipeline-deal-amid-global-shift), [2](https://www.aljazeera.com/news/2026/9/24/turkiye-agrees-to-gradual-handover-of-bashiqa-base-to-iraq)

- **Modda:** Yok. 721 Barzani ziyareti, MHP'de `AU_kirkuk_turkmeneli`. Aranan: Kerkük-Ceyhan, Başika, boru hattı.
- **Biçim:** Tek seçenekli olay; iki konu bir pazarlık olarak birleşir.
- **Nereye:** `events/Turkey.txt`, pencere 2026.8.1 - 2026.9.1.
- **Koşullar:** [AKP] + IRQ var, savaş yok + Kerkük Türkiye'nin elinde değil
- **Metin:** TR Boru Hatti ve Basika. "1973'ten kalan boru hattı anlaşması bitti. Bağdat petrolü konuşurken üssü de masaya koyuyor." / EN *The Pipeline and Bashiqa*
- **Seçenekler ve etkiler:**
  - İkisini birden çöz: hazine +3, IRQ ile `new_embassies`, −0.01 savaş desteği.
  - Üs kalsın, petrol beklesin: +0.01 savaş desteği, hazine −3, IRQ'ya `note_of_protest`.

#### Fon krizi

**Eylül - Aralık 2026** · öncelik **yüksek** · iş **küçük**

SPK fonların tek hisseye yığılmasını sınırlayınca geri ödeme güçlüğü başladı; 7 portföy şirketinin 131 fonu tasfiyeye alındı, 455 binden fazla yatırımcı etkilendi. SPK yönetimi değişti, soruşturma sürüyor. Kaynak: [1](https://bianet.org/haber/turkeys-investment-fund-crisis-in-10-questions-phantom-returns-and-a-market-meltdown-323646), [2](https://www.dailysabah.com/business/economy/fund-probe-widens-as-turkiye-sets-up-board-to-oversee-liquidations), [3](https://medyascope.tv/2026/10/01/fon-krizi-nasil-basladi-nasil-oldu-ne-yapilabilirdi/)

- **Modda:** Yok. 668 (Morgan Stanley) tek borsa olayı. Aranan: fon, SPK, borsa.
- **Biçim:** Olay + süreli ruh (365 gün, kendiliğinden kalkar). Şirket ve kişi adı yazılmaz.
- **Nereye:** `events/Turkey.txt`, pencere 2026.9.14 - 2026.10.14. Ruh `TUR_fund_crisis_idea` → `common/ideas/TUR_akp_late.txt`. Ekonomi danışmanı ekranı varsa bu ruhu da saysın.
- **Koşullar:** [HERKES] (hangi iktidar olursa olsun)
- **Metin:** TR Fon Krizi. "Uygulamada bakiye duruyor, para çekilmiyor. 455 bin yatırımcı aynı soruyu soruyor: param nerede?" / EN *The Fund Crisis*
- **Seçenekler ve etkiler:**
  - Küçük yatırımcıyı kurtar: hazine −10, +0.01 istikrar, ruh 180 gün.
  - Piyasa kendi temizlesin: −0.04 istikrar, `TUR_fund_crisis_idea` (vergi geliri −%4) 365 gün.
  - SPK'yı baştan kur: −100 siyasi güç, ruh 180 gün.

#### Medyaya kayyum

**Ekim 2025 - 17 Kasım 2026** · öncelik **orta** · iş **küçük**

Can Holding'in yayın grubu (Eylül 2025) ve Tele1'den (Ekim 2025) sonra Halk TV'ye 14 Ekim, Sözcü TV'ye 17 Kasım 2026'da kayyum atandı. Basın örgütleri tepki gösterdi, savcılık soruşturmaları gerekçe gösterdi. Kaynak: [1](https://medyascope.tv/2026/11/17/tmsf-yonetimine-gecen-medya-kuruluslari/), [2](https://www.ntv.com.tr/turkiye/halk-tvye-kayyum-atandi-1746219), [3](https://www.diken.com.tr/sozcu-tvye-kayyim-atandi/)

- **Modda:** Yarım: 678 (Sözcü TV karartması) ve 684 var; `TMSF.txt` karar dosyası var. Aranan: Halk TV, Tele1, Can Holding.
- **Biçim:** Seçenekli olay; isteyen `common/decisions/TMSF.txt` içindeki kararlara bağlar.
- **Nereye:** `events/Turkey.txt`, pencere 2026.10.14 - 2026.11.14.
- **Koşullar:** [AKP] + `NOT = { has_completed_focus = CHP_free_press }`
- **Metin:** TR Ekranda Kayyum. "Akşam haberleri başlarken yönetim değişti. Kanal yayında, sunucular kapıda." / EN *A Trustee on Air*
- **Seçenekler ve etkiler:**
  - Yargı süreci işler: +50 siyasi güç, −0.03 istikrar, CHP +0.01.
  - Kanallara dokunma: −50 siyasi güç, +0.01 istikrar.

#### Libya'nın doğusu deniz anlaşmasını onayladı

**20 Ekim 2026** · öncelik **orta** · iş **küçük**

Tobruk'taki Temsilciler Meclisi 2019 tarihli Türkiye-Libya deniz yetki mutabakatını onayladı. Yunanistan ve AB kararı geçersiz saydı. Kaynak: [1](https://www.al-monitor.com/originals/2026/10/eastern-libya-parliament-approves-maritime-deal-turkey-drawing-greek-rejection), [2](https://www.thenationalnews.com/news/mena/2026/10/21/greece-rejects-libya-turkey-maritime-deal-after-eastern-parliament-approves-pact/)

- **Modda:** Yarım: `TUR_akp_libya` (2019) ve `TUR_akp_blue_homeland` var. Aranan: deniz yetki, Tobruk, Temsilciler Meclisi.
- **Biçim:** Olay: 2019 odağının yedi yıl sonraki sonucu. Türkiye'nin Ağustos 2026'da Ege ve Akdeniz'de ilan ettiği deniz parkları da metinde bir cümleyle geçebilir.
- **Nereye:** `events/Turkey.txt`, pencere 2026.10.20 - 2026.11.20.
- **Koşullar:** [AKP] + `has_completed_focus = TUR_akp_libya` + LBA var ve iç savaşta değil
- **Metin:** TR Tobruk'tan Onay. "Yedi yıl önce Trablus'un imzaladığı haritayı şimdi Tobruk da kabul ediyor. Atina haritayı tanımıyor." / EN *Approval from Tobruk*
- **Seçenekler ve etkiler:**
  - Harita tescillendi: +0.02 savaş desteği, +50 siyasi güç, LBA ile `new_embassies`, GRE'ye `diplomatic_insults`.

#### Karadeniz gazında ikinci faz

**17 Ekim 2026** · öncelik **yüksek** · iş **küçük**

Osman Gazi üretim platformu Karadeniz'e uğurlandı; hedef günlük 20 milyon m³, üretimin 2027 başında başlaması bekleniyor. Açıklanan rezerv 785 milyar m³. Kaynak: [1](https://alomaliye.com/2026/10/15/osman-gazi-karadenize-aciliyor/), [2](https://www.posta.com.tr/gundem/cumhurbaskani-erdogandan-onemli-aciklamalar-3053015)

- **Modda:** Yarım: 169, 174, 506 ve `TUR_akp_sakarya_gas` var, ikinci faz yok. Aranan: Osman Gazi, Faz 2.
- **Biçim:** Odak: aynı ruhun bir üst basamağı (yeni ruh eklenmez, takas edilir).
- **Nereye:** `tools/focus_specs/akp_economy.toml` → `TUR_akp_sakarya_phase2`, önkoşul `TUR_akp_sakarya_gas`, konum (39,27) (boş).
- **Koşullar:** `date > 2026.10.17`, `has_idea = TUR_akp_sakarya_gas_idea`
- **Metin:** TR Sakarya Faz 2. "Yüzen bir fabrika Boğaz'dan geçip Karadeniz'e çıktı. Dipteki gaz bu kez denizde işlenecek." / EN *Sakarya Phase Two*
- **Seçenekler ve etkiler:**
  - Ödül: hazine −8, `TUR_akp_sakarya_gas_idea` → `TUR_akp_sakarya_gas_idea_2` (vergi geliri +%4, istikrar +%2). Maliyet: medium.

#### Çağrı Bey Somali'de

**9 Nisan 2026** · öncelik **orta** · iş **küçük**

Türkiye'nin yurt dışındaki ilk derin deniz sondajı için Çağrı Bey Somali'ye ulaştı. Curad-1 kuyusunun yaklaşık 288 gün sürmesi bekleniyor; sonuç açıklanmadı. Kaynak: [1](https://enerji.gov.tr/news-detail?id=31801), [2](https://www.dha.com.tr/dunya/cagri-bey-sondaj-gemisi-somaliye-ulasti-2851956)

- **Modda:** Yok. `TUR_akp_turksom` dalın ucu. Aranan: Somali sondaj, Çağrı Bey.
- **Biçim:** Odak; sonuç bilinmediği için ödül rastgele sonuçlu.
- **Nereye:** `tools/focus_specs/akp_world.toml` → `TUR_akp_somalia_drilling`, önkoşul `TUR_akp_turksom`, konum (2,37) (boş).
- **Koşullar:** `date > 2026.4.9`, SOM var, savaşta değil
- **Metin:** TR Curad-1. "Mogadişu açıklarında üç buçuk kilometre suyun altına iniliyor. Bulursak Somali'nin, bulamazsak bizim faturamız." / EN *Curad-1*
- **Seçenekler ve etkiler:**
  - Ödül: hazine −3, SOM ile `military_cooperation`; %50 hazine +8 ve +0.02 istikrar, %50 yalnızca +10 donanma deneyimi. Maliyet: medium.

#### COP31 Antalya

**9-22 Kasım 2026** · öncelik **orta** · iş **küçük**

BM iklim zirvesi Antalya'da yapıldı. 'Antalya Paktı' olarak hazırlanan kapsamlı karar kabul edilmedi, bazı alanlarda kısmi anlaşmalar çıktı. Kaynak: [1](https://enb.iisd.org/antalya-un-climate-change-conference-cop31-summary), [2](https://carbonbrief.org/cop31-key-outcomes-for-food-forests-oceans-and-nature-at-the-un-climate-talks-in-antalya)

- **Modda:** Yok. Aranan: COP31, iklim zirvesi, Paris.
- **Biçim:** Seçenekli olay: ev sahibinin kömür-prestij ikilemi.
- **Nereye:** `events/Turkey.txt`, pencere 2026.11.9 - 2026.12.9.
- **Koşullar:** [HERKES] + Türkiye savaşta değil
- **Metin:** TR COP31 Antalya'da. "Dünya iklim için Antalya'da. Salonda kömürden çıkış konuşuluyor, santrallerde vardiya sürüyor." / EN *COP31 in Antalya*
- **Seçenekler ve etkiler:**
  - Antalya Paktı için bastır: −50 siyasi güç, +0.02 istikrar, GER/FRA ile `new_embassies`.
  - İyi bir ev sahibi olmak yeter: +50 siyasi güç, hazine −0.5.

### Düşük öncelikli olanlar

Zaman kalırsa. Hepsi küçük olay ya da odak.

#### 2020: Bahçesaray çığ faciası

**4-5 Şubat 2020.** Van Bahçesaray yolunda minibüsün üzerine çığ düştü; ertesi gün kurtarma ekibinin üzerine ikinci çığ geldi. Toplam 41-42 ölü (kaynaklar ayrışıyor), ikinci çığda ölenlerin çoğu kurtarmacı. Kaynak: [1](https://www.pbs.org/newshour/world/avalanche-in-turkey-kills-dozens-including-rescue-team), [2](https://medyascope.tv/2020/02/05/vanda-cig-faciasi-en-az-38-kisi-hayatini-kaybetti-arama-kurtarma-calismalarina-tipi-nedeniyle-ara-verildi/)

- **Modda:** Yok. Aranan: çığ, avalanche, Bahçesaray.
- **Biçim ve yer:** Olay: oyuncunun başına gelen afet, 179 (Elazığ) ile 162 (Pegasus) arasındaki boşluğu doldurur. `events/Turkey.txt`, pencere 2020.2.4 - 2020.3.4.
- **Koşullar:** [HERKES]
- **Metin:** TR Van'da Çig Faciasi. "Bahçesaray yolunda bir minibüsü çığ yuttu. Ertesi gün, arama sürerken ikinci bir çığ kurtarma ekibinin üzerine indi." / EN *The Van Avalanches*
- **Etki:** Ekipleri takviye et: −0.02 istikrar, hazine −0.025.

#### 2020: Fransız malı boykotu

**26 Ekim 2020.** Macron'un karikatür ve İslam sözlerinin ardından Erdoğan halkı Fransız malı almamaya çağırdı. Kaynak: [1](https://www.aljazeera.com/news/2020/10/26/turkish-president-call-for-sweeping-boycott-of-french-goods), [2](https://www.bloomberg.com/news/articles/2020-10-26/turkey-s-erdogan-urges-boycott-of-french-goods-deepening-spat)

- **Modda:** Yok. 672 yalnızca 2025 muhalefet boykotu. Aranan: boykot, Fransa, Macron.
- **Biçim ve yer:** Seçenekli olay. `events/Turkey.txt`, pencere 2020.10.26 - 2020.11.26. 672'nin yapısı örnek alınabilir.
- **Koşullar:** [AKP] + `NOT = { has_war_with = FRA }`
- **Metin:** TR Fransiz Mallarina Boykot. "Karikatür tartışması elçilik krizine döndü. Kürsüden boykot çağrısı bekleniyor." / EN *Boycott of French Goods*
- **Etki:** Fransız malı almayın: AKP +0.01, FRA'ya `diplomatic_insults`, −0.01 istikrar. / Gerilimi düşür: +25 siyasi güç.

#### 2021: Tam kapanma

**29 Nisan - 17 Mayıs 2021.** Üçüncü dalgada ülke 17 gün tam kapandı. Aşılama 14 Ocak'ta CoronaVac ile başlamıştı. Kaynak: [1](https://www.aljazeera.com/news/2021/4/26/turkey-announces-full-lockdown-in-bid-to-halt-covid-surge), [2](https://bianet.org/haber/turkey-declares-full-lockdown-until-may-17-243107)

- **Modda:** Yarım: COVID paneli ve `TUR_the_vaccination`, `TUR_buy_chinese_vaccines` kararları var; tam kapanma yok. Aranan: kapanma, lockdown.
- **Biçim ve yer:** Seçenekli olay: ayrı bir COVID mekaniği kurulmaz, var olan sistemin üstüne tek karar anı. `events/Turkey.txt`, pencere 2021.4.26 - 2021.5.26.
- **Koşullar:** [HERKES] + COVID kapalı oyunda ateşlenmemeli (panelin kullandığı bayrak uygulama sırasında bağlanır)
- **Metin:** TR Tam Kapanma. "Üçüncü dalga hastaneleri dolduruyor. Bilim Kurulu on yedi günlük kapanma istiyor, esnaf ise ayakta kalmak." / EN *Full Lockdown*
- **Etki:** On yedi gün evdeyiz: +0.02 istikrar, hazine −2. / Kısmi önlemler sürsün: −0.02 istikrar, +25 siyasi güç.

#### 2022: Herzog ve bin Selman Ankara'da

**9 Mart ve 22 Haziran 2022.** İsrail Cumhurbaşkanı Herzog 9 Mart'ta, Suudi Veliaht Prensi bin Selman 22 Haziran'da Ankara'ya geldi. Kaşıkçı davası Nisan'da Riyad'a devredilmişti; hak örgütleri bunu eleştirdi. Kaynak: [1](https://www.aljazeera.com/news/2022/3/9/israel-turkey-relations-herzog-visit-erdogan), [2](https://www.aljazeera.com/news/2022/6/22/saudi-crown-prince-mbs-visits-turkey-as-countries-normalise-ties)

- **Modda:** Yarım: 444 yalnızca Çavuşoğlu'nun İsrail gezisi; 691 Sisi. Aranan: Herzog, bin Selman, Kaşıkçı.
- **Biçim ve yer:** İki kısa olay; ikincisi seçenekli. `events/Turkey.txt`, pencereler 2022.3.9 - 2022.4.9 ve 2022.6.22 - 2022.7.22.
- **Koşullar:** [AKP] + `has_completed_focus = TUR_akp_normalization`; Herzog için ayrıca `NOT = { has_country_flag = TUR_akp_israel_rupture }`
- **Metin:** TR Herzog Ankara'da / Riyad ile Yeni Sayfa. "Riyad'la defter kapanıyor. Dava dosyası Suudi mahkemesinde, sermaye ise kapıda." / EN *Herzog in Ankara / A New Page with Riyadh*
- **Etki:** (bin Selman) Yeni sayfa: hazine +5, SAU'ya `new_embassies`, −0.01 istikrar. / Dava dosyası burada kalsın: +0.01 istikrar, SAU'ya `diplomatic_insults`.

#### 2022: KKTC Türk Devletleri Teşkilatı'nda

**11 Kasım 2022.** KKTC, Semerkant'taki 9. zirvede TDT'ye gözlemci üye kabul edildi. Kaynak: [1](https://www.haber7.com/siyaset/haber/3276595-kktc-turk-devletleri-teskilati-zirvesinde-gozlemci-uye-olarak-kabul-edildi), [2](https://www.sozcu.com.tr/kktc-turk-devletleri-teskilatina-gozlemci-uye-oldu-wp7473733)

- **Modda:** Yok. 389 (TDT adı) ve 660 (ortak alfabe) var; MHP'de `AU_trnc_two_states`. Aranan: gözlemci, Semerkant.
- **Biçim ve yer:** Olay. 389'dan sonra ikinci halka olur, 660'a bağlanır. `events/Turkey.txt`, pencere 2022.11.11 - 2022.12.11.
- **Koşullar:** `tag = TUR`, tarih, `has_government` faşist değil, UZB ve KAZ var
- **Metin:** TR KKTC Türk Dünyasinin Masasinda. "Semerkant'ta masaya bir bayrak daha kondu. Lefkoşa, tanınmasa da gözlemci." / EN *Northern Cyprus Joins the Turkic Table*
- **Etki:** Tek millet: +0.01 istikrar, +25 siyasi güç, CYP'ye `diplomatic_insults`.

#### 2022: Moskova'da Şam ile ilk temas

**28 Aralık 2022.** Türk ve Suriye savunma bakanları 11 yıl sonra ilk kez Moskova'da, Rus bakanın ev sahipliğinde görüştü. Kaynak: [1](https://www.aljazeera.com/news/2022/12/28/turkey-syria-russia-defence-ministers-hold-talks-in-moscow), [2](https://www.irishtimes.com/world/middle-east/2022/12/29/syrian-and-turkish-defence-ministers-meet-in-moscow)

- **Modda:** Yok. `TUR_akp_deal_assad` odağı 2010'ların yol ayrımı. Aranan: Moskova, savunma bakanları, Şam.
- **Biçim ve yer:** Seçenekli olay. `events/Turkey.txt`, pencere 2022.12.28 - 2023.1.28.
- **Koşullar:** [AKP] + `country_exists = SYR` + `NOT = { has_war_with = SYR }` + `NOT = { has_country_flag = TUR_evf_Turkey_751 }`
- **Metin:** TR Moskova'da Üçlü Masa. "On bir yıl sonra iki savunma bakanı aynı masada. Gündem sığınmacılar, sınır ve YPG." / EN *Three at the Table in Moscow*
- **Etki:** Şam'la konuşmayı sürdür: SYR ve SOV'a `new_embassies`, −0.01 istikrar. / Muhalefeti yalnız bırakma: +25 siyasi güç, SOV'a `note_of_protest`.

#### 2024: Kobani davası kararı

**16 Mayıs 2024.** Ankara 22. Ağır Ceza Mahkemesi 2014 Kobani protestoları davasında Demirtaş'a 42 yıl, Yüksekdağ'a 30 yıl 3 ay hapis verdi. Muhalefet kararı siyasi buldu. Kaynak: [1](https://www.ntv.com.tr/turkiye/kobani-davasinda-karar,2VW94GUNwEywTLsTmT0NJA), [2](https://bianet.org/haber/verdict-reached-in-kobani-trial-selahattin-demirtas-receives-42-year-prison-sentence-295466)

- **Modda:** Yok. 2014 olayları ağaçta geçiyor, karar yok. Aranan: Kobani karar, Demirtaş.
- **Biçim ve yer:** Olay, tek seçenek; metin 'mahkeme karar verdi, muhalefet şöyle dedi' dilinde. `events/Turkey.txt`, pencere 2024.5.16 - 2024.6.16. HDP davası bayrağı varsa metin sonuna bir cümle eklenir.
- **Koşullar:** [AKP]
- **Metin:** TR Kobani Davasinda Karar. "On yıl önceki protestoların davasında mahkeme kararını açıkladı. Partisi 'siyasi' dedi, hükümet 'yargı' dedi." / EN *Verdict in the Kobani Case*
- **Etki:** Karar mahkemenindir: −0.01 istikrar, `TUR_PKK_aggro` +3.

#### 2025: Zirai don ve gıda fiyatları

**10-13 Nisan 2025.** Don 65 ilde 16 ürünü vurdu; devlet sigortasız çiftçiye de destek kararı aldı. TARSİM tarafında 420 bin çiftçinin etkilendiği söylendi. Kaynak: [1](https://www.tarimorman.gov.tr/Haber/6733/Zirai-Dondan-Etkilenen-Ciftcilere-Destekleme-Odemesi-Yapilacak), [2](https://www.birgun.net/haber/sigortali-ciftcinin-zarari-21-milyar-lira-1-1-milyar-tlsi-karsilandi-626679)

- **Modda:** Yok. Aranan: zirai don, kuraklık, çiftçi.
- **Biçim ve yer:** Seçenekli olay. `events/Turkey.txt`, pencere 2025.4.13 - 2025.5.13.
- **Koşullar:** [HERKES]
- **Metin:** TR Zirai Don. "Birkaç gecede meyve çiçekleri karardı. Hasat yok, fiyat etiketi var." / EN *The April Frost*
- **Etki:** Zararı karşıla: hazine −1, +0.01 istikrar. / Sigorta yeter: −0.02 istikrar, AKP −0.01.

#### 2025: Yalova'da IŞİD baskını

**29 Aralık 2025.** Yalova'da hücre evi baskınında yaklaşık sekiz saat çatışıldı; 3 polis öldü, 6 IŞİD üyesi öldürüldü. Kaynak: [1](https://yetkinreport.com/2025/12/29/yalovada-isid-operasyonu-3-polis-sehit-6-terorist-olduruldu/), [2](https://medyascope.tv/2025/12/29/yalovada-isid-operasyonunda-catisma-3-polis-sehit-oldu/)

- **Modda:** Yok. 640 (kilise saldırısı) var. Aranan: Yalova, IŞİD 2025.
- **Biçim ve yer:** Olay, tek seçenek. `events/Turkey.txt`, pencere 2025.12.29 - 2026.1.29.
- **Koşullar:** [HERKES]
- **Metin:** TR Yalova'da Hücre Evi. "Gece ikide başlayan baskın saatlerce sürdü. Üç polis dönmedi." / EN *The Yalova Raid*
- **Etki:** Hücreler tek tek kapatılsın: +0.01 savaş desteği, −0.01 istikrar, hazine −0.1.

#### 2026: Halkbank davasında uzlaşma

**9 Mart 2026.** ABD'deki İran yaptırımları davası ertelenmiş kovuşturma anlaşmasıyla askıya alındı: para cezası ve suç kabulü yok, bağımsız denetçi var. Kaynak: [1](https://www.bankingdive.com/news/halkbank-doj-aml-iran-sanctions-turkey-agreement-case-dismiss/814330/), [2](https://www.aa.com.tr/en/americas/turkish-bank-us-justice-department-agree-to-deferred-prosecution/3857135)

- **Modda:** Yok. `TUR_akp_dec_17_25` ayrı konu. Aranan: Halkbank.
- **Biçim ve yer:** Olay, tek seçenek; ABD ile yakınlaşma dizisinin ilk halkası. `events/Turkey.txt`, pencere 2026.3.9 - 2026.4.9.
- **Koşullar:** [AKP] + USA ile savaş yok
- **Metin:** TR Halkbank Dosyasi. "New York'taki dava yıllar sonra bir anlaşmayla durdu. Ankara'da rahat bir nefes alındı." / EN *The Halkbank File*
- **Etki:** Sayfayı çevir: hazine +3, USA ile `new_embassies`.

#### 2026: Okul saldırıları

**14-15 Nisan 2026.** Siverek'te bir liseye silahlı saldırıda 16 kişi yaralandı; ertesi gün Kahramanmaraş'ta bir ortaokulda dokuz kişi öldürüldü, ağır yaralı bir öğrenciyle sayı ona çıktı. Bakanlık 25 Nisan'da 81 ile okul güvenliği genelgesi gönderdi. Kaynak: [1](https://www.aljazeera.com/amp/news/2026/4/16/endless-grief-turkey-mourns-victims-of-second-school-shooting-in-a-week), [2](https://www.hurriyetdailynews.com/amp/school-shooting-death-toll-rises-to-10-in-kahramanmaras-221747), [3](https://medyascope.tv/2026/04/16/urfa-ve-marastaki-okul-saldirilari-turkiye-genelinde-protesto-edildi/)

- **Modda:** Yok. Aranan: okul güvenliği, school.
- **Biçim ve yer:** Seçenekli politika olayı. Saldırı ayrıntısı ve isim yazılmaz; metin güvenlik kararına odaklanır. `events/Turkey.txt`, pencere 2026.4.16 - 2026.5.16.
- **Koşullar:** [HERKES]. Kullanıcı isterse atlanabilir: hassas konu.
- **Metin:** TR Okul Kapisinda. "İki günde iki okul. Ülke yasta; aileler tek şey istiyor: güvenli okul." / EN *At the School Gate*
- **Etki:** Her okula güvenlik: hazine −1, +0.01 istikrar. / Bireysel silaha sıkı ruhsat: −50 siyasi güç, +0.02 istikrar.

#### 2026: Aliağa çelik fabrikası patlaması

**9 Kasım 2026.** İzmir Aliağa'daki bir demir çelik fabrikasında patlamada en az 17 işçi öldü (bir kaynak 18 yazıyor). Savcılık soruşturma açtı. Kaynak: [1](https://aljazeera.com/news/2026/11/9/explosion-at-turkish-steel-plant-kills-at-least-16-people), [2](https://www.diken.com.tr/habas-demir-celik-fabrikasinda-patlama-olu-sayisi-17ye-cikti/)

- **Modda:** Yok. 166 (Hendek), 716 (Gebze) var. Dilovası (8 Kasım 2025, 7 ölü) da yok; tek olayda iki faciaya değinilebilir. Aranan: Aliağa, fabrika patlama, Dilovası.
- **Biçim ve yer:** Seçenekli olay: Amasra ile aynı kalıp, denetim temasını tamamlar. Şirket adı yazılmaz. `events/Turkey.txt`, pencere 2026.11.9 - 2026.12.9.
- **Koşullar:** [HERKES]
- **Metin:** TR Aliaga'da Patlama. "Ark ocağında patlama, ardından yangın. Bir yıl önce Dilovası'ndan sonra söylenenler yeniden söyleniyor." / EN *The Aliaga Explosion*
- **Etki:** İş güvenliği yasasını sıkılaştır: −50 siyasi güç, hazine −0.5, +0.01 istikrar. / Soruşturma yeter: −0.03 istikrar.

#### 2026: Aile ve Nüfus On Yılı

**2026-2035 (TÜİK verisi 21 Mayıs 2026).** Doğurganlık 2025'te 1,42'ye indi, yenilenme eşiğinin dokuz yıldır altında. Hükümet 2026-2035'i Aile ve Nüfus On Yılı ilan etti. Kaynak: [1](https://www.alomaliye.com/2026/05/21/dogurganlik-hizi-2025te-1-42ye-geriledi/), [2](https://www.trthaber.com/haber/turkiye/turkiyede-dogurganlik-hizi-142ye-dustu-945832.html)

- **Modda:** Yok. Aranan: doğurganlık, nüfus on yılı, Aile Yılı.
- **Biçim ve yer:** Odak: uzun vadeli politika, tek süreli ruh. `tools/focus_specs/akp_politics.toml` → `TUR_akp_family_decade`; diyanet dalının ucuna. Ruh `TUR_akp_family_decade_idea` 1095 gün (kendiliğinden kalkar).
- **Koşullar:** `date > 2026.1.1`
- **Metin:** TR Aile ve Nüfus On Yılı. "Doğurganlık dokuz yıldır yenilenme eşiğinin altında. Beştepe önümüzdeki on yılı aileye ayırıyor." / EN *The Decade of the Family*
- **Etki:** Ödül: `TUR_akp_family_decade_idea` (aylık nüfus artışı +%5, tüketim malı +%1), hazine −3, AKP +0.01. Maliyet: medium.

## 4. Eklenmemeli

| Konu | Neden |
|---|---|
| Aylık faiz kararlarının kalanı | 2020-2023 arası olaylar zaten yoğun; oyuncuya seçim sunmuyor. 2026 kararları (37, 36) da eklenmesin. |
| Narin cinayeti ve çocuk mağdurlu davalar | Gerçek bir çocuğun ölümü oyun malzemesi olmaz. |
| Thodex, Dilan Polat, tek tek iş insanı dosyaları | Yaşayan ya da yakın zamanda ölmüş gerçek kişiler; oyuna etkisi yok. |
| Hakem yumruğu, Riyad Süper Kupa krizi, bozkurt cezası | Kısa ömürlü spor gündemi, devlet kararı yok. |
| Bahis soruşturması (1024 futbolcu, Kasım 2025) | Seçenekleri zayıf; istenirse tek satırlık bir gazete haberi olur. |
| Sahte içki ölümleri | Mağdurlar ağır, hükümet seçimi zayıf. |
| 2026 orman yangınları | 1 Ağustos itibarıyla can kaybı bildirilmedi; 346, 173, 705 aynı konuyu işliyor. |
| Dilovası yangını (ayrı olay olarak) | Aliağa olayının metnine tek cümleyle girer; üst üste facia olayı oyuncuyu yorar. |
| Şırnak-Silopi 50,5 derece, tekil sıcaklık rekorları | Oyun etkisi yok. |
| LGBTİ+ etkinliği baskınları, münferit gözaltılar | Gerçek kişileri hedef gösterme riski, seçim değeri düşük. |
| Dünya Kupası 2026 (grupta veda) | Moral etkisi küçük, seçenek yok. Voleybol olayı aynı ihtiyacı karşılıyor. |
| ABD'nin %12,5 tarifesi (24 Temmuz 2026) | 60 ekonomiye birden geldi; MD'nin kendi ticaret olaylarıyla çakışır. Tek başına Türkiye olayı olmaz. |

## 5. Doğrulanamadı

| Konu | Durum |
|---|---|
| MGK'nın PKK teyidi | Karar haberi bulunamadı. Oyunda oyuncu kararı olarak öneriliyor. |
| S-400'lerin nereye gittiği ve CAATSA'nın resmen kalkması | Trump teslim edildiğini söyledi; Ankara doğrulamadı, Endonezya reddetti. |
| Curad-1 kuyusunun sonucu | Nisan 2026 sonrası sonuç haberi yok. |
| C-130 kazasının nedeni | Nihai rapora ulaşılamadı. Olay metni nedenden söz etmemeli. |
| HABAŞ ölü sayısı (17 mi 18 mi) | Kaynaklar ayrışıyor; metne 'en az 17' yazın. |
| Bahçesaray ölü sayısı (41 mi 42 mi), Amasra (43 mü 41 mi) | Kaynaklar ayrışıyor; olay metinleri sayı vermiyor. |
| İmamoğlu'nun 18 Kasım 2026 cezasının kesinleşmesi | Kesinleştiğine dair kaynak yok. Diploma davasının duruşması 25 Aralık 2026. |
| KAAN'ın yeni prototipinin uçuşu ve Akkuyu'nun ilk elektriği | İkisi için de gerçekleşme haberi yok; Akkuyu 2027'ye sarkmış görünüyor. |
| 2027 asgari ücreti | 22 Aralık 2026 itibarıyla karar bulunamadı. |
| Tatar'ın 18 Ekim 2020'de seçildiği gün | Ayrı bir 2020 kaynağı açılamadı; 2025 haberleri görevdeki cumhurbaşkanı olduğunu doğruluyor. |
| Türk askerinin Gazze gücüne katılması | Kesin bir konuşlanma haberi bulunamadı. |
| Şubat-Aralık 2026 hava kazaları, Hatay seli, Van depremi (20 Aralık 2026) | Yalnızca Wikipedia listesinde görüldü; ikinci kaynak aranmadı. |
| EYT'nin toplam maliyeti | Güvenilir tek bir rakam bulunamadı. |

**Kaynaklar hakkında:** bağlantıların hepsi arama sonuçlarında görüldü, ama her sayfa baştan sona açılıp okunmadı. Bir olayı yazmadan önce tarihini bağlantıdan bir kez daha kontrol edin.
