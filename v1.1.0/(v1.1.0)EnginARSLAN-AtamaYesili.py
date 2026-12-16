import os
import sys
import time
import random
import threading
import re
import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
from datetime import datetime

from selenium.webdriver import Chrome
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
    WebDriverException
)

# ------------------------------------------------------------
# SABİTLER
# ------------------------------------------------------------
SURUM = "v1.1.0"
PROGRAM_ADI = "Engin ARSLAN ile Atama Yeşili"
HEDEF_URL = "https://kariyerkapisi.gov.tr/isealim"

MIN_BEKLEME = 1.2
MAX_BEKLEME = 2.2
ILAN_YUKLEME_BEKLEME = 25

PARALEL_TARAYICI_SAYISI = 4
BOT_DURUM_POLL_MS = 250
BOT_BASLAMA_ARASI_MS = 600

PENCERE_G = 980
PENCERE_Y = 720

# -----------------------------------------------------------------
# ÖNLİSANS BÖLÜMLERİ
# -----------------------------------------------------------------
ONLISANS_BOLUMLERI = [
    "Acil Durum ve Afet Yönetimi", "Açık Deniz Sondaj Teknolojisi",
    "Açık Deniz Tabanı Uygulamaları Teknolojisi", "Ağız ve Diş Sağlığı",
    "Akıllı Altyapılar Teknikerliği", "Akıllı Sera Teknolojileri",
    "Akıllı Tarım ve Gıda Yönetimi", "Alternatif Enerji Kaynakları Teknolojisi",
    "Ambalaj Tasarımı", "Ameliyathane Hizmetleri", "Anestezi", "Arıcılık",
    "Arka-Yüz Yazılım Geliştirme", "Aşçılık", "Atçılık ve Antrenörlüğü",
    "Avcılık ve Yaban Hayatı", "Ayakkabı Tasarım ve Üretimi", "Bağcılık",
    "Bağcılık ve Bağ Ürünleri Teknolojisi", "Bahçe Tarımı",
    "Bankacılık ve Sigortacılık", "Basım ve Yayım Teknolojileri",
    "Bilgisayar Destekli Tasarım ve Animasyon", "Bilgisayar Operatörlüğü",
    "Bilgisayar Programcılığı", "Bilgisayar Teknolojisi",
    "Bilişim Güvenliği Teknolojisi", "Bitki Koruma", "Biyokimya",
    "Biyomedikal Cihaz Teknolojisi", "Bıçakçılık ve El Aletleri Üretim Teknolojisi",
    "Boya Teknolojisi", "Bulut Bilişim Operatörlüğü",
    "Büro Yönetimi ve Yönetici Asistanlığı", "Büyük Veri Analistliği",
    "Ceza İnfaz ve Güvenlik Hizmetleri", "CNC Programlama ve Operatörlüğü",
    "Coğrafi Bilgi Sistemleri", "Çağrı Merkezi Hizmetleri",
    "Çay Tarımı ve İşleme Teknolojisi", "Çevre Koruma ve Kontrol",
    "Çevre Sağlığı", "Çevre Sağlığı ve Çevresel Risk Yönetimi Teknikerliği",
    "Çevresel Ölçüm ve İzleme Sistemleri Teknikerliği",
    "Çim Alan Tesisi ve Yönetimi", "Çini Sanatı ve Tasarımı",
    "Çocuk Gelişimi", "Çocuk Koruma ve Bakım Hizmetleri",
    "Çok Boyutlu Modelleme ve Animasyon", "Deniz Brokerliği",
    "Deniz Ulaştırma ve İşletme", "Deniz ve Liman İşletmeciliği",
    "Deri Teknolojisi", "Dezenfeksiyon, Sterilizasyon ve Antisepsi Teknikerliği",
    "Dijital Dönüşüm Elektroniği", "Dijital Fabrika Teknolojileri",
    "Dijital Sağlık Sistemleri Teknikerliği", "Dijital Tarım Teknolojileri",
    "Diş Protez Teknolojisi", "Diyaliz", "Dış Ticaret",
    "Doğal Yapı Taşları Teknolojisi", "Doğalgaz ve Tesisatı Teknolojisi",
    "Döküm", "E-Ticaret ve Pazarlama", "Eczane Hizmetleri", "Elektrik",
    "Elektrik Enerjisi Üretim, İletim ve Dağıtımı",
    "Elektrik Makineleri Bakım ve Onarımı", "Elektrikli Cihaz Teknolojisi",
    "Elektronik Haberleşme Teknolojisi", "Elektronik Teknolojisi",
    "Elektronörofizyoloji", "Emlak Yönetimi", "Endüstri Ürünleri Tasarımı",
    "Endüstriyel Cam ve Seramik", "Endüstriyel Hammaddeler İşleme Teknolojisi",
    "Endüstriyel Kalıpçılık", "Enerji Tesisleri İşletmeciliği",
    "Engelli Bakımı ve Rehabilitasyon", "Engelliler İçin Gölge Öğreticilik",
    "Eser Koruma", "Et ve Ürünleri Teknolojisi", "Evde Hasta Bakımı",
    "Fiber Tekne İmalatı ve Kompozit Kalıp Teknolojileri",
    "Fidan Yetiştiriciliği", "Fizyoterapi", "Fındık Eksperliği",
    "Fotoğrafçılık ve Kameramanlık", "Geleneksel El Sanatları",
    "Geleneksel Tekstillerin Korunması ve Restorasyonu", "Gemi İnşaatı",
    "Gemi Makineleri İşletmeciliği", "Geoteknik", "Giyim Üretim Teknolojisi",
    "Gıda Kalite Kontrolü ve Analizi", "Gıda Teknolojisi", "Görsel İletişim",
    "Grafik Tasarımı", "Halıcılık ve Kilimcilik", "Halkla İlişkiler ve Tanıtım",
    "Harita ve Kadastro", "Hasta Bakımı", "Hava Aracı İmalat Teknolojileri",
    "Hava Lojistiği", "Havacılık Elektroniği Teknolojileri",
    "Hibrid ve Elektrikli Taşıtlar Teknolojisi",
    "Hidrojen ve Enerji Depolama Teknikerliği",
    "Hidrolik ve Pnömatik Teknikerliği", "İç Mekan Tasarımı",
    "İklimlendirme ve Soğutma Teknolojisi", "İkram Hizmetleri", "İlahiyat",
    "İlk ve Acil Yardım", "İmalat Yürütme Sistemleri Operatörlüğü",
    "İnşaat Teknolojisi", "İnsan Kaynakları Yönetimi",
    "İnsansız Araç Teknikerliği",
    "İnsansız Hava Aracı Teknolojisi ve Operatörlüğü",
    "İnternet ve Ağ Teknolojileri", "İş Makineleri Operatörlüğü",
    "İş Sağlığı ve Güvenliği", "İş ve Uğraşı Terapisi", "İslami İlimler",
    "İşletme Yönetimi", "Karayolu Yük Taşıtı Sürücülüğü",
    "Karbon Yönetimi Teknikerliği", "Kaynak Teknolojisi",
    "Kenevir Dokumacılığı", "Kimya Teknolojisi",
    "Kontrol ve Otomasyon Teknolojisi", "Kooperatifçilik",
    "Kozmetik Teknolojisi", "Kültürel Miras ve Turizm",
    "Kümes Hayvanları Yetiştiriciliği", "Kurumsal Bilişim Uzmanlığı",
    "Kuyumculuk ve Takı Tasarımı", "Laborant ve Veteriner Sağlık",
    "Laboratuvar Teknolojisi", "Lojistik", "Madencilik Teknolojisi",
    "Mahkeme Büro Hizmetleri", "Makine", "Makine Resim ve Konstrüksiyonu",
    "Maliye", "Mantarcılık", "Marina ve Yat İşletmeciliği",
    "Marka İletişimi", "Medya ve İletişim", "Mekatronik", "Mermer Teknolojisi",
    "Metalurji", "Meyve ve Sebze İşleme Teknolojisi",
    "Mimari Dekoratif Sanatlar", "Mimari Restorasyon", "Mobil Teknolojileri",
    "Mobilya ve Dekorasyon", "Moda Tasarımı", "Moda Yönetimi",
    "Muhasebe ve Vergi Uygulamaları", "Nükleer Teknoloji ve Radyasyon Güvenliği",
    "Nükleer Tıp Teknikleri", "Odyometri", "Ofis Teknolojileri ve Veri Yönetimi",
    "Optisyenlik", "Optoelektronik ve Elektro Optik Teknolojileri",
    "Organik Tarım", "Ormancılık ve Orman Ürünleri",
    "Ortopedik Protez ve Ortez", "Otobüs Kaptanlığı",
    "Otomotiv Gövde ve Yüzey İşlem Teknolojileri", "Otomotiv Teknolojisi",
    "Otonom Sistemler Teknikerliği", "Otopsi Yardımcılığı",
    "Oyun Geliştirme ve Programlama", "Ön-Yüz Yazılım Geliştirme",
    "Özel Güvenlik ve Koruma", "Pastacılık ve Ekmekçilik",
    "Patoloji Laboratuvar Teknikleri", "Pazarlama",
    "Perakende Satış ve Mağaza Yönetimi",
    "Peyzaj ve Süs Bitkileri Yetiştiriciliği", "Podoloji",
    "Polimer Teknolojisi", "Posta Hizmetleri", "Radyo ve Televizyon Teknolojisi",
    "Radyoterapi", "Rafineri ve Petro-Kimya Teknolojisi",
    "Raylı Sistemler Elektrik ve Elektronik",
    "Raylı Sistemler İşletmeciliği", "Raylı Sistemler Makine Teknolojisi",
    "Raylı Sistemler Makinistliği", "Raylı Sistemler Yol Teknolojisi",
    "Reklamcılık", "Robotik ve Yapay Zeka",
    "Saç Bakımı ve Güzellik Hizmetleri", "Sağlık Bilgi Sistemleri Teknikerliği",
    "Sağlık Kurumları İşletmeciliği", "Sağlık Turizmi İşletmeciliği",
    "Sahne Işık ve Ses Teknolojileri", "Sahne ve Dekor Tasarımı",
    "Sanal ve Artırılmış Gerçeklik", "Seracılık",
    "Seramik ve Cam Tasarımı", "Siber Güvenlik",
    "Siber Güvenlik Analistliği ve Operatörlüğü", "Silah Sanayi Teknikerliği",
    "Sivil Hava Ulaştırma İşletmeciliği", "Sivil Havacılık Kabin Hizmetleri",
    "Sivil Savunma ve İtfaiyecilik", "Sondaj Teknolojisi",
    "Sosyal Güvenlik", "Sosyal Hizmetler", "Sosyal Medya Yöneticiliği",
    "Su Altı Kaynak Teknolojisi", "Su Altı Teknolojisi",
    "Su Ürünleri İşleme Teknolojisi", "Su ve Atık Yönetimi Teknikerliği",
    "Sulama Teknolojisi", "Süt ve Besi Hayvancılığı",
    "Süt ve Ürünleri Teknolojisi", "Şarap Üretim Teknolojisi",
    "Tahribatsız Muayene", "Talaşlı Üretim Teknikerliği", "Tapu ve Kadastro",
    "Tarım Makineleri", "Tarım Makineleri ve Teknolojileri",
    "Tarım Teknolojisi", "Tarımsal İşletmecilik", "Tarla Bitkileri",
    "Tekstil Teknolojisi", "Tekstil ve Halı Makineleri",
    "Tele-Sağlık Teknikerliği", "Tıbbi Dokümantasyon ve Sekreterlik",
    "Tıbbi Görüntüleme Teknikleri", "Tıbbi Laboratuvar Teknikleri",
    "Tıbbi Tanıtım ve Pazarlama", "Tıbbi ve Aromatik Bitkiler",
    "Tıbbi Veri İşleme Teknikerliği", "Tohumculuk Teknolojisi",
    "Turist Rehberliği", "Turizm Animasyonu",
    "Turizm ve Otel İşletmeciliği", "Turizm ve Seyahat Hizmetleri",
    "Uçak Teknolojisi", "Uçuş Harekat Yöneticiliği",
    "Ulaştırma ve Trafik Hizmetleri", "Un ve Unlu Mamuller Teknolojisi",
    "Uzaktan Algılama ve Coğrafi Bilgi Sistemleri", "Üretimde Kalite Kontrol",
    "Web Tasarımı ve Kodlama", "Yağ Endüstrisi", "Yapay Zeka Operatörlüğü",
    "Yapı Denetimi", "Yapı Ressamlığı", "Yapı Tesisat Teknolojisi",
    "Yapı Yalıtım Teknolojisi", "Yapı Yüzeyi Tasarım Teknikerliği",
    "Yaşlı Bakımı", "Yat Kaptanlığı", "Yeni Medya ve Gazetecilik",
    "Yenilenebilir Enerji Teknikerliği", "Yerel Yönetimler",
    "Yeşil ve Ekolojik Bina Teknikerliği",
    "Zeytincilik ve Zeytin İşleme Teknolojisi",
]

