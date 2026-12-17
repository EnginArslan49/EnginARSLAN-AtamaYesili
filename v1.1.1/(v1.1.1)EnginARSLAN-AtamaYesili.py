import os
import sys
from selenium.webdriver.chrome.service import Service
import time
import random
import threading
import re
import queue
import webbrowser
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
)

# ------------------------------------------------------------
# SABİTLER
# ------------------------------------------------------------
SURUM = "v1.1.1"
PROGRAM_ADI = "Engin ARSLAN ile Atama Yeşili"
HEDEF_URL = "https://kariyerkapisi.gov.tr/isealim"

MIN_BEKLEME = 1.2
MAX_BEKLEME = 2.2
ILAN_YUKLEME_BEKLEME = 25
PARALEL_TARAYICI_SAYISI = 4

PENCERE_G = 1360
PENCERE_Y = 820

SOSYAL_MEDYA = {
    "GitHub": ("🐙", "GitHub", "https://github.com/EnginArslan49?tab=repositories"),
    "Instagram": ("📸", "Instagram", "https://www.instagram.com/49engn04"),
    "YouTube": ("▶️", "YouTube", "https://www.youtube.com/@ramkafe"),
}

# ------------------------------------------------------------
# TEMALAR
# ------------------------------------------------------------
TEMA_DARK = {
    "bg": "#121212", "panel_bg": "#181818", "card_bg": "#1e1e1e",
    "card_border": "#2a2a2a", "text": "#e0e0e0", "text_muted": "#888888",
    "accent": "#4caf50", "accent_hover": "#43a047",
    "danger": "#e53935", "danger_hover": "#c62828",
    "warning": "#ffb74d", "info": "#64b5f6",
    "purple": "#ba68c8", "pink": "#f06292",
    "input_bg": "#252525", "input_border": "#333333",
    "table_bg": "#1e1e1e", "table_header": "#252525",
    "bot1": "#2196f3", "bot2": "#e91e63",
    "bot3": "#ff9800", "bot4": "#9c27b0",
    "log_bg": "#141414", "log_fg": "#cccccc",
    "success": "#66bb6a", "error": "#ef5350",
    "theme_btn_bg": "#252525", "theme_btn_fg": "#e0e0e0",
    "theme_btn_border": "#3a3a3a", "theme_btn_active": "#2e7d32",
    "sosyal_bg": "#252525", "sosyal_hover": "#2f2f2f",
    "sosyal_fg": "#e0e0e0",
    "kilavuz_bg": "#1e1e1e", "kilavuz_border": "#2e7d32",
    "kilavuz_baslik": "#7cd492",
    "kilavuz_madde_bg": "#252525",
}

TEMA_LIGHT = {
    "bg": "#f4f6f8", "panel_bg": "#ffffff", "card_bg": "#ffffff",
    "card_border": "#dce1e5", "text": "#1a202c", "text_muted": "#718096",
    "accent": "#2e7d32", "accent_hover": "#1b5e20",
    "danger": "#d32f2f", "danger_hover": "#b71c1c",
    "warning": "#f57c00", "info": "#1565c0",
    "purple": "#6a1b9a", "pink": "#c2185b",
    "input_bg": "#ffffff", "input_border": "#cbd5e0",
    "table_bg": "#ffffff", "table_header": "#edf2f7",
    "bot1": "#1976d2", "bot2": "#c2185b",
    "bot3": "#ef6c00", "bot4": "#6a1b9a",
    "log_bg": "#ffffff", "log_fg": "#2d3748",
    "success": "#2e7d32", "error": "#c62828",
    "theme_btn_bg": "#ffffff", "theme_btn_fg": "#1a202c",
    "theme_btn_border": "#cbd5e0", "theme_btn_active": "#2e7d32",
    "sosyal_bg": "#f7fafc", "sosyal_hover": "#edf2f7",
    "sosyal_fg": "#1a202c",
    "kilavuz_bg": "#ffffff", "kilavuz_border": "#2e7d32",
    "kilavuz_baslik": "#1b5e20",
    "kilavuz_madde_bg": "#f7fafc",
}

# ------------------------------------------------------------
# BÖLÜM LİSTELERİ
# ------------------------------------------------------------
ORTAOGRETIM_BOLUMLERI = [
    "Bilişim Teknolojileri", "Adalet", "Aşçılık", "Çocuk Gelişimi ve Eğitimi",
    "Elektrik-Elektronik Teknolojisi", "Gıda Teknolojisi", "Hasta Bakımı",
    "İnşaat Teknolojisi", "Makine Teknolojisi", "Muhasebe ve Finansman",
    "Sağlık Hizmetleri", "Spor", "Tekstil Teknolojisi", "Yiyecek İçecek Hizmetleri",
]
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
VARSAYILAN_ORTAOGRETIM_BOLUM = "Muhasebe ve Finansman"
VARSAYILAN_LISANS_BOLUM = "Psikolojik Danışmanlık ve Rehberlik"

IFADE_ORTAOGRETIM = ["herhangi bir ortaöğretim", "ortaöğretim bölümlerinden",
                     "ortaöğretim programlarından", "ortaöğretim kurumlarından"]
IFADE_ONLISANS = ["herhangi bir önlisans", "önlisans bölümlerinden",
                  "önlisans programlarından"]
IFADE_LISANS = ["herhangi bir lisans", "lisans bölümlerinden",
                "lisans programlarından"]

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

def sosyal_ac(url):
    webbrowser.open_new_tab(url)

# ------------------------------------------------------------
# EXCEL / TXT YAZICI
# ------------------------------------------------------------
def excel_yaz(dosya_yolu, bp_liste, lisans_liste, onlisans_liste,
              secili_kriterler, ortaogretim_liste=None):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment
        if ortaogretim_liste is None:
            ortaogretim_liste = []
        wb = Workbook()
        sheet_eklendi = False

        def sayfa_ekle(baslik_metni, liste, renk, anahtar):
            nonlocal sheet_eklendi
            if not secili_kriterler.get(anahtar, False):
                return
            ws = wb.active if not sheet_eklendi else wb.create_sheet()
            ws.title = re.sub(r"[\[\]:*?/\\]", "", baslik_metni)[:31].strip() or "Sayfa"
            ws.append(["#", "İlan Adı", "Alt Başlık", "Link"])
            for c in ws[1]:
                c.font = Font(bold=True, color="FFFFFF")
                c.fill = PatternFill("solid", fgColor=renk)
                c.alignment = Alignment(horizontal="center")
            if liste:
                for i, ilan in enumerate(liste, 1):
                    ws.append([i, ilan["baslik"], ilan["alt_baslik"], ilan["url"]])
            else:
                ws.append(["-", "Bu kriterde uygun ilan bulunamadı", "", ""])
            ws.column_dimensions["A"].width = 5
            ws.column_dimensions["B"].width = 50
            ws.column_dimensions["C"].width = 40
            ws.column_dimensions["D"].width = 60
            sheet_eklendi = True

        sayfa_ekle(secili_kriterler.get("bp_ifade", "Secili_Bolum"), bp_liste, "2E7D32", "bp")
        sayfa_ekle("Herhangi Lisans", lisans_liste, "6A1B9A", "lisans")
        sayfa_ekle("Herhangi Onlisans", onlisans_liste, "C2185B", "onlisans")
        sayfa_ekle("Herhangi Ortaogretim", ortaogretim_liste, "EF6C00", "ortaogretim")
        if not sheet_eklendi:
            wb.active.title = "Sonuc Yok"
            wb.active.append(["Uygun ilan bulunamadı."])
        wb.save(dosya_yolu)
        return True, ""
    except ImportError:
        return False, "openpyxl kurulu değil. 'pip install openpyxl'"
    except Exception as e:
        return False, str(e)