# -----------------------------------------------------------------
# LİSANS BÖLÜMLERİ (378 Bölüm)
# -----------------------------------------------------------------
LISANS_BOLUMLERI = [
    "Abaza Dili ve Edebiyatı", "Acil Yardım ve Afet Yönetimi", "Adli Bilimler",
    "Adli Bilişim Mühendisliği", "Ağaç İşleri Endüstri Mühendisliği",
    "Aktüerya Bilimleri", "Alman Dili ve Edebiyatı",
    "Almanca Mütercim ve Tercümanlık", "Almanca Öğretmenliği",
    "Amerikan Kültürü ve Edebiyatı", "Animasyon ve Video Üretimi",
    "Antrenörlük Eğitimi", "Antropoloji", "Arap Dili ve Edebiyatı",
    "Arapça Mütercim ve Tercümanlık", "Arapça Öğretmenliği", "Arkeoloji",
    "Arkeoloji ve Sanat Tarihi", "Arnavut Dili ve Edebiyatı",
    "Astronomi ve Uzay Bilimleri", "Ayakkabı Tasarımı ve Üretimi",
    "Azerbaycan Türkçesi ve Edebiyatı", "Bahçe Bitkileri",
    "Bahçe ve Tarla Bitkileri", "Balıkçılık Teknolojisi",
    "Balıkçılık Teknolojisi Mühendisliği", "Bankacılık",
    "Bankacılık ve Finans", "Bankacılık ve Sigortacılık",
    "Basım Teknolojileri", "Basın ve Yayın",
    "Beden Eğitimi ve Spor Öğretmenliği", "Beslenme ve Diyetetik",
    "Bilgi Güvenliği Teknolojisi", "Bilgi ve Belge Yönetimi",
    "Bilgisayar Bilimleri", "Bilgisayar Bilimleri ve Mühendisliği",
    "Bilgisayar Mühendisliği", "Bilgisayar Teknolojisi ve Bilişim Sistemleri",
    "Bilgisayar ve Öğretim Teknolojileri Öğretmenliği", "Bilim Tarihi",
    "Bilişim Sistemleri Mühendisliği", "Bilişim Sistemleri ve Teknolojileri",
    "Bitki Koruma", "Bitkisel Üretim ve Teknolojileri", "Biyokimya",
    "Biyoloji", "Biyoloji Öğretmenliği", "Biyomedikal Mühendisliği",
    "Biyomühendislik", "Biyosistem Mühendisliği", "Biyoteknoloji",
    "Biyoteknoloji ve Genetik", "Boşnak Dili ve Edebiyatı",
    "Bulgar Dili ve Edebiyatı", "Bulgarca Mütercim ve Tercümanlık",
    "Cevher Hazırlama Mühendisliği", "Coğrafya", "Coğrafya Öğretmenliği",
    "Çağdaş Türk Lehçeleri ve Edebiyatları",
    "Çağdaş Yunan Dili ve Edebiyatı",
    "Çalışma Ekonomisi ve Endüstri İlişkileri", "Çerkez Dili ve Edebiyatı",
    "Çerkez Dili ve Kültürü", "Çeviribilimi", "Çevre Mühendisliği",
    "Çin Dili ve Edebiyatı", "Çince Mütercim ve Tercümanlık",
    "Çizgi Film ve Animasyon", "Çocuk Gelişimi",
    "Deniz Ulaştırma İşletme Mühendisliği", "Denizcilik İşletmeleri Yönetimi",
    "Deri Mühendisliği", "Dijital Oyun Tasarımı",
    "Dijital Yapımcılık ve Yayıncılık", "Dil ve Konuşma Terapisi",
    "Dilbilimi", "Diş Hekimliği", "Doğa Koruma ve Biyoçeşitlilik Yönetimi",
    "E-İşletme ve E-Ticaret", "E-Ticaret", "Ebelik", "Eczacılık",
    "Egzersiz ve Spor Bilimleri", "Ekonometri", "Ekonomi",
    "Ekonomi ve Finans", "El Sanatları", "Elektrik Mühendisliği",
    "Elektrik-Elektronik Mühendisliği", "Elektronik Mühendisliği",
    "Elektronik Ticaret ve Yönetimi", "Elektronik ve Haberleşme Mühendisliği",
    "Endüstri Mühendisliği", "Endüstriyel Tasarım",
    "Endüstriyel Tasarım Mühendisliği", "Enerji Bilimi ve Teknolojileri",
    "Enerji Sistemleri Mühendisliği", "Enerji Yönetimi", "Ergoterapi",
    "Ermeni Dili ve Kültürü", "Eski Yunan Dili ve Edebiyatı",
    "Fars Dili ve Edebiyatı", "Farsça Mütercim ve Tercümanlık", "Felsefe",
    "Felsefe Grubu Öğretmenliği", "Felsefe ve Yapay Zeka",
    "Fen Bilgisi Öğretmenliği", "Film Tasarımı ve Yönetimi", "Filoloji",
    "Finans ve Bankacılık", "Finansal Teknoloji", "Fizik",
    "Fizik Mühendisliği", "Fizik Öğretmenliği", "Fizyoterapi ve Rehabilitasyon",
    "Fotoğraf", "Fotoğraf ve Video", "Fotonik", "Fransız Dili ve Edebiyatı",
    "Fransızca Mütercim ve Tercümanlık", "Fransızca Öğretmenliği",
    "Gastronomi", "Gastronomi ve Mutfak Sanatları",
    "Gayrimenkul Geliştirme ve Yönetimi", "Gazetecilik",
    "Geleneksel Türk Sanatları", "Gemi İnşaatı ve Gemi Makineleri Mühendisliği",
    "Gemi Makineleri İşletme Mühendisliği",
    "Gemi ve Deniz Teknolojisi Mühendisliği", "Gemi ve Yat Tasarımı",
    "Genetik ve Biyomühendislik", "Gerontoloji", "Gıda Mühendisliği",
    "Gıda Teknolojisi", "Görsel İletişim Tasarımı", "Görsel Sanatlar",
    "Görsel Sanatlar ve İletişim Tasarımı", "Grafik", "Grafik Sanatlar",
    "Grafik Tasarımı", "Gümrük İşletme", "Gürcü Dili ve Edebiyatı",
    "Halkbilimi", "Halkla İlişkiler ve Pazarlama İletişimi",
    "Halkla İlişkiler ve Reklamcılık", "Halkla İlişkiler ve Tanıtım",
    "Harita Mühendisliği", "Hassas Tarım ve Tarımsal Robotlar",
    "Havacılık Elektrik ve Elektroniği", "Havacılık ve Uzay Mühendisliği",
    "Havacılık Yönetimi", "Hayvansal Üretim ve Teknolojileri", "Hemşirelik",
    "Hidrojeoloji Mühendisliği", "Hindoloji", "Hititoloji", "Hukuk",
    "Hungaroloji", "İbrani Dili ve Kültürü", "İç Mimarlık",
    "İç Mimarlık ve Çevre Tasarımı", "İç Mimarlık ve Mobilya Tasarımı",
    "İklim Bilimi ve Meteoroloji Mühendisliği", "İktisat", "İlahiyat",
    "İletişim", "İletişim Bilimleri", "İletişim Tasarımı ve Yönetimi",
    "İletişim ve Tasarımı", "İlköğretim Matematik Öğretmenliği",
    "İmalat Mühendisliği", "İngiliz Dilbilimi", "İngiliz Dili ve Edebiyatı",
    "İngilizce Mütercim ve Tercümanlık", "İngilizce Öğretmenliği",
    "İngilizce Öğretmenliği-ELT",
    "İngilizce, Fransızca Mütercim ve Tercümanlık",
    "İnsan Kaynakları Yönetimi", "İnşaat Mühendisliği",
    "İslam İktisadı ve Finans", "İslami İlimler", "İspanyol Dili ve Edebiyatı",
    "İspanyolca Mütercim ve Tercümanlık", "İstatistik",
    "İstatistik ve Bilgisayar Bilimleri", "İş Sağlığı ve Güvenliği",
    "İşletme", "İşletme Mühendisliği", "İşletme ve Yapay Zeka",
    "İtalyan Dili ve Edebiyatı", "Japon Dili ve Edebiyatı",
    "Japonca Mütercim ve Tercümanlık", "Japonca Öğretmenliği",
    "Jeofizik Mühendisliği", "Jeoloji Mühendisliği", "Kamu Yönetimi",
    "Kanatlı Hayvan Yetiştiriciliği", "Karşılaştırmalı Edebiyat",
    "Kentsel Tasarım ve Peyzaj Mimarlığı", "Kimya", "Kimya Mühendisliği",
    "Kimya Öğretmenliği", "Kimya-Biyoloji Mühendisliği", "Klasik Arkeoloji",
    "Kontrol ve Otomasyon Mühendisliği", "Kore Dili ve Edebiyatı",
    "Kurgu, Ses ve Görüntü Yönetimi", "Kuyumculuk ve Mücevher Tasarımı",
    "Kültür Varlıklarını Koruma ve Onarım", "Kültür ve İletişim Bilimleri",
    "Küresel Siyaset ve Uluslararası İlişkiler", "Kürt Dili ve Edebiyatı",
    "Latin Dili ve Edebiyatı", "Leh Dili ve Edebiyatı", "Lojistik Yönetimi",
    "Maden Mühendisliği", "Makine Mühendisliği", "Maliye",
    "Malzeme Bilimi ve Mühendisliği",
    "Malzeme Bilimi ve Nanoteknoloji Mühendisliği",
    "Malzeme Bilimi ve Teknolojileri", "Matematik", "Matematik Mühendisliği",
    "Matematik Öğretmenliği", "Matematik ve Bilgisayar Bilimleri",
    "Medya ve Görsel Sanatlar", "Medya ve İletişim", "Mekatronik Mühendisliği",
    "Metalurji ve Malzeme Mühendisliği", "Mimarlık", "Moda Tasarımı",
    "Moleküler Biyoloji ve Genetik", "Moleküler Biyoteknoloji",
    "Muhasebe ve Finans Yönetimi", "Mühendislik ve Doğa Bilimleri Programları",
    "Mütercim-Tercümanlık", "Müzecilik", "Nanobilim ve Nanoteknoloji",
    "Nanoteknoloji Mühendisliği", "Nükleer Enerji Mühendisliği", "Odyoloji",
    "Okul Öncesi Öğretmenliği", "Optik ve Akustik Mühendisliği",
    "Organik Tarım İşletmeciliği", "Orman Endüstrisi Mühendisliği",
    "Orman Mühendisliği", "Ortez ve Protez", "Otel Yöneticiliği",
    "Otomotiv Mühendisliği", "Özel Eğitim Öğretmenliği", "Paramedik",
    "Pazarlama", "Perfüzyon", "Petrol ve Doğalgaz Mühendisliği",
    "Peyzaj Mimarlığı", "Pilotaj", "Polimer Malzeme Mühendisliği",
    "Politika ve Ekonomi", "Protohistorya ve Ön Asya Arkeolojisi", "Psikoloji",
    "Psikolojik Danışmanlık ve Rehberlik",
    "Psikolojik Danışmanlık ve Rehberlik Öğretmenliği",
    "Radyo, Televizyon ve Sinema", "Raylı Sistemler Mühendisliği",
    "Rehberlik ve Psikolojik Danışmanlık", "Reklam Tasarımı ve İletişimi",
    "Reklamcılık", "Rekreasyon", "Rekreasyon Yönetimi",
    "Robotik ve Otonom Sistemler Mühendisliği", "Rus Dili ve Edebiyatı",
    "Rus Dili ve Edebiyatı Öğretmenliği", "Rusça Mütercim ve Tercümanlık",
    "Saç ve Güzellik Uygulamaları", "Sağlık Yönetimi", "Sanat Tarihi",
    "Sanat ve Kültür Yönetimi", "Sanat ve Sosyal Bilimler Programları",
    "Sermaye Piyasası", "Seyahat İşletmeciliği",
    "Seyahat İşletmeciliği ve Turizm Rehberliği", "Sınıf Öğretmenliği",
    "Sırp Dili ve Edebiyatı", "Siber Güvenlik Mühendisliği", "Sigortacılık",
    "Sigortacılık ve Aktüerya Bilimleri", "Sigortacılık ve Risk Yönetimi",
    "Sigortacılık ve Sosyal Güvenlik", "Sinema ve Dijital Medya",
    "Sinema ve Televizyon", "Sinoloji", "Siyaset Bilimi",
    "Siyaset Bilimi ve Kamu Yönetimi",
    "Siyaset Bilimi ve Uluslararası İlişkiler",
    "Sosyal Bilgiler Öğretmenliği", "Sosyal Hizmet", "Sosyoloji",
    "Su Bilimleri ve Mühendisliği", "Su Ürünleri Endüstrisi Mühendisliği",
    "Su Ürünleri Mühendisliği", "Sümeroloji", "Süryani Dili ve Edebiyatı",
    "Süt Teknolojisi", "Şehir ve Bölge Planlama", "Takı Tasarımı ve İmalatı",
    "Tapu Kadastro", "Tarım Ekonomisi",
    "Tarım Makineleri ve Teknolojileri Mühendisliği",
    "Tarım Ticareti ve İşletmeciliği", "Tarımsal Biyoteknoloji",
    "Tarımsal Genetik Mühendisliği", "Tarımsal Yapılar ve Sulama", "Tarih",
    "Tarih Öğretmenliği", "Tarih Öncesi Arkeolojisi", "Tarih ve Yapay Zeka",
    "Tarla Bitkileri", "Teknoloji ve Bilgi Yönetimi", "Tekstil Mühendisliği",
    "Tekstil Tasarımı", "Tekstil ve Moda Tasarımı",
    "Televizyon Haberciliği ve Programcılığı", "Tıp",
    "Tiyatro Eleştirmenliği ve Dramaturji", "Tohum Bilimi ve Teknolojisi",
    "Toprak Bilimi ve Bitki Besleme", "Turizm İşletmeciliği",
    "Turizm Rehberliği", "Turizm ve Gastronomi Yönetimi Programları",
    "Turizm ve Otel İşletmeciliği", "Turizm ve Otel Yönetimi",
    "Türk Dili ve Edebiyatı", "Türk Dili ve Edebiyatı Öğretmenliği",
    "Türk Halkbilimi", "Türk İslam Arkeolojisi", "Türkçe Öğretmenliği",
    "Türkoloji", "Tütün Eksperliği", "Uçak Bakım ve Onarım",
    "Uçak Elektrik ve Elektroniği", "Uçak Gövde ve Motor Bakımı",
    "Uçak Mühendisliği", "Ukrayna Dili ve Edebiyatı",
    "Uluslararası Finans", "Uluslararası Finans ve Bankacılık",
    "Uluslararası Girişimcilik", "Uluslararası İlişkiler",
    "Uluslararası İşletme Yönetimi", "Uluslararası Ticaret",
    "Uluslararası Ticaret ve Finans", "Uluslararası Ticaret ve Finansman",
    "Uluslararası Ticaret ve İşletmecilik",
    "Uluslararası Ticaret ve Lojistik", "Urdu Dili ve Edebiyatı",
    "Uygulamalı Bankacılık ve Finans", "Uzay Bilimleri ve Teknolojileri",
    "Uzay Mühendisliği", "Veri Bilimi ve Analitiği", "Veri Mühendisliği",
    "Veteriner", "Yaban Hayatı Ekolojisi ve Yönetimi",
    "Yapay Zeka Mühendisliği", "Yapay Zeka ve Makine Öğrenmesi",
    "Yapay Zeka ve Veri Analizi", "Yapay Zeka ve Veri Mühendisliği",
    "Yazılım Geliştirme", "Yazılım Mühendisliği", "Yeni Medya",
    "Yeni Medya ve İletişim", "Yerel Yönetimler",
    "Yiyecek ve İçecek İşletmeciliği", "Yönetim Bilimleri Programları",
    "Yönetim Bilişim Sistemleri", "Yunan Dili ve Edebiyatı",
    "Zaza Dili ve Edebiyatı", "Ziraat Mühendisliği Programları", "Zootekni",
]

VARSAYILAN_ONLISANS_BOLUM = "Bilgisayar Programcılığı"
VARSAYILAN_LISANS_BOLUM = "Psikolojik Danışmanlık ve Rehberlik"

IFADE_ONLISANS_VARYANTLARI = [
    "herhangi bir önlisans", "herhangi bir ön lisans",
    "herhangi bir önlisans bölüm", "herhangi bir ön lisans bölüm",
    "önlisans bölümlerinden", "ön lisans bölümlerinden",
    "önlisans programlarından", "ön lisans programlarından",
    "önlisans mezunu", "ön lisans mezunu",
]

IFADE_LISANS_VARYANTLARI = [
    "herhangi bir lisans", "herhangi bir lisans bölüm",
    "lisans bölümlerinden", "lisans programlarından", "lisans mezunu",
]

TEMA_LIGHT = {
    "arka": "#f0f4f0",
    "baslik_metin": "#2e7d32",
    "alt_metin": "#555555",
    "label_frame_fg": "#2e7d32",
    "label_frame_bg": "#f0f4f0",
    "log_bg": "#ffffff",
    "log_fg": "#000000",
    "buton_yesil": "#4caf50",
    "buton_kirmizi": "#f44336",
    "buton_tema": "#455a64",
    "buton_ayar": "#546e7a",
    "buton_devam": "#2e7d32",
    "ilan_ad": "#1565c0",
    "basari": "#2e7d32",
    "uyari": "#d84315",
    "hata": "#c62828",
    "muted": "#888888",
    "info": "#000000",
    "bot1_renk": "#1565c0",
    "bot2_renk": "#c2185b",
    "bot3_renk": "#ef6c00",
    "bot4_renk": "#6a1b9a",
    "kart_bg": "#ffffff",
    "kart_border": "#c8e6c9",
    "secim_bg": "#ffffff",
    "adim_aktif": "#2e7d32",
    "adim_pasif": "#bdbdbd",
    "combo_bg": "#ffffff",
    "combo_fg": "#000000",
    "combo_arrow": "#2e7d32",
    "radio_bg": "#ffffff",
}

TEMA_DARK = {
    "arka": "#121212",
    "baslik_metin": "#7cd492",
    "alt_metin": "#aaaaaa",
    "label_frame_fg": "#7cd492",
    "label_frame_bg": "#121212",
    "log_bg": "#1e1e1e",
    "log_fg": "#ffffff",
    "buton_yesil": "#43a047",
    "buton_kirmizi": "#e53935",
    "buton_tema": "#78909c",
    "buton_ayar": "#607d8b",
    "buton_devam": "#43a047",
    "ilan_ad": "#64b5f6",
    "basari": "#7cd492",
    "uyari": "#ffb74d",
    "hata": "#ef5350",
    "muted": "#aaaaaa",
    "info": "#ffffff",
    "bot1_renk": "#64b5f6",
    "bot2_renk": "#f06292",
    "bot3_renk": "#ffb74d",
    "bot4_renk": "#ba68c8",
    "kart_bg": "#1e1e1e",
    "kart_border": "#2e7d32",
    "secim_bg": "#1e1e1e",
    "adim_aktif": "#7cd492",
    "adim_pasif": "#555555",
    "combo_bg": "#252525",
    "combo_fg": "#ffffff",
    "combo_arrow": "#7cd492",
    "radio_bg": "#1e1e1e",
}


# ------------------------------------------------------------
# YARDIMCI FONKSİYONLAR
# ------------------------------------------------------------
def rastgele_bekle(min_s=MIN_BEKLEME, max_s=MAX_BEKLEME):
    time.sleep(random.uniform(min_s, max_s))


def masaustu_yolu():
    ev = os.path.expanduser("~")
    for isim in ["Masaüstü", "Desktop"]:
        yol = os.path.join(ev, isim)
        if os.path.exists(yol):
            return yol
    return ev


def normalize(metin):
    if not metin:
        return ""
    metin = metin.replace("\xa0", " ").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", metin.lower()).strip()


# ------------------------------------------------------------
# EXCEL YAZICI
# ------------------------------------------------------------
def excel_yaz(dosya_yolu, bp_liste, lisans_liste, onlisans_liste, secili_kriterler):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment

        wb = Workbook()
        sheet_eklendi = False

        bp_ifade = secili_kriterler.get("bp_ifade", "Seçilen Bölüm")
        sheet_adi_bp = re.sub(r"[\[\]:*?/\\]", "", bp_ifade)[:31].strip() or "Secilen Bolum"

        if secili_kriterler.get("bp", False):
            ws1 = wb.active if not sheet_eklendi else wb.create_sheet()
            ws1.title = sheet_adi_bp
            ws1.append(["#", "İlan Adı", "Alt Başlık", "Link"])
            for c in ws1[1]:
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill("solid", fgColor="2E7D32")
                c.alignment = Alignment(horizontal="center")
            if bp_liste:
                for i, ilan in enumerate(bp_liste, 1):
                    ws1.append([i, ilan["baslik"], ilan["alt_baslik"], ilan["url"]])
            else:
                ws1.append(["-", "Bu kriterde uygun ilan bulunamadı", "", ""])
            ws1.column_dimensions["A"].width = 5
            ws1.column_dimensions["B"].width = 50
            ws1.column_dimensions["C"].width = 40
            ws1.column_dimensions["D"].width = 60
            sheet_eklendi = True

        if secili_kriterler.get("lisans", False):
            ws_l = wb.active if not sheet_eklendi else wb.create_sheet()
            ws_l.title = "Herhangi Lisans"
            ws_l.append(["#", "İlan Adı", "Alt Başlık", "Link"])
            for c in ws_l[1]:
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill("solid", fgColor="6A1B9A")
                c.alignment = Alignment(horizontal="center")
            if lisans_liste:
                for i, ilan in enumerate(lisans_liste, 1):
                    ws_l.append([i, ilan["baslik"], ilan["alt_baslik"], ilan["url"]])
            else:
                ws_l.append(["-", "Bu kriterde uygun ilan bulunamadı", "", ""])
            ws_l.column_dimensions["A"].width = 5
            ws_l.column_dimensions["B"].width = 50
            ws_l.column_dimensions["C"].width = 40
            ws_l.column_dimensions["D"].width = 60
            sheet_eklendi = True

        if secili_kriterler.get("onlisans", False):
            ws2 = wb.active if not sheet_eklendi else wb.create_sheet()
            ws2.title = "Herhangi Önlisans"
            ws2.append(["#", "İlan Adı", "Alt Başlık", "Link"])
            for c in ws2[1]:
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill("solid", fgColor="C2185B")
                c.alignment = Alignment(horizontal="center")
            if onlisans_liste:
                for i, ilan in enumerate(onlisans_liste, 1):
                    ws2.append([i, ilan["baslik"], ilan["alt_baslik"], ilan["url"]])
            else:
                ws2.append(["-", "Bu kriterde uygun ilan bulunamadı", "", ""])
            ws2.column_dimensions["A"].width = 5
            ws2.column_dimensions["B"].width = 50
            ws2.column_dimensions["C"].width = 40
            ws2.column_dimensions["D"].width = 60

        wb.save(dosya_yolu)
        return True, ""

    except ImportError:
        return False, "openpyxl kütüphanesi kurulu değil. 'pip install openpyxl' komutunu çalıştırın."
    except Exception as e:
        return False, str(e)