def txt_yaz(dosya_yolu, bp_liste, lisans_liste, onlisans_liste,
            secili_kriterler, ortaogretim_liste=None, durduruldu=False):
    try:
        if ortaogretim_liste is None:
            ortaogretim_liste = []
        ifade_bp = secili_kriterler.get("bp_ifade", "Seçili Bölüm")
        with open(dosya_yolu, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write(f"{PROGRAM_ADI} ({SURUM})\n")
            f.write(f"Tarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
            f.write(f"Seçilen Bölüm: {ifade_bp}\n")
            if durduruldu:
                f.write("DURUM: Kullanıcı tarafından durduruldu\n")
            f.write("=" * 60 + "\n\n")
            bolumler = [
                ("bp", f"{ifade_bp.upper()} MEZUNU İLANLAR", bp_liste),
                ("lisans", "HERHANGİ BİR LİSANS BÖLÜMÜNDEN MEZUN OLMAK ŞARTLI İLANLAR", lisans_liste),
                ("onlisans", "HERHANGİ BİR ÖNLİSANS BÖLÜMÜNDEN MEZUN OLMAK ŞARTLI İLANLAR", onlisans_liste),
                ("ortaogretim", "HERHANGİ BİR ORTAÖĞRETİM BÖLÜMÜNDEN MEZUN OLMAK ŞARTLI İLANLAR", ortaogretim_liste),
            ]
            for anahtar, baslik, liste in bolumler:
                if not secili_kriterler.get(anahtar, False):
                    continue
                f.write("=" * 60 + "\n")
                f.write(f"[{baslik}]\n")
                f.write("=" * 60 + "\n\n")
                if liste:
                    for i, ilan in enumerate(liste, 1):
                        f.write(f"{i}. {ilan['baslik']}\n")
                        f.write(f"   Alt Başlık: {ilan['alt_baslik']}\n")
                        f.write(f"   Link: {ilan['url']}\n\n")
                else:
                    f.write("(Bu kriterde uygun ilan bulunamadı)\n\n")
        return True, ""
    except Exception as e:
        return False, str(e)

# ------------------------------------------------------------
# BOT SINIFI
# ------------------------------------------------------------
class KariyerKapisiBot:
    def __init__(self, bot_id, log_cb, ilan_cb, sayaç_cb, ifade_bp, secilen_kriterler):
        self.bot_id = bot_id
        self.driver = None
        self.log = log_cb
        self.ilan_cb = ilan_cb
        self.sayaç_cb = sayaç_cb
        self.ifade_bp = ifade_bp
        self.secilen_kriterler = secilen_kriterler
        self.durduruldu = False
        self.incelenen_sayisi = 0
        self.uygun_ilanlar_bp = []
        self.uygun_ilanlar_onlisans = []
        self.uygun_ilanlar_lisans = []
        self.uygun_ilanlar_ortaogretim = []
        self._driver_lock = threading.Lock()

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
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")

        ekran_w, ekran_h = self._ekran_boyutu()
        satir = slot_index // 2
        sutun = slot_index % 2
        yarim_w = ekran_w // 2
        yarim_h = (ekran_h - 80) // 2
        x = sutun * yarim_w
        y = satir * yarim_h
        options.add_argument(f"--window-position={x},{y}")
        options.add_argument(f"--window-size={yarim_w},{yarim_h}")

        if getattr(sys, 'frozen', False):
            # Paketlenmiş exe çalışıyorsa geçici dizini kullan
            base_path = sys._MEIPASS
        else:
            # Normal python ile çalışıyorsa script dizinini kullan
            base_path = os.path.dirname(os.path.abspath(__file__))

        chromedriver_path = os.path.join(base_path, "chromedriver.exe")
        service = Service(executable_path=chromedriver_path)

        with self._driver_lock:
            self.driver = webdriver.Chrome(options=options)
            self.driver.execute_script(
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
            )
        self.log(f"✅ Chrome hazır (Slot {slot_index + 1}).", "success")
        return self.driver

    @staticmethod
    def _ekran_boyutu():
        try:
            import ctypes
            return ctypes.windll.user32.GetSystemMetrics(0), ctypes.windll.user32.GetSystemMetrics(1)
        except Exception:
            return 1920, 1080

    def taramayi_baslat(self, baslangic_idx, bitis_idx, toplam):
        self.log(
            f"📋 Toplam {toplam} ilan. Bu bot {baslangic_idx + 1}-{min(bitis_idx, toplam)} arasını tarayacak.",
            "info",
        )
        for idx in range(baslangic_idx, min(bitis_idx, toplam)):
            if self.durduruldu:
                break
            try:
                with self._driver_lock:
                    guncel_butonlar = self._basvur_butonlarini_bul()
                if idx >= len(guncel_butonlar):
                    break
                buton = guncel_butonlar[idx]
                ilan_adi = self._kart_ilan_adini_bul(buton, idx + 1)
                self.ilan_cb(self.bot_id, ilan_adi)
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
                with self._driver_lock:
                    pnl = self.driver.find_element(By.ID, "pnlIlanlar")
                    butonlar = pnl.find_elements(
                        By.XPATH,
                        ".//a[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')] | "
                        ".//button[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')]",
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
                ".//button[contains(translate(., 'BAŞVUR', 'başvur'), 'başvur')]",
            )
        except Exception:
            return []

    def _kart_ilan_adini_bul(self, buton, sira):
        try:
            kart = buton.find_element(By.XPATH, "./ancestor::div[contains(@class,'row')][1]")
            metin = kart.text.strip()
            if metin:
                satirlar = [s.strip() for s in metin.split("\n") if s.strip()]
                atlanacak = {"başvur", "başvuru", "detay", "detaylar", "i̇ncele", "incele"}
                adaylar = [s for s in satirlar if normalize(s) not in atlanacak and len(s) > 3]
                if adaylar:
                    return " - ".join(adaylar[:2])[:150]
        except Exception:
            pass
        return f"İlan {sira}"

    def _detaya_git_ve_tara(self, buton, ilan_adi, global_sira):
        with self._driver_lock:
            ana_pencere = self.driver.current_window_handle
        yeni_pencere = False
        try:
            try:
                with self._driver_lock:
                    buton.click()
            except ElementClickInterceptedException:
                with self._driver_lock:
                    self.driver.execute_script("arguments[0].click();", buton)
            rastgele_bekle(1.5, 2.5)
            with self._driver_lock:
                if len(self.driver.window_handles) > 1:
                    self.driver.switch_to.window(self.driver.window_handles[-1])
                    yeni_pencere = True
            rastgele_bekle(2, 3)

            bp_bulunan, onlisans_bulunan, lisans_bulunan, ortaogretim_bulunan = [], [], [], []
            self._sayfadaki_accordionlari_tara(
                ilan_adi, bp_bulunan, onlisans_bulunan,
                lisans_bulunan, ortaogretim_bulunan,
            )

            self.incelenen_sayisi += 1
            self.sayaç_cb(
                self.bot_id, self.incelenen_sayisi,
                len(self.uygun_ilanlar_bp), len(self.uygun_ilanlar_onlisans),
                len(self.uygun_ilanlar_lisans), len(self.uygun_ilanlar_ortaogretim),
            )

            with self._driver_lock:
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
            if self.secilen_kriterler.get("ortaogretim", False):
                for alt_baslik, _ in ortaogretim_bulunan:
                    self._listeye_ekle(self.uygun_ilanlar_ortaogretim, ilan_adi, detay_url, alt_baslik)
                    self.log(f"   ✅ ORTAÖĞRETİM: {alt_baslik[:60]}", "success")

            if not any([bp_bulunan, onlisans_bulunan, lisans_bulunan, ortaogretim_bulunan]):
                self.log("   ❌ Uygun değil.", "muted")
        except Exception as e:
            self.log(f"⚠️ Detay hatası: {str(e)}", "warning")
        finally:
            try:
                with self._driver_lock:
                    if yeni_pencere and len(self.driver.window_handles) > 1:
                        self.driver.close()
                    self.driver.switch_to.window(ana_pencere)
                    if not yeni_pencere:
                        self.driver.back()
                rastgele_bekle(1.5, 2.5)
            except Exception:
                pass

    def _sayfadaki_accordionlari_tara(self, ana_ilan_adi, bp_liste, onlisans_liste,
                                      lisans_liste, ortaogretim_liste):
        ifade_bp_norm = normalize(self.ifade_bp)

        # Sadece kullanıcının seçtiği kriterler taranır (sızıntı önleme)
        bp_secili = self.secilen_kriterler.get("bp", False)
        onlisans_secili = self.secilen_kriterler.get("onlisans", False)
        lisans_secili = self.secilen_kriterler.get("lisans", False)
        ortaogretim_secili = self.secilen_kriterler.get("ortaogretim", False)

        try:
            with self._driver_lock:
                butonlar = self.driver.find_elements(
                    By.XPATH,
                    "//button[@data-bs-toggle='collapse' or @data-toggle='collapse']",
                )
        except Exception:
            butonlar = []

        if not butonlar:
            try:
                with self._driver_lock:
                    metin = self.driver.find_element(By.TAG_NAME, "body").text
                    url = self.driver.current_url
                n = normalize(metin)
                if bp_secili and ifade_bp_norm in n:
                    bp_liste.append((ana_ilan_adi, url))
                if onlisans_secili and any(v in n for v in IFADE_ONLISANS):
                    onlisans_liste.append((ana_ilan_adi, url))
                if lisans_secili and any(v in n for v in IFADE_LISANS):
                    lisans_liste.append((ana_ilan_adi, url))
                if ortaogretim_secili and any(v in n for v in IFADE_ORTAOGRETIM):
                    ortaogretim_liste.append((ana_ilan_adi, url))
            except Exception:
                pass
            return

        for idx, buton in enumerate(butonlar):
            if self.durduruldu:
                break
            try:
                alt_baslik = self._accordion_basligini_oku(buton) or f"Alt {idx + 1}"
                self.ilan_cb(self.bot_id, f"{ana_ilan_adi} → {alt_baslik}")
                with self._driver_lock:
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block:'center', behavior:'smooth'});",
                        buton,
                    )
                time.sleep(0.4)
                self._accordion_ac(buton)
                time.sleep(0.35)
                icerik_norm = normalize(self._accordion_icerigini_oku(buton))
                with self._driver_lock:
                    url = self.driver.current_url

                bp = bp_secili and ifade_bp_norm in icerik_norm
                onl = onlisans_secili and any(v in icerik_norm for v in IFADE_ONLISANS)
                lis = lisans_secili and any(v in icerik_norm for v in IFADE_LISANS)
                ort = ortaogretim_secili and any(v in icerik_norm for v in IFADE_ORTAOGRETIM)

                if bp:
                    bp_liste.append((alt_baslik, url))
                    self.log(f"   ✅ {self.ifade_bp}: {alt_baslik[:50]}", "success")
                if onl:
                    onlisans_liste.append((alt_baslik, url))
                    self.log(f"   ✅ Önlisans: {alt_baslik[:50]}", "success")
                if lis:
                    lisans_liste.append((alt_baslik, url))
                    self.log(f"   ✅ Lisans: {alt_baslik[:50]}", "success")
                if ort:
                    ortaogretim_liste.append((alt_baslik, url))
                    self.log(f"   ✅ Ortaöğretim: {alt_baslik[:50]}", "success")
                if not bp and not onl and not lis and not ort:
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
                with self._driver_lock:
                    try:
                        icerik_div = self.driver.find_element(By.ID, hedef_id)
                        if "show" in (icerik_div.get_attribute("class") or "").split():
                            return True
                    except Exception:
                        pass
            try:
                with self._driver_lock:
                    buton.click()
            except Exception:
                with self._driver_lock:
                    self.driver.execute_script("arguments[0].click();", buton)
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
                with self._driver_lock:
                    icerik_div = self.driver.find_element(By.ID, hedef_id)
                    parcalar.append(icerik_div.text or "")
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
        with self._driver_lock:
            try:
                if self.driver:
                    self.driver.quit()
                    self.driver = None
            except Exception:
                pass