# ------------------------------------------------------------
# BOT SINIFI
# ------------------------------------------------------------
class KariyerKapisiBot:
    def __init__(self, bot_id, log_cb, ifade_bp, sayaç_cb=None, ilan_cb=None,
                 secilen_kriterler=None):
        self.bot_id = bot_id
        self.driver = None
        self.log = log_cb
        self.ifade_bp = ifade_bp
        self.sayaç_cb = sayaç_cb or (lambda *a: None)
        self.ilan_cb = ilan_cb or (lambda *a: None)
        self.durduruldu = False
        self.secilen_kriterler = secilen_kriterler or {"bp": True, "onlisans": True, "lisans": False}

        self.uygun_ilanlar_bp = []
        self.uygun_ilanlar_onlisans = []
        self.uygun_ilanlar_lisans = []
        self.incelenen_sayisi = 0

    def tarayici_baslat(self, slot_index=0):
        self.log("🌐 Chrome başlatılıyor...", "info")
        options = Options()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")

        ekran_w, ekran_h = self._ekran_boyutu()
        slot = slot_index % PARALEL_TARAYICI_SAYISI
        satir = slot // 2
        sutun = slot % 2

        yarim_w = ekran_w // 2
        yarim_h = (ekran_h - 80) // 2

        x = sutun * yarim_w
        y = satir * yarim_h

        options.add_argument(f"--window-position={x},{y}")
        options.add_argument(f"--window-size={yarim_w},{yarim_h}")

        self.driver = webdriver.Chrome(options=options)
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        self.log(f"✅ Chrome hazır (slot {slot + 1}).", "success")
        return self.driver

    @staticmethod
    def _ekran_boyutu():
        try:
            import ctypes
            w = ctypes.windll.user32.GetSystemMetrics(0)
            h = ctypes.windll.user32.GetSystemMetrics(1)
            return w, h
        except Exception:
            return 1920, 1080

    def taramayi_baslat(self, baslangic_idx, bitis_idx, toplam):
        self.log(f"📋 Toplam {toplam} ilan var. "
                 f"Bu bot {baslangic_idx + 1}-{min(bitis_idx, toplam)} arasını tarayacak.", "info")

        for idx in range(baslangic_idx, min(bitis_idx, toplam)):
            if self.durduruldu:
                break
            try:
                guncel_butonlar = self._basvur_butonlarini_bul()
                if idx >= len(guncel_butonlar):
                    break
                buton = guncel_butonlar[idx]
                ilan_adi = self._kart_ilan_adini_bul(buton, idx + 1)
                self.ilan_cb(f"Bot {self.bot_id}: {ilan_adi}")
                self.log(f"🔎 İlan {idx + 1}/{toplam}: {ilan_adi[:70]}", "info")
                self._detaya_git_ve_tara(buton, ilan_adi, idx + 1)
            except StaleElementReferenceException:
                continue
            except Exception as e:
                self.log(f"⚠️ İlan {idx + 1} hatası: {str(e)}", "warning")
                continue
            rastgele_bekle()
        self.log("🏁 Bot taraması bitti.", "success")

    def _ilanlarin_yuklenmesini_bekle(self):
        bitis = time.time() + ILAN_YUKLEME_BEKLEME
        while time.time() < bitis:
            if self.durduruldu:
                return False
            try:
                pnl = self.driver.find_element(By.ID, "pnlIlanlar")
                butonlar = pnl.find_elements(
                    By.XPATH,
                    ".//a[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')] | "
                    ".//button[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')]"
                )
                if butonlar:
                    return True
            except Exception:
                pass
            time.sleep(0.5)
        return False

    def _basvur_butonlarini_bul(self):
        try:
            pnl = self.driver.find_element(By.ID, "pnlIlanlar")
            return pnl.find_elements(
                By.XPATH,
                ".//a[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')] | "
                ".//button[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')]"
            )
        except Exception:
            return []

    def _kart_ilan_adini_bul(self, buton, sira):
        try:
            kart = None
            for xp in [
                "./ancestor::div[contains(@class,'row')][1]",
                "./ancestor::div[contains(@class,'card')][1]",
                "./ancestor::tr[1]",
                "./ancestor::li[1]",
                "./ancestor::div[position()<=3][1]",
            ]:
                try:
                    kart = buton.find_element(By.XPATH, xp)
                    if kart:
                        break
                except Exception:
                    continue
            if not kart:
                return f"İlan {sira}"
            metin = kart.text.strip()
            if metin:
                satirlar = [s.strip() for s in metin.split("\n") if s.strip()]
                atlanacak = {"başvur", "başvuru", "detay", "detaylar", "i̇ncele", "incele"}
                adaylar = [s for s in satirlar if normalize(s) not in atlanacak and len(s) > 3]
                if adaylar:
                    return " - ".join(adaylar[:2])[:150]
            for xp in [".//h1", ".//h2", ".//h3", ".//h4", ".//h5", ".//h6", ".//b", ".//strong"]:
                try:
                    el = kart.find_element(By.XPATH, xp)
                    t = el.text.strip()
                    if t and len(t) > 3:
                        return t[:150]
                except Exception:
                    continue
        except Exception:
            pass
        return f"İlan {sira}"

    def _detaya_git_ve_tara(self, buton, ilan_adi, global_sira):
        ana_pencere = self.driver.current_window_handle
        yeni_pencere = False
        try:
            try:
                buton.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", buton)
            rastgele_bekle(1.5, 2.5)
            if len(self.driver.window_handles) > 1:
                self.driver.switch_to.window(self.driver.window_handles[-1])
                yeni_pencere = True
            rastgele_bekle(2, 3)

            bp_bulunan = []
            onlisans_bulunan = []
            lisans_bulunan = []
            self._sayfadaki_accordionlari_tara(ilan_adi, bp_bulunan, onlisans_bulunan, lisans_bulunan)

            self.incelenen_sayisi += 1
            self.sayaç_cb(self.bot_id, self.incelenen_sayisi,
                          len(self.uygun_ilanlar_bp),
                          len(self.uygun_ilanlar_onlisans),
                          len(self.uygun_ilanlar_lisans))

            detay_url = self.driver.current_url
            if self.secilen_kriterler.get("bp", False):
                for alt_baslik, _ in bp_bulunan:
                    self._listeye_ekle(self.uygun_ilanlar_bp, ilan_adi, detay_url, alt_baslik)
                    self.log(f"   ✅ {self.ifade_bp.upper()}: {alt_baslik[:60]}", "success")
            if self.secilen_kriterler.get("onlisans", False):
                for alt_baslik, _ in onlisans_bulunan:
                    self._listeye_ekle(self.uygun_ilanlar_onlisans, ilan_adi, detay_url, alt_baslik)
                    self.log(f"   ✅ ÖNLİSANS: {alt_baslik[:60]}", "success")
            if self.secilen_kriterler.get("lisans", False):
                for alt_baslik, _ in lisans_bulunan:
                    self._listeye_ekle(self.uygun_ilanlar_lisans, ilan_adi, detay_url, alt_baslik)
                    self.log(f"   ✅ LİSANS: {alt_baslik[:60]}", "success")
            self.sayaç_cb(self.bot_id, self.incelenen_sayisi,
                          len(self.uygun_ilanlar_bp),
                          len(self.uygun_ilanlar_onlisans),
                          len(self.uygun_ilanlar_lisans))
            if not bp_bulunan and not onlisans_bulunan and not lisans_bulunan:
                self.log("   ❌ Uygun değil.", "muted")
        except Exception as e:
            self.log(f"⚠️ Detay hatası: {str(e)}", "warning")
        finally:
            try:
                if yeni_pencere and len(self.driver.window_handles) > 1:
                    self.driver.close()
                    self.driver.switch_to.window(ana_pencere)
                else:
                    self.driver.switch_to.window(ana_pencere)
                    self.driver.back()
                rastgele_bekle(1.5, 2.5)
            except Exception:
                try:
                    self.driver.switch_to.window(ana_pencere)
                except Exception:
                    pass

    def _sayfadaki_accordionlari_tara(self, ana_ilan_adi, bp_liste, onlisans_liste, lisans_liste):
        ifade_bp_norm = normalize(self.ifade_bp)

        try:
            butonlar = self.driver.find_elements(
                By.XPATH,
                "//button[@data-bs-toggle='collapse' or @data-toggle='collapse']"
            )
        except Exception:
            butonlar = []

        if not butonlar:
            try:
                metin = self.driver.find_element(By.TAG_NAME, "body").text
                n = normalize(metin)
                bp = ifade_bp_norm in n
                onl = any(v in n for v in IFADE_ONLISANS_VARYANTLARI)
                lis = any(v in n for v in IFADE_LISANS_VARYANTLARI)
                if bp:
                    bp_liste.append((ana_ilan_adi, self.driver.current_url))
                if onl:
                    onlisans_liste.append((ana_ilan_adi, self.driver.current_url))
                if lis:
                    lisans_liste.append((ana_ilan_adi, self.driver.current_url))
            except Exception:
                pass
            return

        for idx, buton in enumerate(butonlar):
            if self.durduruldu:
                break
            try:
                alt_baslik = self._accordion_basligini_oku(buton) or f"Alt {idx + 1}"
                self.ilan_cb(f"Bot {self.bot_id}: {ana_ilan_adi}  →  {alt_baslik}")
                try:
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block:'center', behavior:'smooth'});",
                        buton
                    )
                    time.sleep(0.4)
                except Exception:
                    pass
                self._accordion_ac(buton)
                time.sleep(0.35)
                icerik = self._accordion_icerigini_oku(buton)
                icerik_norm = normalize(icerik)
                bp = ifade_bp_norm in icerik_norm
                onl = any(v in icerik_norm for v in IFADE_ONLISANS_VARYANTLARI)
                lis = any(v in icerik_norm for v in IFADE_LISANS_VARYANTLARI)
                if bp:
                    bp_liste.append((alt_baslik, self.driver.current_url))
                    self.log(f"   ✅ {self.ifade_bp}: {alt_baslik[:50]}", "success")
                if onl:
                    onlisans_liste.append((alt_baslik, self.driver.current_url))
                    self.log(f"   ✅ Önlisans: {alt_baslik[:50]}", "success")
                if lis:
                    lisans_liste.append((alt_baslik, self.driver.current_url))
                    self.log(f"   ✅ Lisans: {alt_baslik[:50]}", "success")
                if not bp and not onl and not lis:
                    self.log(f"   ❌ {alt_baslik[:50]}", "muted")
                rastgele_bekle(0.3, 0.7)
            except Exception:
                continue

    def _accordion_basligini_oku(self, buton):
        try:
            for xp in [".//h6", ".//h5", ".//h4", ".//h3", ".//b", ".//strong"]:
                try:
                    el = buton.find_element(By.XPATH, xp)
                    t = re.sub(r"\s+", " ", el.text).strip()
                    if t:
                        return t
                except Exception:
                    continue
        except Exception:
            pass
        try:
            t = re.sub(r"\s+", " ", buton.text).strip()
            if t:
                return t
        except Exception:
            pass
        return ""

    def _accordion_ac(self, buton):
        try:
            hedef_id = (buton.get_attribute("data-bs-target") or
                        buton.get_attribute("data-target") or "")
            if hedef_id:
                hedef_id = hedef_id.lstrip("#.")
                try:
                    icerik_div = self.driver.find_element(By.ID, hedef_id)
                    if "show" in (icerik_div.get_attribute("class") or "").split():
                        return True
                except Exception:
                    pass
            try:
                buton.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", buton)
            except Exception:
                self.driver.execute_script("arguments[0].click();", buton)
            time.sleep(0.35)
            return True
        except Exception:
            return False

    def _accordion_icerigini_oku(self, buton):
        parcalar = []
        try:
            hedef_id = (buton.get_attribute("data-bs-target") or
                        buton.get_attribute("data-target") or "")
            if hedef_id:
                hedef_id = hedef_id.lstrip("#.")
                icerik_div = self.driver.find_element(By.ID, hedef_id)
                parcalar.append(icerik_div.text or "")
                try:
                    parcalar.append(icerik_div.get_attribute("textContent") or "")
                except Exception:
                    pass
        except Exception:
            pass
        try:
            parent = buton.find_element(By.XPATH, "./..")
            parcalar.append(parent.text or "")
        except Exception:
            pass
        return "\n".join(p for p in parcalar if p)

    def _listeye_ekle(self, liste, baslik, url, alt_baslik):
        anahtar = (normalize(baslik), url, normalize(alt_baslik))
        for mevcut in liste:
            if (normalize(mevcut["baslik"]), mevcut["url"],
                normalize(mevcut["alt_baslik"])) == anahtar:
                return
        liste.append({"baslik": baslik, "url": url, "alt_baslik": alt_baslik})

    def durdur(self):
        self.durduruldu = True

    def tarayiciyi_kapat(self):
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
        except Exception:
            pass