# ------------------------------------------------------------
# ARAYÜZ
# ------------------------------------------------------------
class BotDashboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(f"{PROGRAM_ADI} - {SURUM}")
        self.root.attributes("-topmost", True)

        # VARSAYILAN: LIGHT TEMA
        self.tema_adi = "light"
        self.tema = TEMA_LIGHT

        self.botlar = []
        self.threadler = []
        self.tarama_aktif = False
        self.durdurma_istendi = False
        self.toplam_incelenen = 0
        self.toplam_bp = 0
        self.toplam_onlisans = 0
        self.toplam_lisans = 0
        self.toplam_ortaogretim = 0

        self.ui_queue = queue.Queue()
        self.root.after(100, self._process_ui_queue)

        self.derece_var = tk.StringVar(value="onlisans")
        self.bolum_var = tk.StringVar(value=VARSAYILAN_ONLISANS_BOLUM)
        self.cb_secilen = tk.BooleanVar(value=True)
        self.cb_ortaogretim = tk.BooleanVar(value=False)
        self.cb_onlisans = tk.BooleanVar(value=True)
        self.cb_lisans = tk.BooleanVar(value=False)

        self._stil_kur()
        self._arayuz_olustur()
        self._derece_degisti(ilk=True)
        self._tema_uygula()

        # === Pencereyi ekranda tam ortala ===
        self.root.update_idletasks()
        self._pencereyi_ortala()
        self.root.after(60, self._pencereyi_ortala)

        # === Bot kartlarındaki uzun ilan metinlerinin pencere genişliğine göre sarmasını sağla ===
        self.root.bind("<Configure>", self._on_root_configure, add="+")
        self.root.after(120, self._bot_wrap_guncelle)

        self.root.protocol("WM_DELETE_WINDOW", self._guvenli_kapat)

    def _pencereyi_ortala(self):
        """Pencereyi ekranın tam ortasına (dikey + yatay) yerleştir."""
        try:
            self.root.update_idletasks()
            ekran_g = self.root.winfo_screenwidth()
            ekran_y = self.root.winfo_screenheight()
            pencere_g = min(PENCERE_G, ekran_g - 40)
            pencere_y = min(PENCERE_Y, ekran_y - 80)
            x = max(0, (ekran_g - pencere_g) // 2)
            y = max(0, (ekran_y - pencere_y) // 2)
            self.root.geometry(f"{pencere_g}x{pencere_y}+{x}+{y}")
            self.root.minsize(1100, 700)
        except Exception:
            pass

    def _on_root_configure(self, event=None):
        """Pencere yeniden boyutlandığında bot kartlarının satır kaydırmasını güncelle."""
        if event is not None and getattr(event, "widget", None) is not self.root:
            return
        self._bot_wrap_guncelle()

    def _bot_wrap_guncelle(self, event=None):
        """Bot kartlarındaki uzun ilan metinlerinin pencere genişliğine göre sarmasını sağla."""
        try:
            if not hasattr(self, "bot_frame") or not self.bot_frame.winfo_exists():
                return
            w = self.bot_frame.winfo_width()
            if w <= 1:
                w = PENCERE_G - 380
            col_w = max(240, (w - 30) // 2)
            wrap = max(220, col_w - 44)
            for v in self.bot_kartlari.values():
                v["ilan"].configure(wraplength=wrap)
        except Exception:
            pass

    def _stil_kur(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

    # ------------------------------------------------------------
    # ARAYÜZ OLUŞTURMA
    # ------------------------------------------------------------
    def _arayuz_olustur(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

        # ================= SOL PANEL =================
        self.sol_panel = tk.Frame(self.main_frame, width=340)
        self.sol_panel.pack(side="left", fill="y", padx=(10, 5), pady=10)
        self.sol_panel.pack_propagate(False)

        self.lbl_kriter_baslik = tk.Label(
            self.sol_panel, text="TARAMA KRİTERLERİ",
            font=("Segoe UI", 10, "bold"), anchor="w"
        )
        self.lbl_kriter_baslik.pack(fill="x", padx=15, pady=(15, 10))

        self.derece_frame = tk.Frame(self.sol_panel)
        self.derece_frame.pack(fill="x", padx=15, pady=5)
        self.derece_rb = {}
        for metin, deger in [("ORTAÖĞRETİM", "ortaogretim"),
                             ("ÖNLİSANS", "onlisans"),
                             ("LİSANS", "lisans")]:
            rb = tk.Radiobutton(
                self.derece_frame, text=metin, variable=self.derece_var,
                value=deger, indicatoron=False, font=("Segoe UI", 8, "bold"),
                relief="flat", command=lambda d=deger: self._derece_degisti(d)
            )
            rb.pack(side="left", fill="x", expand=True, padx=1, ipady=5)
            self.derece_rb[deger] = rb

        self.lbl_bolum = tk.Label(
            self.sol_panel, text="Aranacak Bölüm Seçimi",
            font=("Segoe UI", 9), anchor="w"
        )
        self.lbl_bolum.pack(fill="x", padx=15, pady=(15, 2))
        self.cmb_bolum = ttk.Combobox(
            self.sol_panel, textvariable=self.bolum_var,
            state="readonly", font=("Segoe UI", 10)
        )
        self.cmb_bolum.pack(fill="x", padx=15, pady=5)

        self.kriter_cb_frame = tk.Frame(self.sol_panel)
        self.kriter_cb_frame.pack(fill="x", padx=15, pady=10)

        self.cb_bp = tk.Checkbutton(
            self.kriter_cb_frame, text="Seçilen Bölüm İlanları",
            variable=self.cb_secilen, font=("Segoe UI", 9),
            anchor="w", justify="left"
        )
        self.cb_ort = tk.Checkbutton(
            self.kriter_cb_frame, text="Herhangi Bir Ortaöğretim İlanları",
            variable=self.cb_ortaogretim, font=("Segoe UI", 9), anchor="w"
        )
        self.cb_onl = tk.Checkbutton(
            self.kriter_cb_frame, text="Herhangi Bir Önlisans İlanları",
            variable=self.cb_onlisans, font=("Segoe UI", 9), anchor="w"
        )
        self.cb_lis = tk.Checkbutton(
            self.kriter_cb_frame, text="Herhangi Bir Lisans İlanları",
            variable=self.cb_lisans, font=("Segoe UI", 9), anchor="w"
        )

        self.btn_baslat = tk.Button(
            self.sol_panel, text="▶ TARAMAYI BAŞLAT",
            font=("Segoe UI", 11, "bold"), relief="flat",
            command=self._baslat
        )
        self.btn_baslat.pack(fill="x", padx=15, pady=(25, 8), ipady=8)

        self.btn_durdur = tk.Button(
            self.sol_panel, text="⏹ TARAMAYI DURDUR",
            font=("Segoe UI", 11, "bold"), relief="flat",
            command=self._durdur
        )

        # Sosyal medya - SOL MENÜ
        self.sosyal_frame = tk.Frame(self.sol_panel)
        self.sosyal_frame.pack(side="bottom", fill="x", padx=15, pady=(0, 15))
        self.lbl_sosyal_baslik = tk.Label(
            self.sosyal_frame, text="🔗 SOSYAL MEDYA",
            font=("Segoe UI", 8, "bold"), anchor="w"
        )
        self.lbl_sosyal_baslik.pack(fill="x", pady=(0, 6))

        self.sosyal_kartlar = []
        for anahtar, (ikon, etiket, url) in SOSYAL_MEDYA.items():
            kart = tk.Frame(self.sosyal_frame, bd=0, highlightthickness=1)
            kart.pack(fill="x", pady=3)
            btn = tk.Button(
                kart,
                text=f"  {ikon}   {etiket}",
                font=("Segoe UI", 9, "bold"),
                relief="flat", cursor="hand2", bd=0,
                anchor="w", padx=10, pady=6,
                command=lambda u=url: sosyal_ac(u)
            )
            btn.pack(fill="x")
            btn.bind("<Enter>", lambda e, b=btn: self._sosyal_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self._sosyal_hover(b, False))
            self.sosyal_kartlar.append({"frame": kart, "btn": btn})

        # ================= SAĞ PANEL =================
        self.sag_panel = tk.Frame(self.main_frame)
        self.sag_panel.pack(side="left", fill="both", expand=True, padx=(5, 10), pady=10)

        # Header
        self.header_frame = tk.Frame(self.sag_panel)
        self.header_frame.pack(fill="x", pady=(0, 15))

        self.lbl_logo = tk.Label(
            self.header_frame, text=f"🌿 {PROGRAM_ADI}",
            font=("Segoe UI", 14, "bold")
        )
        self.lbl_logo.pack(side="left")

        self.lbl_alt = tk.Label(
            self.header_frame, text=f"  {SURUM}",
            font=("Segoe UI", 9)
        )
        self.lbl_alt.pack(side="left")

        self.lbl_url = tk.Label(
            self.header_frame, text=f"🟢 Hedef URL: {HEDEF_URL}",
            font=("Segoe UI", 9)
        )
        self.lbl_url.pack(side="left", padx=20)

        self.lbl_aktif_bot = tk.Label(
            self.header_frame, text="● Hazır",
            font=("Segoe UI", 9, "bold")
        )
        self.lbl_aktif_bot.pack(side="right", padx=15)

        self.theme_container = tk.Frame(self.header_frame, bd=0, highlightthickness=1)
        self.theme_container.pack(side="right", padx=5)
        self.btn_tema = tk.Button(
            self.theme_container, text="☀️  Light",
            font=("Segoe UI", 9, "bold"),
            relief="flat", cursor="hand2", bd=0,
            padx=12, pady=5,
            command=self._tema_degistir
        )
        self.btn_tema.pack()
        self.btn_tema.bind("<Enter>", lambda e: self._tema_hover(True))
        self.btn_tema.bind("<Leave>", lambda e: self._tema_hover(False))

        # ============ İSTATİSTİK KARTLARI ============
        self.stats_frame = tk.Frame(self.sag_panel)
        self.stats_frame.pack(fill="x", pady=(0, 15))
        for i in range(5):
            self.stats_frame.grid_columnconfigure(i, weight=1)

        self.stat_kartlari = {}
        stat_bilgileri = [
            ("incelenen", "İNCELENEN İLANLAR", "0 / 0"),
            ("bp", "BÖLÜM EŞLEŞMESİ", "0 İlan"),
            ("onlisans", "HERHANGİ ÖNLİSANS", "0 İlan"),
            ("lisans", "HERHANGİ LİSANS", "0 İlan"),
            ("ortaogretim", "HERHANGİ ORTAÖĞRETİM", "0 İlan"),
        ]
        for i, (anahtar, baslik, deger) in enumerate(stat_bilgileri):
            kart = tk.Frame(self.stats_frame, bg=self.tema["card_bg"],
                            highlightbackground=self.tema["card_border"],
                            highlightthickness=1)
            kart.grid(row=0, column=i, sticky="nsew", padx=4)
            lbl_baslik = tk.Label(kart, text=baslik, font=("Segoe UI", 7, "bold"),
                                  bg=self.tema["card_bg"], fg=self.tema["text_muted"])
            lbl_baslik.pack(anchor="w", padx=12, pady=(10, 2))
            lbl_deger = tk.Label(kart, text=deger, font=("Segoe UI", 15, "bold"),
                                 bg=self.tema["card_bg"], fg=self.tema["text"])
            lbl_deger.pack(anchor="w", padx=12, pady=(0, 8))
            self.stat_kartlari[anahtar] = {
                "frame": kart, "baslik": lbl_baslik, "deger": lbl_deger
            }

        # ============ KULLANIM KILAVUZU ============
        self.kilavuz_frame = tk.Frame(self.sag_panel, bg=self.tema["kilavuz_bg"],
                                      highlightbackground=self.tema["kilavuz_border"],
                                      highlightthickness=2)
        self.kilavuz_frame.pack(fill="both", expand=True, pady=(0, 15))

        self.lbl_kilavuz_baslik = tk.Label(
            self.kilavuz_frame, text="📖  KULLANIM KILAVUZU",
            font=("Segoe UI", 13, "bold"),
            bg=self.tema["kilavuz_bg"], fg=self.tema["kilavuz_baslik"]
        )
        self.lbl_kilavuz_baslik.pack(anchor="w", padx=25, pady=(20, 6))

        self.lbl_kilavuz_alt = tk.Label(
            self.kilavuz_frame,
            text="Başlamadan önce kısa bir hatırlatma:",
            font=("Segoe UI", 9, "italic"),
            bg=self.tema["kilavuz_bg"], fg=self.tema["text_muted"]
        )
        self.lbl_kilavuz_alt.pack(anchor="w", padx=25, pady=(0, 15))

        kilavuz_maddeler = [
            ("Mezuniyet Derecesi",
             "Soldaki panelden mezuniyet durumunuzu (Ortaöğretim / Önlisans / Lisans) seçin."),
            ("Bölüm Seçimi",
             "Açılır listeden kendi bölümünüzü seçin. Bölüm listesi seçtiğiniz dereceye göre otomatik güncellenir."),
            ("Arama Kriterleri",
             "Seçtiğiniz bölüm için en az bir kriter kutucuğunu işaretleyin. Herhangi bir derece şartlı ilanları da taramaya dahil edebilirsiniz."),
            ("Taramayı Başlat",
             "▶ TARAMAYI BAŞLAT butonuna bastığınızda 4 paralel bot devreye girer ve bu kılavuz ekranı gizlenir."),
            ("İzleme",
             "Tarama sırasında bot durumlarını ve canlı işlem günlüklerini takip edebilirsiniz."),
            ("Durdurma",
             "İstediğiniz an ⏹ TARAMAYI DURDUR butonuyla işlemi güvenli şekilde sonlandırabilirsiniz."),
            ("Raporlama",
             "Tarama bittiğinde tüm tarayıcılar kapatılır, bildirim gösterilir ve Excel/TXT raporu oluşturabileceğiniz sonuç ekranı açılır."),
        ]

        # Kılavuz maddelerini sakla (tema güncellemesi için)
        self.kilavuz_satirlari = []
        for baslik, aciklama in kilavuz_maddeler:
            satir = tk.Frame(self.kilavuz_frame, bg=self.tema["kilavuz_madde_bg"])
            satir.pack(fill="x", padx=25, pady=4)
            lbl_ok = tk.Label(satir, text="»", font=("Segoe UI", 16, "bold"),
                              bg=self.tema["kilavuz_madde_bg"], fg=self.tema["accent"])
            lbl_ok.pack(side="left", padx=(12, 10), pady=8)
            icerik_frame = tk.Frame(satir, bg=self.tema["kilavuz_madde_bg"])
            icerik_frame.pack(side="left", fill="x", expand=True, pady=6)
            lbl_baslik = tk.Label(icerik_frame, text=baslik,
                                  font=("Segoe UI", 10, "bold"),
                                  bg=self.tema["kilavuz_madde_bg"], fg=self.tema["text"],
                                  anchor="w")
            lbl_baslik.pack(fill="x")
            lbl_aciklama = tk.Label(icerik_frame, text=aciklama,
                                    font=("Segoe UI", 9),
                                    bg=self.tema["kilavuz_madde_bg"], fg=self.tema["text_muted"],
                                    anchor="w", wraplength=720, justify="left")
            lbl_aciklama.pack(fill="x")
            self.kilavuz_satirlari.append({
                "satir": satir, "ok": lbl_ok,
                "icerik": icerik_frame, "baslik": lbl_baslik, "aciklama": lbl_aciklama
            })

        self.lbl_kilavuz_ipucu = tk.Label(
            self.kilavuz_frame,
            text="💡 İpucu: Tarama başlatıldığında bu kılavuz kapanır ve botlar çalışmaya başlar.",
            font=("Segoe UI", 9, "italic"),
            bg=self.tema["kilavuz_bg"], fg=self.tema["warning"]
        )
        self.lbl_kilavuz_ipucu.pack(anchor="w", padx=25, pady=(15, 20))

        # ============ PARALEL BOT DURUMLARI ============
        self.bot_baslik_frame = tk.Frame(self.sag_panel)
        self.lbl_bot_baslik = tk.Label(
            self.bot_baslik_frame, text="PARALEL BOT DURUMLARI (4 TARAYICI)",
            font=("Segoe UI", 10, "bold"), anchor="w"
        )
        self.lbl_bot_baslik.pack(fill="x")

        self.bot_frame = tk.Frame(self.sag_panel)
        self.bot_frame.grid_columnconfigure(0, weight=1, uniform="bot_col")
        self.bot_frame.grid_columnconfigure(1, weight=1, uniform="bot_col")

        self.bot_kartlari = {}
        for i in range(4):
            satir, sutun = i // 2, i % 2
            kart = tk.Frame(self.bot_frame, bg=self.tema["card_bg"],
                            highlightbackground=self.tema["card_border"],
                            highlightthickness=1)
            kart.grid(row=satir, column=sutun, sticky="nsew", padx=5, pady=5)
            renk = self.tema[f"bot{i + 1}"]
            lbl_baslik = tk.Label(
                kart, text=f"● BOT #{i + 1} — HAZIR, BEKLİYOR",
                font=("Segoe UI", 9, "bold"),
                bg=self.tema["card_bg"], fg=renk,
                anchor="w", justify="left"
            )
            lbl_baslik.pack(anchor="w", fill="x", padx=12, pady=(10, 3))
            lbl_ilan = tk.Label(
                kart, text="Tarama başlatılması bekleniyor...",
                font=("Segoe UI", 8),
                bg=self.tema["card_bg"], fg=self.tema["text"],
                anchor="w", justify="left",
                wraplength=440
            )
            lbl_ilan.pack(anchor="w", fill="x", expand=True, padx=12, pady=(0, 12))
            self.bot_kartlari[i + 1] = {"frame": kart, "baslik": lbl_baslik, "ilan": lbl_ilan}

        # ============ SEKMELİ ALAN ============
        self.notebook = ttk.Notebook(self.sag_panel)

        self.log_tab = tk.Frame(self.notebook, bg=self.tema["log_bg"])
        self.notebook.add(self.log_tab, text="📝 Canlı İşlem Logu")

        self.log_notebook = ttk.Notebook(self.log_tab)
        self.log_notebook.pack(fill="both", expand=True, padx=5, pady=5)

        self.bot_log_texts = {}
        for i in range(1, 5):
            frame = tk.Frame(self.log_notebook, bg=self.tema["log_bg"])
            self.log_notebook.add(frame, text=f"Bot #{i} Günlüğü")
            txt = scrolledtext.ScrolledText(
                frame, font=("Consolas", 9), wrap="word", state="disabled",
                bg=self.tema["log_bg"], fg=self.tema["log_fg"], bd=0
            )
            txt.pack(fill="both", expand=True)
            for tag, renk in [("info", self.tema["text"]),
                              ("success", self.tema["success"]),
                              ("warning", self.tema["warning"]),
                              ("error", self.tema["error"]),
                              ("muted", self.tema["text_muted"])]:
                txt.tag_config(tag, foreground=renk)
            self.bot_log_texts[i] = txt

        self.table_tab = tk.Frame(self.notebook, bg=self.tema["table_bg"])
        self.notebook.add(self.table_tab, text="🎯 Bulunan Uygun İlanlar (0)")

        columns = ("no", "ilan", "kriter", "durum", "islem")
        self.tree = ttk.Treeview(self.table_tab, columns=columns, show="headings", height=10)
        self.tree.heading("no", text="No")
        self.tree.heading("ilan", text="İlan Adı")
        self.tree.heading("kriter", text="Eşleşen Kriter")
        self.tree.heading("durum", text="Durum")
        self.tree.heading("islem", text="İşlem")
        self.tree.column("no", width=40, anchor="center")
        self.tree.column("ilan", width=350)
        self.tree.column("kriter", width=200)
        self.tree.column("durum", width=120, anchor="center")
        self.tree.column("islem", width=100, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

        # Başlangıçta bot alanları gizli
        self._bot_alanlarini_gizle()

        # Alt durum çubuğu
        self.status_frame = tk.Frame(self.root, height=25)
        self.status_frame.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(
            self.status_frame, text="Durum: Hazır",
            font=("Segoe UI", 8), anchor="w"
        )
        self.lbl_status.pack(side="left", padx=10)
        self.lbl_tarih = tk.Label(
            self.status_frame,
            text=f"Son Güncelleme: {datetime.now().strftime('%H:%M:%S')}",
            font=("Segoe UI", 8), anchor="e"
        )
        self.lbl_tarih.pack(side="right", padx=10)

    # ------------------------------------------------------------
    # GÖRÜNÜRLÜK YÖNETİMİ
    # ------------------------------------------------------------
    def _bot_alanlarini_goster(self):
        self.bot_baslik_frame.pack(fill="x", pady=(0, 8))
        self.bot_frame.pack(fill="x", pady=(0, 15))
        self.notebook.pack(fill="both", expand=True)

    def _bot_alanlarini_gizle(self):
        self.bot_baslik_frame.pack_forget()
        self.bot_frame.pack_forget()
        self.notebook.pack_forget()

    def _kilavuz_goster(self):
        self.kilavuz_frame.pack(fill="both", expand=True, pady=(0, 15))

    def _kilavuz_gizle(self):
        self.kilavuz_frame.pack_forget()

    # ------------------------------------------------------------
    # İSTATİSTİK KARTI GÖRÜNÜRLÜĞÜ (MEZUNİYETE GÖRE)
    # ------------------------------------------------------------
    def _istatistik_gorunurluk_ayarla(self):
        for kart in self.stat_kartlari.values():
            try:
                kart["frame"].grid_forget()
            except Exception:
                pass

        self.stat_kartlari["incelenen"]["frame"].grid(row=0, column=0, sticky="nsew", padx=4)
        self.stat_kartlari["bp"]["frame"].grid(row=0, column=1, sticky="nsew", padx=4)

        derece = self.derece_var.get()
        if derece == "ortaogretim":
            self.stat_kartlari["ortaogretim"]["frame"].grid(row=0, column=2, sticky="nsew", padx=4)
        elif derece == "lisans":
            self.stat_kartlari["lisans"]["frame"].grid(row=0, column=2, sticky="nsew", padx=4)
        else:
            self.stat_kartlari["onlisans"]["frame"].grid(row=0, column=2, sticky="nsew", padx=4)

    def _istatistik_guncelle(self):
        self.stat_kartlari["incelenen"]["deger"].configure(text=f"{self.toplam_incelenen}")
        self.stat_kartlari["bp"]["deger"].configure(text=f"{self.toplam_bp} İlan")
        self.stat_kartlari["onlisans"]["deger"].configure(text=f"{self.toplam_onlisans} İlan")
        self.stat_kartlari["lisans"]["deger"].configure(text=f"{self.toplam_lisans} İlan")
        self.stat_kartlari["ortaogretim"]["deger"].configure(text=f"{self.toplam_ortaogretim} İlan")
        toplam_uygun = (self.toplam_bp + self.toplam_onlisans +
                        self.toplam_lisans + self.toplam_ortaogretim)
        self.notebook.tab(1, text=f"🎯 Bulunan Uygun İlanlar ({toplam_uygun})")

    # ------------------------------------------------------------
    # KRİTER ALANLARINI KİLİTLEME
    # ------------------------------------------------------------
    def _kriter_alanlarini_kilitle(self, kilitle: bool):
        """Tarama sırasında mezuniyet derecesi, bölüm ve kriter kutucuklarını kilitler."""
        durum = "disabled" if kilitle else "normal"
        try:
            for rb in self.derece_rb.values():
                rb.configure(state=durum)
            self.cmb_bolum.configure(state="disabled" if kilitle else "readonly")
            for cb in (self.cb_bp, self.cb_ort, self.cb_onl, self.cb_lis):
                cb.configure(state=durum)
        except Exception:
            pass

    # ------------------------------------------------------------
    # HOVER EFEKTLERİ
    # ------------------------------------------------------------
    def _sosyal_hover(self, btn, gir):
        t = self.tema
        try:
            btn.configure(bg=t["sosyal_hover"] if gir else t["sosyal_bg"])
        except Exception:
            pass

    def _tema_hover(self, gir):
        t = self.tema
        try:
            self.btn_tema.configure(
                bg=t["accent"] if gir else t["theme_btn_bg"],
                fg="white" if gir else t["theme_btn_fg"]
            )
        except Exception:
            pass

    # ------------------------------------------------------------
    # DİNAMİK GÖRÜNÜRLÜK: MEZUNİYETE GÖRE KUTUCUKLAR
    # ------------------------------------------------------------
    def _derece_degisti(self, secilen=None, ilk=False):
        derece = secilen or self.derece_var.get()
        self.derece_var.set(derece)

        self.cb_ort.pack_forget()
        self.cb_onl.pack_forget()
        self.cb_lis.pack_forget()
        self.cb_bp.pack_forget()

        if derece == "ortaogretim":
            self.cmb_bolum["values"] = ORTAOGRETIM_BOLUMLERI
            self.bolum_var.set(VARSAYILAN_ORTAOGRETIM_BOLUM)
            self.cb_ortaogretim.set(True)
            self.cb_onlisans.set(False)
            self.cb_lisans.set(False)
            self.cb_bp.configure(text="Seçilen Bölüm İlanları (Ortaöğretim)")
            self.cb_bp.pack(fill="x", pady=4)
            self.cb_ort.configure(text="Herhangi Bir Ortaöğretim İlanları")
            self.cb_ort.pack(fill="x", pady=4)
        elif derece == "lisans":
            self.cmb_bolum["values"] = LISANS_BOLUMLERI
            self.bolum_var.set(VARSAYILAN_LISANS_BOLUM)
            self.cb_lisans.set(True)
            self.cb_onlisans.set(False)
            self.cb_ortaogretim.set(False)
            self.cb_bp.configure(text="Seçilen Bölüm İlanları (Lisans)")
            self.cb_bp.pack(fill="x", pady=4)
            self.cb_lis.configure(text="Herhangi Bir Lisans İlanları")
            self.cb_lis.pack(fill="x", pady=4)
        else:
            self.cmb_bolum["values"] = ONLISANS_BOLUMLERI
            self.bolum_var.set(VARSAYILAN_ONLISANS_BOLUM)
            self.cb_onlisans.set(True)
            self.cb_lisans.set(False)
            self.cb_ortaogretim.set(False)
            self.cb_bp.configure(text="Seçilen Bölüm İlanları (Önlisans)")
            self.cb_bp.pack(fill="x", pady=4)
            self.cb_onl.configure(text="Herhangi Bir Önlisans İlanları")
            self.cb_onl.pack(fill="x", pady=4)

        self._istatistik_gorunurluk_ayarla()
        self._tema_uygula()

    # ------------------------------------------------------------
    # TEMA
    # ------------------------------------------------------------
    def _tema_degistir(self):
        self.tema_adi = "dark" if self.tema_adi == "light" else "light"
        self.tema = TEMA_DARK if self.tema_adi == "dark" else TEMA_LIGHT
        self._tema_uygula()

    def _tema_uygula(self):
        t = self.tema
        self.root.configure(bg=t["bg"])
        self.main_frame.configure(bg=t["bg"])
        self.sol_panel.configure(bg=t["panel_bg"])
        self.sag_panel.configure(bg=t["bg"])
        self.header_frame.configure(bg=t["bg"])
        self.stats_frame.configure(bg=t["bg"])
        self.bot_baslik_frame.configure(bg=t["bg"])
        self.bot_frame.configure(bg=t["bg"])
        self.status_frame.configure(bg=t["panel_bg"])

        # Sol panel
        self.lbl_kriter_baslik.configure(bg=t["panel_bg"], fg=t["text"])
        self.derece_frame.configure(bg=t["panel_bg"])
        for w in self.derece_rb.values():
            w.configure(bg=t["input_bg"], fg=t["text"], selectcolor=t["accent"],
                        activebackground=t["input_bg"], activeforeground=t["text"])
        self.lbl_bolum.configure(bg=t["panel_bg"], fg=t["text_muted"])
        self.kriter_cb_frame.configure(bg=t["panel_bg"])
        for w in (self.cb_bp, self.cb_ort, self.cb_onl, self.cb_lis):
            w.configure(bg=t["panel_bg"], fg=t["text"],
                        selectcolor=t["input_bg"], activebackground=t["panel_bg"],
                        activeforeground=t["text"])

        self.btn_baslat.configure(bg=t["accent"], fg="white",
                                  activebackground=t["accent_hover"],
                                  activeforeground="white")
        self.btn_durdur.configure(bg=t["danger"], fg="white",
                                  activebackground=t["danger_hover"],
                                  activeforeground="white")

        # Combobox stil güncelle - readonly dahil tüm durumlarda yazı rengi görünür olsun
        self.style.configure("TCombobox",
                             fieldbackground=t["input_bg"],
                             background=t["input_bg"],
                             foreground=t["text"],
                             arrowcolor=t["text"],
                             bordercolor=t["input_border"],
                             lightcolor=t["input_border"],
                             darkcolor=t["input_border"],
                             selectbackground=t["input_bg"],
                             selectforeground=t["text"],
                             padding=4)
        self.style.map("TCombobox",
                       fieldbackground=[("readonly", t["input_bg"]),
                                        ("disabled", t["input_bg"])],
                       foreground=[("readonly", t["text"]),
                                   ("disabled", t["text_muted"])],
                       background=[("active", t["input_bg"]),
                                   ("readonly", t["input_bg"])],
                       selectbackground=[("readonly", t["input_bg"])],
                       selectforeground=[("readonly", t["text"])])
        self.root.option_add("*TCombobox*Listbox.background", t["input_bg"])
        self.root.option_add("*TCombobox*Listbox.foreground", t["text"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", t["accent"])
        self.root.option_add("*TCombobox*Listbox.selectForeground", "white")

        # Sosyal medya
        self.sosyal_frame.configure(bg=t["panel_bg"])
        self.lbl_sosyal_baslik.configure(bg=t["panel_bg"], fg=t["text_muted"])
        for kart in self.sosyal_kartlar:
            kart["frame"].configure(bg=t["sosyal_bg"],
                                    highlightbackground=t["card_border"])
            kart["btn"].configure(bg=t["sosyal_bg"], fg=t["sosyal_fg"],
                                  activebackground=t["sosyal_hover"],
                                  activeforeground=t["sosyal_fg"])

        # Header
        self.lbl_logo.configure(bg=t["bg"], fg=t["text"])
        self.lbl_alt.configure(bg=t["bg"], fg=t["text_muted"])
        self.lbl_url.configure(bg=t["bg"], fg=t["accent"])
        self.lbl_aktif_bot.configure(bg=t["bg"], fg=t["accent"])

        # Tema butonu
        self.theme_container.configure(bg=t["bg"],
                                       highlightbackground=t["theme_btn_border"],
                                       highlightcolor=t["theme_btn_active"])
        tema_etiketi = "☀️  Light" if self.tema_adi == "light" else "🌙  Dark"
        self.btn_tema.configure(
            text=tema_etiketi,
            bg=t["theme_btn_bg"], fg=t["theme_btn_fg"],
            activebackground=t["theme_btn_active"],
            activeforeground="white"
        )

        # İstatistik kartları (başlık + değer renkleri dahil)
        for k, v in self.stat_kartlari.items():
            v["frame"].configure(bg=t["card_bg"], highlightbackground=t["card_border"])
            v["baslik"].configure(bg=t["card_bg"], fg=t["text_muted"])
            v["deger"].configure(bg=t["card_bg"], fg=t["text"])

        # Kılavuz (tüm alt bileşenler dahil)
        self.kilavuz_frame.configure(bg=t["kilavuz_bg"],
                                     highlightbackground=t["kilavuz_border"])
        self.lbl_kilavuz_baslik.configure(bg=t["kilavuz_bg"], fg=t["kilavuz_baslik"])
        self.lbl_kilavuz_alt.configure(bg=t["kilavuz_bg"], fg=t["text_muted"])
        self.lbl_kilavuz_ipucu.configure(bg=t["kilavuz_bg"], fg=t["warning"])
        for item in self.kilavuz_satirlari:
            item["satir"].configure(bg=t["kilavuz_madde_bg"])
            item["ok"].configure(bg=t["kilavuz_madde_bg"], fg=t["accent"])
            item["icerik"].configure(bg=t["kilavuz_madde_bg"])
            item["baslik"].configure(bg=t["kilavuz_madde_bg"], fg=t["text"])
            item["aciklama"].configure(bg=t["kilavuz_madde_bg"], fg=t["text_muted"])

        # Bot kartları
        self.lbl_bot_baslik.configure(bg=t["bg"], fg=t["text"])
        for i, v in self.bot_kartlari.items():
            v["frame"].configure(bg=t["card_bg"], highlightbackground=t["card_border"])
            v["baslik"].configure(bg=t["card_bg"], fg=t[f"bot{i}"])
            v["ilan"].configure(bg=t["card_bg"], fg=t["text"])

        # Log ve tablo
        self.log_tab.configure(bg=t["log_bg"])
        for txt in self.bot_log_texts.values():
            txt.configure(bg=t["log_bg"], fg=t["log_fg"])
            for tag, renk in [("info", t["text"]),
                              ("success", t["success"]),
                              ("warning", t["warning"]),
                              ("error", t["error"]),
                              ("muted", t["text_muted"])]:
                txt.tag_config(tag, foreground=renk)

        self.table_tab.configure(bg=t["table_bg"])
        self.style.configure("Treeview",
                             background=t["table_bg"],
                             fieldbackground=t["table_bg"],
                             foreground=t["text"], rowheight=25)
        self.style.configure("Treeview.Heading",
                             background=t["table_header"],
                             foreground=t["text"],
                             font=("Segoe UI", 9, "bold"))
        self.style.map("Treeview",
                       background=[("selected", t["accent"])],
                       foreground=[("selected", "white")])

        # Notebook sekme başlıkları
        self.style.configure("TNotebook",
                             background=t["bg"], borderwidth=0)
        self.style.configure("TNotebook.Tab",
                             background=t["card_bg"], foreground=t["text"],
                             padding=(12, 6), font=("Segoe UI", 9, "bold"))
        self.style.map("TNotebook.Tab",
                       background=[("selected", t["accent"])],
                       foreground=[("selected", "white")])

        self.lbl_status.configure(bg=t["panel_bg"], fg=t["text_muted"])
        self.lbl_tarih.configure(bg=t["panel_bg"], fg=t["text_muted"])

    # ------------------------------------------------------------
    # UI QUEUE
    # ------------------------------------------------------------
    def _process_ui_queue(self):
        try:
            while True:
                func, args, kwargs = self.ui_queue.get_nowait()
                func(*args, **kwargs)
        except queue.Empty:
            pass
        self.root.after(100, self._process_ui_queue)

    def _ui_call(self, func, *args, **kwargs):
        self.ui_queue.put((func, args, kwargs))

    # ------------------------------------------------------------
    # BOT YÖNETİMİ
    # ------------------------------------------------------------
    def _baslat(self):
        if self.tarama_aktif:
            return
        secili_bolum = self.bolum_var.get().strip()
        if not secili_bolum:
            messagebox.showwarning("Uyarı", "Lütfen bir bölüm seçin.")
            return
        if not any([self.cb_secilen.get(), self.cb_ortaogretim.get(),
                    self.cb_onlisans.get(), self.cb_lisans.get()]):
            messagebox.showwarning("Uyarı", "En az bir kriter kutucuğu seçmelisiniz.")
            return

        self.tarama_aktif = True
        self.durdurma_istendi = False

        self._kilavuz_gizle()
        self._bot_alanlarini_goster()
        self._istatistik_gorunurluk_ayarla()
        self.btn_baslat.pack_forget()
        self.btn_durdur.pack(fill="x", padx=15, pady=(25, 8), ipady=8)
        self.lbl_status.configure(text="Durum: Tarama Devam Ediyor...")
        self.lbl_aktif_bot.configure(text="● 4 Tarayıcı Aktif")

        # Tarama süresince kriter alanlarını kilitle
        self._kriter_alanlarini_kilitle(True)

        for txt in self.bot_log_texts.values():
            txt.configure(state="normal")
            txt.delete("1.0", "end")
            txt.configure(state="disabled")

        for item in self.tree.get_children():
            self.tree.delete(item)

        self.toplam_incelenen = 0
        self.toplam_bp = 0
        self.toplam_onlisans = 0
        self.toplam_lisans = 0
        self.toplam_ortaogretim = 0
        self._istatistik_guncelle()
        self._tabloyu_guncelle()

        self.botlar = []
        self.threadler = []

        secilen_kriterler = {
            "bp": self.cb_secilen.get(),
            "bp_ifade": secili_bolum,
            "onlisans": self.cb_onlisans.get(),
            "lisans": self.cb_lisans.get(),
            "ortaogretim": self.cb_ortaogretim.get(),
        }

        for i in range(PARALEL_TARAYICI_SAYISI):
            bot_id = i + 1
            bot = KariyerKapisiBot(
                bot_id=bot_id,
                log_cb=lambda msg, tip, bid=bot_id: self._ui_call(self._log_yaz, bid, msg, tip),
                ilan_cb=lambda bid, metin: self._ui_call(self._bot_ilan_guncelle, bid, metin),
                sayaç_cb=lambda *args: self._ui_call(self._bot_sayac_guncelle, *args),
                ifade_bp=secili_bolum,
                secilen_kriterler=secilen_kriterler,
            )
            self.botlar.append(bot)

        for i in range(1, 5):
            self.bot_kartlari[i]["baslik"].configure(text=f"● BOT #{i} — AKTİF")
            self.bot_kartlari[i]["ilan"].configure(text="Chrome başlatılıyor...")

        self.root.lift()
        self.root.attributes("-topmost", True)

        self._botlari_baslat_thread()

    def _botlari_baslat_thread(self):
        def _worker():
            for idx, bot in enumerate(self.botlar):
                th = threading.Thread(target=self._botu_calistir,
                                      args=(bot, idx, len(self.botlar)), daemon=True)
                th.start()
                self.threadler.append(th)
                time.sleep(0.6)
            for th in self.threadler:
                th.join()
            self._ui_call(self._tarama_bitti, self.durdurma_istendi)
        threading.Thread(target=_worker, daemon=True).start()

    def _botu_calistir(self, bot, bot_index, toplam_bot):
        self._ui_call(self._bot_durum_guncelle, bot.bot_id, "AKTİF",
                      f"Bot {bot.bot_id} çalışıyor...")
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
            bot.taramayi_baslat(baslangic, bitis, toplam)
        except Exception as e:
            bot.log(f"❌ Bot hatası: {str(e)}", "error")
        finally:
            bot.tarayiciyi_kapat()
            bot.log("🔒 Tarayıcı kapatıldı.", "info")
            self._ui_call(self._bot_durum_guncelle, bot.bot_id, "TAMAMLANDI",
                          "Tarama bitti.")

    def _bot_durum_guncelle(self, bot_id, durum, ilan):
        self.bot_kartlari[bot_id]["baslik"].configure(
            text=f"● BOT #{bot_id} — {durum}"
        )
        self.bot_kartlari[bot_id]["ilan"].configure(text=ilan)

    def _bot_ilan_guncelle(self, bot_id, metin):
        self.bot_kartlari[bot_id]["ilan"].configure(text=f"İnceleniyor: {metin}")

    def _log_yaz(self, bot_id, mesaj, tip):
        txt = self.bot_log_texts[bot_id]
        txt.configure(state="normal")
        txt.insert("end", f"[{datetime.now().strftime('%H:%M:%S')}] {mesaj}\n", tip)
        txt.see("end")
        txt.configure(state="disabled")

    def _bot_sayac_guncelle(self, bot_id, incelenen, bp, onlisans, lisans, ortaogretim):
        self.toplam_incelenen = sum(b.incelenen_sayisi for b in self.botlar)
        self.toplam_bp = sum(len(b.uygun_ilanlar_bp) for b in self.botlar)
        self.toplam_onlisans = sum(len(b.uygun_ilanlar_onlisans) for b in self.botlar)
        self.toplam_lisans = sum(len(b.uygun_ilanlar_lisans) for b in self.botlar)
        self.toplam_ortaogretim = sum(len(b.uygun_ilanlar_ortaogretim) for b in self.botlar)
        self._istatistik_guncelle()
        self._tabloyu_guncelle()

    def _tabloyu_guncelle(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        tum_ilanlar = []
        for bot in self.botlar:
            for l in (bot.uygun_ilanlar_bp, bot.uygun_ilanlar_onlisans,
                      bot.uygun_ilanlar_lisans, bot.uygun_ilanlar_ortaogretim):
                for ilan in l:
                    tum_ilanlar.append(ilan)
        for i, ilan in enumerate(tum_ilanlar[:100], 1):
            self.tree.insert(
                "", "end",
                values=(i, ilan["baslik"][:55], ilan["alt_baslik"][:40],
                        "Uygun", "İlan Git")
            )

    def _durdur(self):
        if not self.tarama_aktif:
            return
        self.durdurma_istendi = True
        for bot in self.botlar:
            bot.durdur()
        self.btn_durdur.configure(state="disabled")
        self.lbl_status.configure(text="Durum: Durduruluyor...")

    # ------------------------------------------------------------
    # TARAMA BİTTİ / DURDURULDU
    # ------------------------------------------------------------
    def _tarama_bitti(self, durduruldu):
        self.tarama_aktif = False
        self.btn_durdur.configure(state="normal")
        self.btn_durdur.pack_forget()
        self.btn_baslat.pack(fill="x", padx=15, pady=(25, 8), ipady=8)
        self._kilavuz_goster()
        self._bot_alanlarini_gizle()

        # Kriter alanlarının kilidini aç
        self._kriter_alanlarini_kilitle(False)

        self.lbl_status.configure(
            text="Durum: Durduruldu" if durduruldu else "Durum: Tamamlandı"
        )
        self.lbl_aktif_bot.configure(text="● Hazır")

        for bot in self.botlar:
            bot.tarayiciyi_kapat()

        for i in range(1, 5):
            self.bot_kartlari[i]["baslik"].configure(
                text=f"● BOT #{i} — HAZIR, BEKLİYOR"
            )
            self.bot_kartlari[i]["ilan"].configure(
                text="Tarama başlatılması bekleniyor..."
            )

        try:
            self.root.bell()
        except Exception:
            pass

        self.root.withdraw()
        self._sonuc_ekrani_goster(durduruldu)

    def _sonuc_ekrani_goster(self, durduruldu):
        t = self.tema
        pencere = tk.Toplevel(self.root)
        pencere.title(f"{PROGRAM_ADI} {SURUM} — Sonuç")
        pencere.configure(bg=t["bg"])
        pencere.attributes("-topmost", True)
        pencere.resizable(False, False)

        genislik, yukseklik = 640, 650
        eg, ey = pencere.winfo_screenwidth(), pencere.winfo_screenheight()
        x = (eg - genislik) // 2
        y = (ey - yukseklik) // 2
        pencere.geometry(f"{genislik}x{yukseklik}+{x}+{y}")

        baslik_metin = ("⏹ Tarama Durduruldu" if durduruldu
                        else "🎉 Tarama Başarıyla Tamamlandı")
        renk = t["warning"] if durduruldu else t["accent"]
        tk.Label(pencere, text=baslik_metin, font=("Segoe UI", 16, "bold"),
                 bg=t["bg"], fg=renk).pack(pady=(20, 4))
        tk.Label(pencere, text=f"{PROGRAM_ADI}  •  {SURUM}",
                 font=("Segoe UI", 9, "italic"),
                 bg=t["bg"], fg=t["text_muted"]).pack(pady=(0, 14))

        kart = tk.Frame(pencere, bg=t["card_bg"],
                        highlightbackground=t["card_border"], highlightthickness=1)
        kart.pack(fill="x", padx=40, pady=6)

        def satir(etiket, deger, renk=None):
            f = tk.Frame(kart, bg=t["card_bg"])
            f.pack(fill="x", padx=18, pady=6)
            tk.Label(f, text=etiket, font=("Segoe UI", 10),
                     bg=t["card_bg"], fg=t["text"]).pack(side="left")
            tk.Label(f, text=str(deger), font=("Segoe UI", 11, "bold"),
                     bg=t["card_bg"], fg=renk or t["text"]).pack(side="right")

        toplam_uygun = (self.toplam_bp + self.toplam_onlisans +
                        self.toplam_lisans + self.toplam_ortaogretim)
        satir("📋 İncelenen İlan:", self.toplam_incelenen)
        satir("📚 Seçilen Bölüm:", f"{self.toplam_bp} İlan", t["bot1"])
        satir("🎓 Herhangi Önlisans:", f"{self.toplam_onlisans} İlan", t["bot2"])
        satir("🎓 Herhangi Lisans:", f"{self.toplam_lisans} İlan", t["bot4"])
        satir("🎓 Herhangi Ortaöğretim:", f"{self.toplam_ortaogretim} İlan", t["bot3"])
        satir("🎯 Toplam Uygun:", f"{toplam_uygun} İlan", t["accent"])

        if toplam_uygun > 0:
            tk.Label(pencere, text="📊 Rapor Oluştur",
                     font=("Segoe UI", 10, "bold"),
                     bg=t["bg"], fg=t["text"]).pack(pady=(14, 6))
            cikti_frame = tk.Frame(pencere, bg=t["bg"])
            cikti_frame.pack(pady=4)
            tk.Button(
                cikti_frame, text="📊  Excel Raporu Oluştur (.xlsx)",
                font=("Segoe UI", 10, "bold"),
                bg=t["accent"], fg="white", relief="flat",
                cursor="hand2", padx=18, pady=8,
                command=lambda: self._excel_kaydet()
            ).pack(side="left", padx=6)
            tk.Button(
                cikti_frame, text="📃  TXT Raporu Oluştur (.txt)",
                font=("Segoe UI", 10, "bold"),
                bg=t["card_bg"], fg=t["text"], relief="flat",
                cursor="hand2", padx=18, pady=8,
                command=lambda: self._txt_kaydet()
            ).pack(side="left", padx=6)
        else:
            tk.Label(
                pencere,
                text="ℹ️  Aradığınız kriterlere uygun ilan bulunamadı.\n"
                     "Rapor oluşturma seçeneği yok.",
                font=("Segoe UI", 9, "italic"),
                bg=t["bg"], fg=t["warning"], justify="center"
            ).pack(pady=(14, 8))

        tk.Label(pencere, text="Bizi Takip Edin:", font=("Segoe UI", 9, "bold"),
                 bg=t["bg"], fg=t["text_muted"]).pack(pady=(14, 4))
        sos_frame = tk.Frame(pencere, bg=t["bg"])
        sos_frame.pack()
        for anahtar, (ikon, etiket, url) in SOSYAL_MEDYA.items():
            tk.Button(
                sos_frame, text=f"{ikon} {etiket}", font=("Segoe UI", 9, "bold"),
                bg=t["card_bg"], fg=t["info"], relief="flat",
                cursor="hand2", padx=8, pady=4,
                command=lambda u=url: sosyal_ac(u)
            ).pack(side="left", padx=4)

        btn_frame = tk.Frame(pencere, bg=t["bg"])
        btn_frame.pack(pady=(18, 4))
        tk.Button(btn_frame, text="✔ Kapat", font=("Segoe UI", 10, "bold"),
                  bg=t["accent"], fg="white", relief="flat",
                  padx=20, pady=7, cursor="hand2",
                  command=self._tam_cikis
                  ).pack(side="left", padx=6)

        tk.Label(pencere,
                 text=f"Sürüm {SURUM}  •  {datetime.now().strftime('%d.%m.%Y %H:%M')}",
                 font=("Segoe UI", 7),
                 bg=t["bg"], fg=t["text_muted"]).pack(side="bottom", pady=6)

        pencere.protocol("WM_DELETE_WINDOW", self._tam_cikis)
        pencere.lift()
        pencere.focus_force()

    def _tam_cikis(self):
        try:
            for bot in self.botlar:
                bot.durdur()
                bot.tarayiciyi_kapat()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass
        sys.exit(0)

    # ------------------------------------------------------------
    # ÇIKTI KAYDETME
    # ------------------------------------------------------------
    def _topla_ilanlar(self):
        tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim = [], [], [], []
        for bot in self.botlar:
            tum_bp.extend(bot.uygun_ilanlar_bp)
            tum_lisans.extend(bot.uygun_ilanlar_lisans)
            tum_onlisans.extend(bot.uygun_ilanlar_onlisans)
            tum_ortaogretim.extend(bot.uygun_ilanlar_ortaogretim)
        return tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim

    def _secili_kriterler(self):
        return {
            "bp_ifade": self.bolum_var.get(),
            "bp": self.cb_secilen.get(),
            "onlisans": self.cb_onlisans.get(),
            "lisans": self.cb_lisans.get(),
            "ortaogretim": self.cb_ortaogretim.get(),
        }

    def _excel_kaydet(self):
        tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim = self._topla_ilanlar()
        if not any([tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim]):
            messagebox.showwarning("Uyarı", "Kaydedilecek uygun ilan yok.")
            return
        masaustu = masaustu_yolu()
        zaman = datetime.now().strftime("%Y%m%d_%H%M%S")
        dosya_yolu = os.path.join(masaustu, f"uygun_ilanlar_{zaman}.xlsx")
        basarili, hata = excel_yaz(
            dosya_yolu, tum_bp, tum_lisans, tum_onlisans,
            self._secili_kriterler(), tum_ortaogretim
        )
        if basarili:
            messagebox.showinfo("Başarılı", f"Excel kaydedildi:\n{dosya_yolu}")
        else:
            messagebox.showerror("Hata", f"Excel kaydedilemedi:\n{hata}")

    def _txt_kaydet(self):
        tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim = self._topla_ilanlar()
        if not any([tum_bp, tum_lisans, tum_onlisans, tum_ortaogretim]):
            messagebox.showwarning("Uyarı", "Kaydedilecek uygun ilan yok.")
            return
        masaustu = masaustu_yolu()
        zaman = datetime.now().strftime("%Y%m%d_%H%M%S")
        dosya_yolu = os.path.join(masaustu, f"uygun_ilanlar_{zaman}.txt")
        basarili, hata = txt_yaz(
            dosya_yolu, tum_bp, tum_lisans, tum_onlisans,
            self._secili_kriterler(), tum_ortaogretim,
            durduruldu=self.durdurma_istendi
        )
        if basarili:
            messagebox.showinfo("Başarılı", f"TXT kaydedildi:\n{dosya_yolu}")
        else:
            messagebox.showerror("Hata", f"TXT kaydedilemedi:\n{hata}")

    def _guvenli_kapat(self):
        if self.tarama_aktif:
            if not messagebox.askyesno(
                "Çıkış", "Tarama devam ediyor. Kapatmak istediğinize emin misiniz?"
            ):
                return
        for bot in self.botlar:
            bot.durdur()
            bot.tarayiciyi_kapat()
        self.root.destroy()

    def calistir(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BotDashboard()
    app.calistir()