# ------------------------------------------------------------
# ARAYÜZ
# ------------------------------------------------------------
class BotArayuz:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self.root.title(f"{PROGRAM_ADI}  ({SURUM})")
        self.tema = TEMA_LIGHT
        self.tema_adi = "light"

        ekran_g = self.root.winfo_screenwidth()
        ekran_y = self.root.winfo_screenheight()
        pencere_g = min(PENCERE_G, ekran_g - 40)
        pencere_y = min(PENCERE_Y, ekran_y - 100)

        self._pencereyi_ortala(pencere_g, pencere_y)

        self.root.resizable(False, False)
        self.root.deiconify()
        self.root.update_idletasks()
        self.root.after(30, lambda: self._pencereyi_ortala(pencere_g, pencere_y))
        self.root.after(60, lambda: self.root.attributes("-topmost", True))

        self.root.protocol("WM_DELETE_WINDOW", self._guvenli_kapat)

        self.ana_container = tk.Frame(self.root)
        self.ana_container.pack(fill="both", expand=True)

        self.mezuniyet_derecesi = tk.StringVar(value="onlisans")
        self.secili_bolum = tk.StringVar(value=VARSAYILAN_ONLISANS_BOLUM)
        self.ikincil_sart = tk.BooleanVar(value=True)
        self.cikti_secim = tk.StringVar(value="excel")

        self.botlar = []
        self.threadler = []
        self.tarama_aktif = False
        self.hazir_bot_sayisi = 0

        self.aktif_bot_sayisi = 0
        self.aktif_bot_lock = threading.Lock()
        self.aktif_bot_isimleri = set()

        self.durdurma_istendi = False
        self._tarama_hic_basladi = False

        self.loglar = []
        self.log_frame_listesi = []
        self.ilan_etiketleri = []
        self.ilan_degerleri = []

        self.rd_ikincil_evet = None
        self.rd_ikincil_hayir = None
        self.lbl_ikincil_grup = None

        self.ekran = None
        self._ekran_kurulum_olustur()
        self.tema_uygula()

        self.root.after(120, lambda: self._pencereyi_ortala(pencere_g, pencere_y))
        self.root.after(BOT_DURUM_POLL_MS, self._bot_durum_poll)

    def _guvenli_kapat(self):
        if self.tarama_aktif:
            if not messagebox.askyesno("Çıkış", "Tarama devam ediyor. Kapatmak istediğinize emin misiniz?"):
                return
        for bot in self.botlar:
            try:
                bot.durdur()
                bot.tarayiciyi_kapat()
            except Exception:
                pass
        self.root.destroy()

    def _pencereyi_ortala(self, g, y):
        self.root.update_idletasks()
        eg = self.root.winfo_screenwidth()
        ey = self.root.winfo_screenheight()
        x = max(0, (eg - g) // 2)
        y2 = max(0, (ey - y) // 2 - 20)
        self.root.geometry(f"{g}x{y}+{x}+{y2}")

    def _ekran_gecis_animasyonu(self, yeni_ekran_olusturucu):
        eski = self.ekran
        yeni_container = tk.Frame(self.ana_container)

        if eski is not None:
            eski.pack_forget()

        toplam_adim = 10
        gecikme = 12
        w = self.root.winfo_width() or PENCERE_G
        h = self.root.winfo_height() or PENCERE_Y

        def adim(i):
            if i > toplam_adim:
                if eski is not None:
                    try:
                        eski.destroy()
                    except Exception:
                        pass
                yeni_ekran_olusturucu(yeni_container)
                self.ekran = yeni_container
                self.tema_uygula()
                return

            oran = i / toplam_adim
            if eski is not None:
                try:
                    eski.place(x=int(-w * oran), y=0, width=w, height=h)
                    eski.place_configure(anchor="nw")
                except Exception:
                    pass
            try:
                yeni_container.place(x=int(w * (1 - oran)), y=0, width=w, height=h)
            except Exception:
                pass
            self.root.after(gecikme, lambda: adim(i + 1))

        yeni_container.place(x=w, y=0, width=w, height=h)
        self.root.after(10, lambda: adim(1))

    def _ikincil_sart_alani_olustur(self):
        for w in self.cerceve_ikincil.winfo_children():
            w.destroy()

        derece = self.mezuniyet_derecesi.get()
        t = self.tema

        if derece == "onlisans":
            baslik = "🎓  İkincil Şart — 'Herhangi bir önlisans' aransın mı?"
            evet_metin = "Evet, 'herhangi bir önlisans' şartlı ilanları da ayrı listede topla"
            hayir_metin = "Hayır, sadece seçtiğim önlisans bölümünü ara"
        else:
            baslik = "🎓  İkincil Şart — 'Herhangi bir lisans' aransın mı?"
            evet_metin = "Evet, 'herhangi bir lisans' şartlı ilanları da ayrı listede topla"
            hayir_metin = "Hayır, sadece seçtiğim lisans bölümünü ara"

        self.lbl_ikincil_grup = tk.Label(
            self.cerceve_ikincil,
            text=baslik,
            font=("Segoe UI", 10, "bold"),
            anchor="w",
            bg=t["kart_bg"], fg=t["info"]
        )
        self.lbl_ikincil_grup.pack(fill="x", pady=(0, 4))

        satir_frame = tk.Frame(self.cerceve_ikincil, bg=t["kart_bg"], bd=0, highlightthickness=0)
        satir_frame.pack(fill="x", pady=1)

        self.rd_ikincil_evet = tk.Radiobutton(
            satir_frame,
            text=evet_metin,
            variable=self.ikincil_sart,
            value=True,
            font=("Segoe UI", 9),
            anchor="w",
            cursor="hand2",
            bg=t["kart_bg"], fg=t["info"],
            activebackground=t["kart_bg"], activeforeground=t["info"],
            selectcolor=t["kart_bg"],
            bd=0, highlightthickness=0
        )
        self.rd_ikincil_evet.pack(side="left", padx=(0, 18), pady=1)

        self.rd_ikincil_hayir = tk.Radiobutton(
            satir_frame,
            text=hayir_metin,
            variable=self.ikincil_sart,
            value=False,
            font=("Segoe UI", 9),
            anchor="w",
            cursor="hand2",
            bg=t["kart_bg"], fg=t["info"],
            activebackground=t["kart_bg"], activeforeground=t["info"],
            selectcolor=t["kart_bg"],
            bd=0, highlightthickness=0
        )
        self.rd_ikincil_hayir.pack(side="left", pady=1)

    def _ekran_kurulum_olustur(self, container=None):
        if container is None:
            container = tk.Frame(self.ana_container)
            container.pack(fill="both", expand=True)
            self.ekran = container
        else:
            container.pack(fill="both", expand=True)
            self.ekran = container

        self.kurulum_ust = tk.Frame(container)
        self.kurulum_ust.pack(fill="x", padx=25, pady=(14, 4))

        self.lbl_adim1 = tk.Label(self.kurulum_ust, text="  1  Kurulum  ",
                                  font=("Segoe UI", 10, "bold"))
        self.lbl_adim1.pack(side="left")
        self.lbl_ok = tk.Label(self.kurulum_ust, text="  ────────  ",
                               font=("Segoe UI", 10))
        self.lbl_ok.pack(side="left")
        self.lbl_adim2 = tk.Label(self.kurulum_ust, text="  2  Tarama  ",
                                  font=("Segoe UI", 10))
        self.lbl_adim2.pack(side="left")

        self.btn_tema_k = tk.Button(
            self.kurulum_ust,
            text="🌙 Dark" if self.tema_adi == "light" else "☀️ Light",
            font=("Segoe UI", 9, "bold"),
            relief="flat", cursor="hand2", padx=12, pady=4,
            bd=0, highlightthickness=0,
            command=self._tema_degistir
        )
        self.btn_tema_k.pack(side="right")

        self.kurulum_baslik_frame = tk.Frame(container)
        self.kurulum_baslik_frame.pack(fill="x", pady=(4, 8))

        self.lbl_kurulum_baslik = tk.Label(
            self.kurulum_baslik_frame, text="⚙️  Kurulum",
            font=("Segoe UI", 16, "bold")
        )
        self.lbl_kurulum_baslik.pack(anchor="center")
        self.lbl_kurulum_alt = tk.Label(
            self.kurulum_baslik_frame,
            text="Arama kriterlerini ve çıktı tercihini belirleyin",
            font=("Segoe UI", 9)
        )
        self.lbl_kurulum_alt.pack(anchor="center", pady=(1, 0))

        self.kurulum_icerik = tk.Frame(container)
        self.kurulum_icerik.pack(anchor="center", fill="x", padx=110, pady=(0, 6))

        self.kart_mezuniyet = tk.Frame(self.kurulum_icerik, bd=1, relief="solid",
                                       highlightthickness=1)
        self.kart_mezuniyet.pack(fill="x", pady=(0, 8))

        self.lbl_kart_mezuniyet = tk.Label(
            self.kart_mezuniyet, text="🎓  Mezuniyet Derecesi",
            font=("Segoe UI", 11, "bold"), anchor="w"
        )
        self.lbl_kart_mezuniyet.pack(fill="x", padx=18, pady=(8, 1))

        self.lbl_kart_mezuniyet_alt = tk.Label(
            self.kart_mezuniyet,
            text="Mezuniyet derecenizi seçin. Bölüm listesi buna göre değişecektir.",
            font=("Segoe UI", 8, "italic"), anchor="w"
        )
        self.lbl_kart_mezuniyet_alt.pack(fill="x", padx=18, pady=(0, 5))

        self.cerceve_mezuniyet = tk.Frame(self.kart_mezuniyet, bd=0, highlightthickness=0)
        self.cerceve_mezuniyet.pack(fill="x", padx=25, pady=(0, 8))

        self.rd_onlisans_derece = tk.Radiobutton(
            self.cerceve_mezuniyet,
            text="Önlisans mezunuyum",
            variable=self.mezuniyet_derecesi,
            value="onlisans",
            font=("Segoe UI", 10, "bold"), anchor="w", cursor="hand2",
            bd=0, highlightthickness=0,
            command=self._mezuniyet_degisti
        )
        self.rd_onlisans_derece.pack(side="left", padx=(0, 24), pady=1)

        self.rd_lisans_derece = tk.Radiobutton(
            self.cerceve_mezuniyet,
            text="Lisans mezunuyum",
            variable=self.mezuniyet_derecesi,
            value="lisans",
            font=("Segoe UI", 10, "bold"), anchor="w", cursor="hand2",
            bd=0, highlightthickness=0,
            command=self._mezuniyet_degisti
        )
        self.rd_lisans_derece.pack(side="left", pady=1)

        self.kart_kriter = tk.Frame(self.kurulum_icerik, bd=1, relief="solid",
                                    highlightthickness=1)
        self.kart_kriter.pack(fill="x", pady=(0, 8))

        self.lbl_kart_kriter = tk.Label(
            self.kart_kriter, text="🔍  Arama Kriterleri",
            font=("Segoe UI", 11, "bold"), anchor="w"
        )
        self.lbl_kart_kriter.pack(fill="x", padx=18, pady=(8, 1))

        self.lbl_kart_kriter_alt = tk.Label(
            self.kart_kriter,
            text="Bölüm seçin. İkincil şartı Evet/Hayır olarak belirleyin.",
            font=("Segoe UI", 8, "italic"), anchor="w"
        )
        self.lbl_kart_kriter_alt.pack(fill="x", padx=18, pady=(0, 5))

        self.cerceve_bolum = tk.Frame(self.kart_kriter, bd=0, highlightthickness=0)
        self.cerceve_bolum.pack(fill="x", padx=25, pady=(0, 4))

        self.lbl_bolum = tk.Label(
            self.cerceve_bolum,
            text="📚  Önlisans Bölümü Seçin:",
            font=("Segoe UI", 10, "bold"), anchor="w"
        )
        self.lbl_bolum.pack(fill="x", pady=(0, 3))

        self.cmb_bolum = ttk.Combobox(
            self.cerceve_bolum,
            textvariable=self.secili_bolum,
            values=ONLISANS_BOLUMLERI,
            state="readonly",
            font=("Segoe UI", 10),
            height=18
        )
        self.cmb_bolum.pack(fill="x", ipady=2)
        self.cmb_bolum.bind("<<ComboboxSelected>>", lambda e: self._kriter_ozet_guncelle())

        self.cerceve_ikincil = tk.Frame(self.kart_kriter, bd=0, highlightthickness=0)
        self.cerceve_ikincil.pack(fill="x", padx=25, pady=(4, 8))
        self._ikincil_sart_alani_olustur()

        self.kart_cikti = tk.Frame(self.kurulum_icerik, bd=1, relief="solid",
                                   highlightthickness=1)
        self.kart_cikti.pack(fill="x", pady=(0, 8))

        self.lbl_kart_cikti = tk.Label(
            self.kart_cikti, text="📄  Çıktı Tercihi",
            font=("Segoe UI", 11, "bold"), anchor="w"
        )
        self.lbl_kart_cikti.pack(fill="x", padx=18, pady=(8, 1))

        self.lbl_kart_cikti_alt = tk.Label(
            self.kart_cikti,
            text="Sonuçların hangi formatta kaydedileceğini seçin",
            font=("Segoe UI", 8, "italic"), anchor="w"
        )
        self.lbl_kart_cikti_alt.pack(fill="x", padx=18, pady=(0, 5))

        cikti_satir = tk.Frame(self.kart_cikti, bd=0, highlightthickness=0)
        cikti_satir.pack(fill="x", padx=25, pady=(0, 8))

        self.rd_excel = tk.Radiobutton(
            cikti_satir, text="📊  Excel (.xlsx)  —  önerilen",
            variable=self.cikti_secim, value="excel",
            font=("Segoe UI", 10), anchor="w", cursor="hand2",
            bd=0, highlightthickness=0
        )
        self.rd_excel.pack(side="left", padx=(0, 20), pady=1)
        self.rd_txt = tk.Radiobutton(
            cikti_satir, text="📃  TXT (.txt)",
            variable=self.cikti_secim, value="txt",
            font=("Segoe UI", 10), anchor="w", cursor="hand2",
            bd=0, highlightthickness=0
        )
        self.rd_txt.pack(side="left", pady=1)

        self.btn_devam = tk.Button(
            container, text="✅  Devam  →",
            font=("Segoe UI", 12, "bold"),
            relief="flat", cursor="hand2", padx=36, pady=9,
            bd=0, highlightthickness=0,
            command=self._devam_tiklandi
        )
        self.btn_devam.pack(anchor="center", pady=(6, 4))

        self.lbl_surum_k = tk.Label(container, text=f"Sürüm: {SURUM}",
                                    font=("Segoe UI", 7))
        self.lbl_surum_k.pack(side="bottom", pady=3)

    def _mezuniyet_degisti(self):
        derece = self.mezuniyet_derecesi.get()
        if derece == "onlisans":
            self.cmb_bolum.configure(values=ONLISANS_BOLUMLERI)
            self.secili_bolum.set(VARSAYILAN_ONLISANS_BOLUM)
            self.lbl_bolum.configure(text="📚  Önlisans Bölümü Seçin:")
            self.ikincil_sart.set(True)
        else:
            self.cmb_bolum.configure(values=LISANS_BOLUMLERI)
            self.secili_bolum.set(VARSAYILAN_LISANS_BOLUM)
            self.lbl_bolum.configure(text="📚  Lisans Bölümü Seçin:")
            self.ikincil_sart.set(True)

        self._ikincil_sart_alani_olustur()
        self._kriter_ozet_guncelle()

    def _devam_tiklandi(self):
        secili = self.secili_bolum.get().strip()
        if not secili:
            messagebox.showwarning("Bölüm Seçilmedi",
                                   "Lütfen bir bölüm seçin.")
            return
        self._ekran_gecis_animasyonu(self._ekran_tarama_olustur)

    def _ekran_tarama_olustur(self, container):
        self.tarama_container = container

        self.lbl_surum_t = tk.Label(container, text=f"Sürüm: {SURUM}",
                                    font=("Segoe UI", 7))
        self.lbl_surum_t.pack(side="bottom", pady=3)

        self.btnf = tk.Frame(container)
        self.btnf.pack(side="bottom", fill="x", padx=20, pady=(4, 8))

        self.btn_baslat = tk.Button(
            self.btnf, text="▶ Taramayı Başlat",
            font=("Segoe UI", 10, "bold"),
            relief="flat", cursor="hand2", padx=26, pady=8,
            bd=0, highlightthickness=0,
            command=self._baslat
        )
        self.btn_baslat.pack(side="left", padx=6)
        self.btn_durdur = tk.Button(
            self.btnf, text="⏹ Durdur",
            font=("Segoe UI", 10, "bold"),
            relief="flat", cursor="hand2", padx=26, pady=8,
            bd=0, highlightthickness=0,
            state="disabled", command=self._durdur
        )
        self.btn_durdur.pack(side="left", padx=6)

        self.tarama_ust = tk.Frame(container)
        self.tarama_ust.pack(side="top", fill="x", padx=20, pady=(10, 4))
        self.lbl_tarama_baslik = tk.Label(
            self.tarama_ust, text=f"{PROGRAM_ADI}",
            font=("Segoe UI", 14, "bold")
        )
        self.lbl_tarama_baslik.pack(side="left")

        self.btn_tema_t = tk.Button(
            self.tarama_ust,
            text="🌙 Dark" if self.tema_adi == "light" else "☀️ Light",
            font=("Segoe UI", 9, "bold"),
            relief="flat", cursor="hand2", padx=10, pady=4,
            bd=0, highlightthickness=0,
            command=self._tema_degistir
        )
        self.btn_tema_t.pack(side="right", padx=(5, 0))
        self.btn_ayarlar = tk.Button(
            self.tarama_ust, text="⚙️  Geri Dön",
            font=("Segoe UI", 9, "bold"),
            relief="flat", cursor="hand2", padx=10, pady=4,
            bd=0, highlightthickness=0,
            command=self._ayarlara_don
        )
        self.btn_ayarlar.pack(side="right", padx=(5, 0))

        self.lbl_kriter_ozet = tk.Label(
            container, text=self._kriter_ozet_metni(),
            font=("Segoe UI", 8, "italic")
        )
        self.lbl_kriter_ozet.pack(side="top", pady=(0, 3))

        self.durum_frame = tk.LabelFrame(
            container, text="📊 Genel Durum",
            font=("Segoe UI", 9, "bold"), padx=10, pady=4
        )
        self.durum_frame.pack(side="top", fill="x", padx=20, pady=3)

        self.lbl_incelenen = tk.Label(self.durum_frame, text="İncelenen: 0",
                                      font=("Segoe UI", 9))
        self.lbl_incelenen.pack(side="left", padx=8)

        self.lbl_bp = tk.Label(
            self.durum_frame,
            text=f"{self.secili_bolum.get()}: 0",
            font=("Segoe UI", 9, "bold")
        )
        self.lbl_bp.pack(side="left", padx=8)

        derece = self.mezuniyet_derecesi.get()
        self.lbl_ikincil = None
        if self.ikincil_sart.get():
            etiket = "Lisans: 0" if derece == "lisans" else "Önlisans: 0"
            self.lbl_ikincil = tk.Label(
                self.durum_frame, text=etiket,
                font=("Segoe UI", 9, "bold")
            )
            self.lbl_ikincil.pack(side="left", padx=8)

        self.lbl_bot_durum = tk.Label(self.durum_frame, text="Botlar: hazır",
                                      font=("Segoe UI", 8, "italic"))
        self.lbl_bot_durum.pack(side="right", padx=8)

        self.ilan_frame = tk.LabelFrame(
            container, text="🔎 Şu An Kontrol Edilen İlanlar",
            font=("Segoe UI", 9, "bold"), padx=10, pady=4
        )
        self.ilan_frame.pack(side="top", fill="x", padx=20, pady=3)

        self.ilan_etiketleri = []
        self.ilan_degerleri = []

        for i in range(PARALEL_TARAYICI_SAYISI):
            b_frame = tk.Frame(self.ilan_frame)
            b_frame.pack(fill="x", pady=1)
            etiket = tk.Label(b_frame, text=f"Bot {i + 1}:",
                              font=("Segoe UI", 8, "bold"))
            etiket.pack(side="left", padx=(0, 5))
            deger = tk.Label(
                b_frame, text="—", font=("Segoe UI", 8, "bold"),
                wraplength=760, justify="left", anchor="w"
            )
            deger.pack(side="left", fill="x", expand=True)
            self.ilan_etiketleri.append(etiket)
            self.ilan_degerleri.append(deger)

        self.log_container = tk.Frame(container)
        self.log_container.pack(side="top", fill="both", expand=True, padx=20, pady=3)
        self.log_container.grid_rowconfigure(0, weight=1)
        self.log_container.grid_rowconfigure(1, weight=1)
        self.log_container.grid_columnconfigure(0, weight=1)
        self.log_container.grid_columnconfigure(1, weight=1)

        self.loglar = []
        self.log_frame_listesi = []

        for i in range(PARALEL_TARAYICI_SAYISI):
            satir = i // 2
            sutun = i % 2
            lf = tk.LabelFrame(
                self.log_container,
                text=f"📝 İşlem Günlüğü — Bot {i + 1}",
                font=("Segoe UI", 9, "bold"), padx=4, pady=4
            )
            lf.grid(row=satir, column=sutun, sticky="nsew", padx=2, pady=2)
            log = scrolledtext.ScrolledText(
                lf, font=("Consolas", 8), wrap="word", state="disabled",
                bd=0, highlightthickness=0
            )
            log.pack(fill="both", expand=True)
            for tag in ("info", "success", "warning", "error", "muted"):
                log.tag_config(tag)
            self.loglar.append(log)
            self.log_frame_listesi.append(lf)

    def _kriter_ozet_guncelle(self):
        try:
            if hasattr(self, "lbl_kriter_ozet") and self.lbl_kriter_ozet.winfo_exists():
                self.lbl_kriter_ozet.configure(text=self._kriter_ozet_metni())
        except Exception:
            pass

    def _kriter_ozet_metni(self):
        derece = self.mezuniyet_derecesi.get()
        parcaciklar = [f"📚 {self.secili_bolum.get()}"]
        if derece == "onlisans":
            parcaciklar.append("🎓 Önlisans")
            if self.ikincil_sart.get():
                parcaciklar.append("➕ Herhangi Önlisans")
        else:
            parcaciklar.append("🎓 Lisans")
            if self.ikincil_sart.get():
                parcaciklar.append("➕ Herhangi Lisans")
        return "Aranan: " + " | ".join(parcaciklar)

    def _ayarlara_don(self):
        if self.tarama_aktif:
            if not messagebox.askyesno(
                    "Tarama Devam Ediyor",
                    "Tarama devam ediyor. Ayarlara dönmek istediğinize emin misiniz?\n"
                    "Tarama durdurulacak."
            ):
                return
            self._durdur()
        self._ekran_gecis_animasyonu(self._ekran_kurulum_olustur)

    def tema_uygula(self):
        t = self.tema
        self.root.configure(bg=t["arka"])
        self.ana_container.configure(bg=t["arka"])
        if hasattr(self, "kurulum_ust") and self.kurulum_ust.winfo_exists():
            self._tema_kurulum_uygula(t)
        if hasattr(self, "tarama_ust") and self.tarama_ust.winfo_exists():
            self._tema_tarama_uygula(t)

    def _tema_kurulum_uygula(self, t):
        for w in (self.ekran, self.kurulum_ust,
                  self.kurulum_baslik_frame, self.kurulum_icerik,
                  self.kart_mezuniyet, self.kart_kriter, self.kart_cikti,
                  self.cerceve_mezuniyet, self.cerceve_bolum,
                  self.cerceve_ikincil):
            try:
                w.configure(bg=t["arka"])
            except Exception:
                pass
        try:
            self.lbl_adim1.configure(bg=t["arka"], fg=t["adim_aktif"])
            self.lbl_ok.configure(bg=t["arka"], fg=t["adim_pasif"])
            self.lbl_adim2.configure(bg=t["arka"], fg=t["adim_pasif"])
            self.lbl_kurulum_baslik.configure(bg=t["arka"], fg=t["baslik_metin"])
            self.lbl_kurulum_alt.configure(bg=t["arka"], fg=t["alt_metin"])
        except Exception:
            pass
        for kart in (self.kart_mezuniyet, self.kart_kriter, self.kart_cikti):
            try:
                kart.configure(bg=t["kart_bg"], bd=1, relief="solid",
                               highlightbackground=t["kart_border"],
                               highlightcolor=t["kart_border"],
                               highlightthickness=1)
            except Exception:
                pass
        try:
            self.lbl_kart_mezuniyet.configure(bg=t["kart_bg"], fg=t["info"])
            self.lbl_kart_mezuniyet_alt.configure(bg=t["kart_bg"], fg=t["muted"])
            self.lbl_kart_kriter.configure(bg=t["kart_bg"], fg=t["info"])
            self.lbl_kart_kriter_alt.configure(bg=t["kart_bg"], fg=t["muted"])
            self.lbl_kart_cikti.configure(bg=t["kart_bg"], fg=t["info"])
            self.lbl_kart_cikti_alt.configure(bg=t["kart_bg"], fg=t["muted"])
            self.lbl_bolum.configure(bg=t["kart_bg"], fg=t["info"])
        except Exception:
            pass

        for rb in (self.rd_onlisans_derece, self.rd_lisans_derece,
                   self.rd_excel, self.rd_txt,
                   self.rd_ikincil_evet, self.rd_ikincil_hayir):
            if rb is not None:
                try:
                    rb.configure(
                        bg=t["kart_bg"], fg=t["info"],
                        activebackground=t["kart_bg"],
                        activeforeground=t["info"],
                        selectcolor=t["radio_bg"],
                        bd=0, highlightthickness=0
                    )
                except Exception:
                    pass

        try:
            stil = ttk.Style()
            stil.theme_use("clam")
            stil.configure(
                "TCombobox",
                fieldbackground=t["combo_bg"],
                background=t["combo_bg"],
                foreground=t["combo_fg"],
                arrowcolor=t["combo_arrow"],
                bordercolor=t["kart_border"],
                lightcolor=t["kart_border"],
                darkcolor=t["kart_border"],
                selectbackground=t["combo_bg"],
                selectforeground=t["combo_fg"],
                padding=4
            )
            stil.map(
                "TCombobox",
                fieldbackground=[("readonly", t["combo_bg"])],
                foreground=[("readonly", t["combo_fg"])],
                selectbackground=[("readonly", t["combo_bg"])],
                selectforeground=[("readonly", t["combo_fg"])],
                background=[("active", t["combo_bg"])],
            )
            self.root.option_add("*TCombobox*Listbox.background", t["combo_bg"])
            self.root.option_add("*TCombobox*Listbox.foreground", t["combo_fg"])
            self.root.option_add("*TCombobox*Listbox.selectBackground", t["basari"])
            self.root.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
        except Exception:
            pass

        try:
            self.btn_devam.configure(bg=t["buton_devam"], fg="white",
                                     activebackground=t["buton_devam"],
                                     activeforeground="white",
                                     bd=0, highlightthickness=0)
            self.btn_tema_k.configure(bg=t["buton_tema"], fg="white",
                                      activebackground=t["buton_tema"],
                                      activeforeground="white",
                                      bd=0, highlightthickness=0)
            self.lbl_surum_k.configure(bg=t["arka"], fg=t["alt_metin"])
        except Exception:
            pass

    def _tema_tarama_uygula(self, t):
        try:
            self.tarama_container.configure(bg=t["arka"])
            self.tarama_ust.configure(bg=t["arka"])
            self.lbl_tarama_baslik.configure(bg=t["arka"], fg=t["baslik_metin"])
            self.lbl_kriter_ozet.configure(bg=t["arka"], fg=t["alt_metin"])

            self.btn_tema_t.configure(bg=t["buton_tema"], fg="white",
                                      activebackground=t["buton_tema"],
                                      bd=0, highlightthickness=0)
            self.btn_ayarlar.configure(bg=t["buton_ayar"], fg="white",
                                       activebackground=t["buton_ayar"],
                                       bd=0, highlightthickness=0)

            self.durum_frame.configure(bg=t["arka"], fg=t["label_frame_fg"])
            self.ilan_frame.configure(bg=t["arka"], fg=t["label_frame_fg"])

            for lbl in (self.lbl_incelenen, self.lbl_bot_durum):
                lbl.configure(bg=t["arka"], fg=t["info"])

            if self.lbl_bp is not None:
                self.lbl_bp.configure(bg=t["arka"], fg=t["basari"])
            if self.lbl_ikincil is not None:
                self.lbl_ikincil.configure(bg=t["arka"], fg=t["basari"])

            for b_frame in self.ilan_frame.winfo_children():
                try:
                    b_frame.configure(bg=t["arka"])
                except Exception:
                    pass

            for i, (etiket, deger) in enumerate(zip(self.ilan_etiketleri, self.ilan_degerleri)):
                renk_anahtari = f"bot{i + 1}_renk"
                renk = t.get(renk_anahtari, t["info"])
                etiket.configure(bg=t["arka"], fg=renk)
                deger.configure(bg=t["arka"], fg=renk)

            self.log_container.configure(bg=t["arka"])
            for lf in self.log_frame_listesi:
                try:
                    lf.configure(bg=t["arka"], fg=t["label_frame_fg"])
                except Exception:
                    pass
            for log in self.loglar:
                log.configure(bg=t["log_bg"], fg=t["log_fg"],
                              insertbackground=t["log_fg"])
                log.tag_config("info", foreground=t["info"])
                log.tag_config("success", foreground=t["basari"])
                log.tag_config("warning", foreground=t["uyari"])
                log.tag_config("error", foreground=t["hata"])
                log.tag_config("muted", foreground=t["muted"])

            self.btnf.configure(bg=t["arka"])
            self.btn_baslat.configure(bg=t["buton_yesil"], fg="white",
                                      activebackground=t["buton_yesil"],
                                      bd=0, highlightthickness=0)
            self.btn_durdur.configure(bg=t["buton_kirmizi"], fg="white",
                                      activebackground=t["buton_kirmizi"],
                                      bd=0, highlightthickness=0)
            self.lbl_surum_t.configure(bg=t["arka"], fg=t["alt_metin"])
        except Exception:
            pass

    def _tema_degistir(self):
        if self.tema_adi == "light":
            self.tema = TEMA_DARK
            self.tema_adi = "dark"
        else:
            self.tema = TEMA_LIGHT
            self.tema_adi = "light"

        yeni_buton_metni = "🌙 Dark" if self.tema_adi == "light" else "☀️ Light"
        if hasattr(self, "btn_tema_k") and self.btn_tema_k.winfo_exists():
            self.btn_tema_k.configure(text=yeni_buton_metni)
        if hasattr(self, "btn_tema_t") and self.btn_tema_t.winfo_exists():
            self.btn_tema_t.configure(text=yeni_buton_metni)
        self._ikincil_sart_alani_olustur()
        self.tema_uygula()

    def _log_bot(self, bot_id, mesaj, tip="info"):
        try:
            idx = bot_id - 1
            if 0 <= idx < len(self.loglar):
                self._log_yaz(self.loglar[idx], mesaj, tip)
        except Exception:
            pass

    def _log_yaz(self, log, mesaj, tip):
        log.configure(state="normal")
        log.insert("end", mesaj + "\n", tip)
        log.see("end")
        log.configure(state="disabled")

    def _sayaç_anlik(self, bot_id, incelenen_bot, bp_bot, onlisans_bot, lisans_bot=0):
        try:
            self.root.after(0, self._sayaç_anlik_ui,
                            bot_id, incelenen_bot, bp_bot, onlisans_bot, lisans_bot)
        except Exception:
            pass

    def _sayaç_anlik_ui(self, bot_id, incelenen_bot, bp_bot, onlisans_bot, lisans_bot):
        if not self.botlar:
            return
        toplam_inc = 0
        toplam_bp = 0
        toplam_onl = 0
        toplam_lis = 0
        for b in self.botlar:
            toplam_inc += b.incelenen_sayisi
            toplam_bp += len(b.uygun_ilanlar_bp)
            toplam_onl += len(b.uygun_ilanlar_onlisans)
            toplam_lis += len(b.uygun_ilanlar_lisans)

        self.lbl_incelenen.configure(text=f"İncelenen: {toplam_inc}")
        if self.lbl_bp is not None:
            self.lbl_bp.configure(text=f"{self.secili_bolum.get()}: {toplam_bp}")
        if self.lbl_ikincil is not None:
            derece = self.mezuniyet_derecesi.get()
            if derece == "lisans":
                self.lbl_ikincil.configure(text=f"Lisans: {toplam_lis}")
            else:
                self.lbl_ikincil.configure(text=f"Önlisans: {toplam_onl}")

    def _ilan_guncelle(self, metin):
        try:
            m = re.match(r"Bot\s+(\d+):\s*(.*)", metin)
            if not m:
                return
            bot_id = int(m.group(1))
            ui_metin = m.group(2).strip()
            if 1 <= bot_id <= len(self.ilan_degerleri):
                self.root.after(0, self.ilan_degerleri[bot_id - 1].configure,
                                {"text": ui_metin})
        except Exception:
            pass

    def _bot_durum_guncelle(self, metin):
        try:
            self.root.after(0, self.lbl_bot_durum.configure, {"text": metin})
        except Exception:
            pass

    def _aktif_bot_artir(self, bot_id):
        with self.aktif_bot_lock:
            self.aktif_bot_isimleri.add(bot_id)
            self.aktif_bot_sayisi = len(self.aktif_bot_isimleri)
            return self.aktif_bot_sayisi

    def _aktif_bot_azalt(self, bot_id):
        with self.aktif_bot_lock:
            self.aktif_bot_isimleri.discard(bot_id)
            self.aktif_bot_sayisi = len(self.aktif_bot_isimleri)
            return self.aktif_bot_sayisi

    def _bot_durum_poll(self):
        try:
            if hasattr(self, "lbl_bot_durum") and self.lbl_bot_durum.winfo_exists():
                with self.aktif_bot_lock:
                    aktif = len(self.aktif_bot_isimleri)

                toplam = PARALEL_TARAYICI_SAYISI

                if aktif <= 0:
                    if self.durdurma_istendi:
                        metin = "Botlar: durduruldu"
                    elif self._tarama_hic_basladi:
                        metin = "Botlar: tamamlandı"
                    else:
                        metin = "Botlar: hazır"
                else:
                    metin = f"Botlar: {aktif}/{toplam} çalışıyor"

                self.lbl_bot_durum.configure(text=metin)
        except Exception:
            pass

        try:
            self.root.after(BOT_DURUM_POLL_MS, self._bot_durum_poll)
        except Exception:
            pass

    def _baslat(self):
        self.btn_baslat.configure(state="disabled")
        self.btn_durdur.configure(state="normal")
        self.tarama_aktif = True
        self.durdurma_istendi = False
        self._tarama_hic_basladi = True

        for log in self.loglar:
            log.configure(state="normal")
            log.delete("1.0", "end")
            log.configure(state="disabled")

        for deger in self.ilan_degerleri:
            deger.configure(text="—")

        self.lbl_incelenen.configure(text="İncelenen: 0")
        if self.lbl_bp is not None:
            self.lbl_bp.configure(text=f"{self.secili_bolum.get()}: 0")
        if self.lbl_ikincil is not None:
            derece = self.mezuniyet_derecesi.get()
            self.lbl_ikincil.configure(
                text="Lisans: 0" if derece == "lisans" else "Önlisans: 0"
            )

        self.botlar = []
        self.threadler = []
        self.hazir_bot_sayisi = 0

        with self.aktif_bot_lock:
            self.aktif_bot_isimleri = set()
            self.aktif_bot_sayisi = 0

        derece = self.mezuniyet_derecesi.get()
        ifade_bp = self.secili_bolum.get().strip()

        if derece == "onlisans":
            secili = {
                "bp": True,
                "bp_ifade": ifade_bp,
                "onlisans": self.ikincil_sart.get(),
                "lisans": False,
            }
        else:
            secili = {
                "bp": True,
                "bp_ifade": ifade_bp,
                "lisans": self.ikincil_sart.get(),
                "onlisans": False,
            }

        for i in range(PARALEL_TARAYICI_SAYISI):
            log_cb = (lambda msg, tip, bid=i + 1: self._log_bot(bid, msg, tip))
            bot = KariyerKapisiBot(
                bot_id=i + 1,
                log_cb=log_cb,
                ifade_bp=ifade_bp,
                sayaç_cb=self._sayaç_anlik,
                ilan_cb=self._ilan_guncelle,
                secilen_kriterler=secili,
            )
            self.botlar.append(bot)

        self._botlari_sirali_baslat(0)
        threading.Thread(target=self._bitis_bekle_ve_birlestir, daemon=True).start()

    def _botlari_sirali_baslat(self, index=0):
        if index >= len(self.botlar):
            return

        bot = self.botlar[index]
        th = threading.Thread(
            target=self._botu_calistir,
            args=(bot, index, PARALEL_TARAYICI_SAYISI),
            daemon=True
        )
        self.threadler.append(th)
        th.start()

        if index + 1 < len(self.botlar):
            self.root.after(
                BOT_BASLAMA_ARASI_MS,
                lambda: self._botlari_sirali_baslat(index + 1)
            )

    def _botu_calistir(self, bot, bot_index, toplam_bot):
        self._aktif_bot_artir(bot.bot_id)

        try:
            bot.tarayici_baslat(slot_index=bot_index)
            bot.log("🔗 Siteye gidiliyor...", "info")
            bot.driver.get(HEDEF_URL)
            bot.log("⏳ İlanların yüklenmesini bekliyorum...", "info")
            if not bot._ilanlarin_yuklenmesini_bekle():
                bot.log("⚠️ İlanlar yüklenemedi.", "warning")
                return
            rastgele_bekle(2, 3)
            toplam = len(bot._basvur_butonlarini_bul())
            if toplam == 0:
                bot.log("⚠️ Hiç ilan yok.", "warning")
                return
            pay = toplam // toplam_bot
            kalan = toplam % toplam_bot
            baslangic = bot_index * pay + min(bot_index, kalan)
            bitis = baslangic + pay + (1 if bot_index < kalan else 0)

            self.hazir_bot_sayisi += 1
            bot.taramayi_baslat(baslangic, bitis, toplam)
        except Exception as e:
            bot.log(f"❌ Bot hatası: {str(e)}", "error")
        finally:
            bot.tarayiciyi_kapat()
            bot.log("🔒 Tarayıcı kapatıldı.", "info")
            self._aktif_bot_azalt(bot.bot_id)

    def _bitis_bekle_ve_birlestir(self):
        for th in self.threadler:
            th.join()
        self.root.after(0, self._birlestir_ve_goster)

    def _birlestir_ve_goster(self):
        durduruldu = self.durdurma_istendi

        tum_bp = []
        tum_lisans = []
        tum_onlisans = []
        toplam_incelenen = 0

        derece = self.mezuniyet_derecesi.get()
        ifade_bp = self.secili_bolum.get().strip()

        if derece == "onlisans":
            secili = {
                "bp": True,
                "bp_ifade": ifade_bp,
                "onlisans": self.ikincil_sart.get(),
                "lisans": False,
            }
        else:
            secili = {
                "bp": True,
                "bp_ifade": ifade_bp,
                "lisans": self.ikincil_sart.get(),
                "onlisans": False,
            }

        for bot in self.botlar:
            toplam_incelenen += bot.incelenen_sayisi
            for ilan in bot.uygun_ilanlar_bp:
                if not self._listede_var_mi(tum_bp, ilan):
                    tum_bp.append(ilan)
            for ilan in bot.uygun_ilanlar_lisans:
                if not self._listede_var_mi(tum_lisans, ilan):
                    tum_lisans.append(ilan)
            for ilan in bot.uygun_ilanlar_onlisans:
                if not self._listede_var_mi(tum_onlisans, ilan):
                    tum_onlisans.append(ilan)

        self.lbl_incelenen.configure(text=f"İncelenen: {toplam_incelenen}")
        if self.lbl_bp is not None:
            self.lbl_bp.configure(text=f"{ifade_bp}: {len(tum_bp)}")
        if self.lbl_ikincil is not None:
            if derece == "lisans":
                self.lbl_ikincil.configure(text=f"Lisans: {len(tum_lisans)}")
            else:
                self.lbl_ikincil.configure(text=f"Önlisans: {len(tum_onlisans)}")

        for bid in range(1, len(self.botlar) + 1):
            self._log_bot(bid, "=" * 55, "info")
            if durduruldu:
                self._log_bot(bid, "⏹ TARAMA KULLANICI TARAFINDAN DURDURULDU", "warning")
            else:
                self._log_bot(bid, "📊 TARAMA TAMAMLANDI", "success")
            self._log_bot(bid,
                          f"✅ {ifade_bp}: {len(tum_bp)} | Lisans: {len(tum_lisans)} | Önlisans: {len(tum_onlisans)}",
                          "info")

        toplam = len(tum_bp) + len(tum_lisans) + len(tum_onlisans)
        cikti_tipi = self.cikti_secim.get()

        kaydedilen_dosya = ""
        hata_mesaji = ""
        uygun_bulundu = toplam > 0

        if toplam == 0:
            for bid in range(1, len(self.botlar) + 1):
                self._log_bot(bid, "ℹ️ Uygun ilan bulunamadı, dosya oluşturulmadı.",
                              "warning")
        else:
            try:
                masaustu = masaustu_yolu()
                zaman = datetime.now().strftime("%Y%m%d_%H%M%S")

                if cikti_tipi == "excel":
                    dosya_adi = f"uygun_ilanlar_{zaman}.xlsx"
                    dosya_yolu = os.path.join(masaustu, dosya_adi)
                    basarili, hata = excel_yaz(dosya_yolu, tum_bp, tum_lisans, tum_onlisans, secili)
                    if basarili:
                        kaydedilen_dosya = dosya_yolu
                        for bid in range(1, len(self.botlar) + 1):
                            self._log_bot(bid, f"💾 Excel kaydedildi: {dosya_adi}",
                                          "success")
                    else:
                        hata_mesaji = hata
                        for bid in range(1, len(self.botlar) + 1):
                            self._log_bot(bid, f"❌ Excel kaydedilemedi: {hata}",
                                          "error")
                else:
                    dosya_adi = f"uygun_ilanlar_{zaman}.txt"
                    dosya_yolu = os.path.join(masaustu, dosya_adi)
                    with open(dosya_yolu, "w", encoding="utf-8") as f:
                        f.write("=" * 60 + "\n")
                        f.write(f"{PROGRAM_ADI}\n")
                        f.write(f"Tarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
                        f.write(f"Seçilen Bölüm: {ifade_bp}\n")
                        if durduruldu:
                            f.write("DURUM: Kullanıcı tarafından durduruldu\n")
                        f.write("=" * 60 + "\n\n")

                        if secili["bp"]:
                            f.write("=" * 60 + "\n")
                            f.write(f"[BÖLÜM 1] {ifade_bp.upper()} MEZUNU İLANLAR\n")
                            f.write("=" * 60 + "\n\n")
                            if tum_bp:
                                for i, ilan in enumerate(tum_bp, 1):
                                    f.write(f"{i}. {ilan['baslik']}\n")
                                    f.write(f"   Alt Başlık: {ilan['alt_baslik']}\n")
                                    f.write(f"   Link: {ilan['url']}\n\n")
                            else:
                                f.write("(Bu kriterde uygun ilan bulunamadı)\n\n")

                        if secili.get("lisans", False):
                            f.write("\n" + "=" * 60 + "\n")
                            f.write("[BÖLÜM] HERHANGİ BİR LİSANS BÖLÜMÜNDEN MEZUN OLMAK ŞARTLI İLANLAR\n")
                            f.write("=" * 60 + "\n\n")
                            if tum_lisans:
                                for i, ilan in enumerate(tum_lisans, 1):
                                    f.write(f"{i}. {ilan['baslik']}\n")
                                    f.write(f"   Alt Başlık: {ilan['alt_baslik']}\n")
                                    f.write(f"   Link: {ilan['url']}\n\n")
                            else:
                                f.write("(Bu kriterde uygun ilan bulunamadı)\n\n")

                        if secili.get("onlisans", False):
                            f.write("\n" + "=" * 60 + "\n")
                            f.write("[BÖLÜM] HERHANGİ BİR ÖNLİSANS BÖLÜMÜNDEN MEZUN OLMAK ŞARTLI İLANLAR\n")
                            f.write("=" * 60 + "\n\n")
                            if tum_onlisans:
                                for i, ilan in enumerate(tum_onlisans, 1):
                                    f.write(f"{i}. {ilan['baslik']}\n")
                                    f.write(f"   Alt Başlık: {ilan['alt_baslik']}\n")
                                    f.write(f"   Link: {ilan['url']}\n\n")
                            else:
                                f.write("(Bu kriterde uygun ilan bulunamadı)\n\n")
                    kaydedilen_dosya = dosya_yolu
                    for bid in range(1, len(self.botlar) + 1):
                        self._log_bot(bid, f"💾 TXT kaydedildi: {dosya_adi}", "success")

            except Exception as e:
                hata_mesaji = str(e)
                for bid in range(1, len(self.botlar) + 1):
                    self._log_bot(bid, f"❌ Dosya kaydedilemedi: {str(e)}", "error")

        self.tarama_aktif = False
        self.btn_baslat.configure(state="normal")
        self.btn_durdur.configure(state="disabled")

        self.root.after(300, lambda: self._bilgilendirme_ekrani_goster(
            toplam_incelenen=toplam_incelenen,
            bp_sayisi=len(tum_bp),
            lisans_sayisi=len(tum_lisans),
            onlisans_sayisi=len(tum_onlisans),
            kaydedilen_dosya=kaydedilen_dosya,
            hata_mesaji=hata_mesaji,
            uygun_bulundu=uygun_bulundu,
            ifade_bp=ifade_bp,
            durduruldu=durduruldu,
            derece=derece,
        ))

    def _listede_var_mi(self, liste, ilan):
        anahtar = (normalize(ilan["baslik"]), ilan["url"],
                   normalize(ilan.get("alt_baslik", "")))
        for mevcut in liste:
            if (normalize(mevcut["baslik"]), mevcut["url"],
                normalize(mevcut.get("alt_baslik", ""))) == anahtar:
                return True
        return False

    def _durdur(self):
        self.durdurma_istendi = True
        for bot in self.botlar:
            bot.durdur()
        self.btn_durdur.configure(state="disabled")

    def _bilgilendirme_ekrani_goster(self, toplam_incelenen, bp_sayisi,
                                     lisans_sayisi, onlisans_sayisi,
                                     kaydedilen_dosya, hata_mesaji,
                                     uygun_bulundu, ifade_bp,
                                     durduruldu=False, derece="onlisans"):
        t = self.tema

        try:
            self.root.withdraw()
        except Exception:
            pass

        bilgi = tk.Toplevel(self.root)
        bilgi.title(f"{PROGRAM_ADI}  —  Tarama Sonucu")
        bilgi.resizable(False, False)
        bilgi.configure(bg=t["arka"])
        bilgi.attributes("-topmost", True)
        bilgi.protocol("WM_DELETE_WINDOW", self._tam_cikis)

        pencere_g, pencere_y = 600, 500
        bilgi.update_idletasks()
        eg, ey = bilgi.winfo_screenwidth(), bilgi.winfo_screenheight()
        x = (eg - pencere_g) // 2
        y = (ey - pencere_y) // 2
        bilgi.geometry(f"{pencere_g}x{pencere_y}+{x}+{y}")

        if durduruldu:
            baslik = "⏹  Tarama Durduruldu"
            baslik_renk = t["uyari"]
        elif uygun_bulundu:
            baslik = "🎉  Tarama Başarıyla Tamamlandı"
            baslik_renk = t["baslik_metin"]
        else:
            baslik = "ℹ️  Tarama Tamamlandı"
            baslik_renk = t["baslik_metin"]

        lbl_baslik = tk.Label(
            bilgi, text=baslik,
            font=("Segoe UI", 16, "bold"),
            bg=t["arka"], fg=baslik_renk
        )
        lbl_baslik.pack(pady=(20, 4))

        derece_metni = "Lisans" if derece == "lisans" else "Önlisans"
        alt_metin = f"Seçilen bölüm: {ifade_bp}  ({derece_metni})"
        if durduruldu:
            alt_metin += "  •  İşlem kullanıcı tarafından durduruldu"
        lbl_alt = tk.Label(
            bilgi, text=alt_metin,
            font=("Segoe UI", 9, "italic"),
            bg=t["arka"], fg=t["alt_metin"]
        )
        lbl_alt.pack(pady=(0, 12))

        kart = tk.Frame(bilgi, bg=t["kart_bg"], bd=1, relief="solid",
                        highlightbackground=t["kart_border"], highlightthickness=1)
        kart.pack(fill="x", padx=40, pady=4)

        def satir(etiket, deger, renk=None, bold=False):
            f = tk.Frame(kart, bg=t["kart_bg"])
            f.pack(fill="x", padx=18, pady=5)
            tk.Label(f, text=etiket, font=("Segoe UI", 10),
                     bg=t["kart_bg"], fg=t["info"], anchor="w").pack(side="left")
            tk.Label(f, text=str(deger),
                     font=("Segoe UI", 11, "bold" if bold else "normal"),
                     bg=t["kart_bg"],
                     fg=renk if renk else t["info"], anchor="e").pack(side="right")

        satir("📋 İncelenen ilan:", toplam_incelenen)
        satir(f"📚 {ifade_bp}:", bp_sayisi, renk=t["bot1_renk"], bold=True)

        if derece == "lisans" and self.ikincil_sart.get():
            satir("🎓 Herhangi Lisans:", lisans_sayisi,
                  renk=t["bot4_renk"], bold=True)
        if derece == "onlisans" and self.ikincil_sart.get():
            satir("🎓 Herhangi Önlisans:", onlisans_sayisi,
                  renk=t["bot2_renk"], bold=True)

        if uygun_bulundu and kaydedilen_dosya:
            dosya_adi = os.path.basename(kaydedilen_dosya)
            satir("💾 Kaydedilen dosya:", dosya_adi, renk=t["basari"], bold=True)
            lbl_yol = tk.Label(
                bilgi,
                text=f"Konum: {os.path.dirname(kaydedilen_dosya)}",
                font=("Segoe UI", 8), bg=t["arka"], fg=t["muted"],
                wraplength=520
            )
            lbl_yol.pack(pady=(4, 8))
        elif hata_mesaji:
            lbl_hata = tk.Label(
                bilgi, text=f"⚠️ {hata_mesaji}",
                font=("Segoe UI", 9), bg=t["arka"], fg=t["hata"],
                wraplength=520, justify="center"
            )
            lbl_hata.pack(pady=(4, 8))
        else:
            lbl_yok = tk.Label(
                bilgi, text="Aradığınız kriterlere uygun ilan bulunamadı.\n"
                            "Daha sonra tekrar deneyebilirsiniz.",
                font=("Segoe UI", 9), bg=t["arka"], fg=t["uyari"],
                justify="center"
            )
            lbl_yok.pack(pady=(4, 8))

        btn_kapat = tk.Button(
            bilgi, text="✔  Tamam, Kapat",
            font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2",
            padx=26, pady=9, bd=0, highlightthickness=0,
            bg=t["buton_yesil"], fg="white",
            activebackground=t["buton_yesil"], activeforeground="white",
            command=self._tam_cikis
        )
        btn_kapat.pack(pady=(12, 4))

        lbl_surum = tk.Label(bilgi, text=f"Sürüm: {SURUM}",
                             font=("Segoe UI", 7), bg=t["arka"], fg=t["alt_metin"])
        lbl_surum.pack(side="bottom", pady=6)

        bilgi.update_idletasks()
        bilgi.lift()
        bilgi.focus_force()

    def _tam_cikis(self):
        try:
            for bot in self.botlar:
                try:
                    bot.durdur()
                    bot.tarayiciyi_kapat()
                except Exception:
                    pass
        finally:
            try:
                self.root.destroy()
            except Exception:
                pass
            sys.exit(0)

    def calistir(self):
        self.root.mainloop()


# ------------------------------------------------------------
if __name__ == "__main__":
    arayuz = BotArayuz()
    arayuz.calistir()