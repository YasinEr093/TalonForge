import customtkinter as ctk
from tkinter import messagebox, filedialog
import itertools
import threading
import os
import datetime

# ==========================================
# SİSTEM VE TEMA AYARLARI (GROUP93 ULTIMATE)
# ==========================================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class TalonForgeMain(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- DİL SÖZLÜĞÜ ---
        self.texts = {
            "TR": {
                "title": "Group93 Profiling Engine v6.0 | Commander: Mr. 93",
                "h_main": "[ GROUP93 İSTİHBARAT VE PROFİLLEME MERKEZİ ]",
                "h_sub": "Hedefin psikolojik ve dijital ayak izlerinden devasa Wordlist üretin.",
                "lbl_1": "--- BİRİNCİL HEDEF VERİLERİ ---",
                "ph_ad": "Adı (Örn: John)",
                "ph_soyad": "Soyadı (Örn: Doe)",
                "ph_lakap": "Lakabı / Nickname (Örn: Ghost)",
                "ph_dogum": "Doğum Yılı veya Tarihi (Örn: 1999 veya 01011999)",
                "lbl_2": "--- AİLE VE SOSYAL BAĞLAR ---",
                "ph_anne": "Anne Adı",
                "ph_baba": "Baba Adı",
                "ph_partner": "Partner Adı (Sevgili/Eş)",
                "ph_evcil": "Evcil Hayvan Adı",
                "lbl_3": "--- İLGİ ALANLARI VE LOKASYON ---",
                "ph_takim": "Tuttuğu Takım (Örn: Kartal)",
                "ph_okul": "Okul / Bölüm (Örn: Mit, CS)",
                "ph_sehir": "Şehir / Memleket (Örn: Adana)",
                "ph_plaka": "Memleket Plakası (Örn: 01, 34)",
                "ph_renk": "Sevdiği Renk (Örn: Siyah)",
                "lbl_4": "--- TEKNİK DETAYLAR VE EKSTRALAR ---",
                "ph_tc": "TC / Telefon Son 4 Hanesi (Örn: 1234)",
                "lbl_ex": "Ekstra Kelimeler (Virgülle ayırın):",
                "ph_ex": "siber, guvenlik, asd, qwe...",
                "chk_leet": "L33t Speak (Seviye 1 & 2 Hacker Alfabesi: @, $, 4, 3)",
                "chk_deep": "GOD MODE: 3'lü Devasa Mutasyon (Çok Yavaş - Milyonlarca İhtimal)",
                "btn_start": "[ /// ALGORİTMAYI ATEŞLE /// ]",
                "btn_wait": "[ MOTOR ÇALIŞIYOR... LÜTFEN BEKLEYİN ]",
                "err_empty": "En az bir veri girilmesi zorunludur!",
                "t_ready": "root@group93:~$ Ağ bağlantısı güvenli. İstihbarat verileri bekleniyor...\n",
                "t_start": "[*] Group93 Algoritması Başlatıldı!\n[*] Hedef verileri toplanıyor ve optimize ediliyor...\n",
                "t_mut1": "[*] Temel ve İleri Seviye Kelime Varyasyonları türetiliyor...\n",
                "t_mut2": "[*] Klavye desenleri (qwe, 123 vb.) ve zaman sapması (+/- 1 yıl) uygulanıyor...\n",
                "t_deep": "[!] GOD MODE AKTİF: 3'lü kelime permütasyonları hesaplanıyor. Bu işlem bilgisayarı zorlayabilir...\n",
                "t_clean": "[*] Veritabanı optimize ediliyor, tekrarlar (duplicates) siliniyor...\n",
                "t_success": "\n[+] <<< OPERASYON KUSURSUZ TAMAMLANDI >>>\n",
                "t_count": "[+] Toplam Üretilen Saf Şifre Sayısı: {count} adet.\n",
                "t_saved": "[+] Wordlist Dosyası: {path}\n",
                "t_hydra": "\n[!] Saldırı Komutu Örneği:\n    hydra -l [kullanici_adi] -P {file} [hedef_ip] ssh\n",
                "t_err": "\n[-] Sistem Hatası: {e}\n",
                "t_cancel": "\n[-] İşlem iptal edildi.\n",
                "f_title": "Wordlist Dosyasını Kaydet"
            },
            "EN": {
                "title": "Group93 Profiling Engine v6.0 | Commander: Mr. 93",
                "h_main": "[ GROUP93 INTELLIGENCE & PROFILING CENTER ]",
                "h_sub": "Generate massive Wordlists from target's psychological footprint.",
                "lbl_1": "--- PRIMARY TARGET DATA ---",
                "ph_ad": "First Name (Ex: John)",
                "ph_soyad": "Last Name (Ex: Doe)",
                "ph_lakap": "Nickname / Alias (Ex: Ghost)",
                "ph_dogum": "Birth Year/Date (Ex: 1999 or 01011999)",
                "lbl_2": "--- FAMILY & SOCIAL TIES ---",
                "ph_anne": "Mother's Name",
                "ph_baba": "Father's Name",
                "ph_partner": "Partner's Name (Spouse/Lover)",
                "ph_evcil": "Pet's Name",
                "lbl_3": "--- INTERESTS & LOCATION ---",
                "ph_takim": "Favorite Team (Ex: Eagles)",
                "ph_okul": "School / Dept (Ex: Mit, CS)",
                "ph_sehir": "City / Hometown (Ex: London)",
                "ph_plaka": "City License Plate (Ex: 01, 34)",
                "ph_renk": "Favorite Color (Ex: Black)",
                "lbl_4": "--- TECHNICAL DETAILS & EXTRAS ---",
                "ph_tc": "ID / Phone Last 4 Digits (Ex: 1234)",
                "lbl_ex": "Extra Keywords (Comma separated):",
                "ph_ex": "cyber, security, asd, qwe...",
                "chk_leet": "L33t Speak (Level 1 & 2 Hacker Alphabet: @, $, 4, 3)",
                "chk_deep": "GOD MODE: 3-Word Massive Mutation (Very Slow - Millions of combos)",
                "btn_start": "[ /// IGNITE ALGORITHM /// ]",
                "btn_wait": "[ ENGINE RUNNING... PLEASE WAIT ]",
                "err_empty": "At least one input is required!",
                "t_ready": "root@group93:~$ Network secure. Awaiting intelligence data...\n",
                "t_start": "[*] Group93 Algorithm Initiated!\n[*] Gathering and optimizing target data...\n",
                "t_mut1": "[*] Deriving basic and advanced word variations...\n",
                "t_mut2": "[*] Applying keyboard patterns (qwe, 123 etc.) and time-shifts (+/- 1 year)...\n",
                "t_deep": "[!] GOD MODE ACTIVE: Calculating 3-word permutations. This may stress the CPU...\n",
                "t_clean": "[*] Optimizing database, clearing duplicates...\n",
                "t_success": "\n[+] <<< OPERATION FLAWLESSLY COMPLETED >>>\n",
                "t_count": "[+] Total Generated Passwords: {count}.\n",
                "t_saved": "[+] Wordlist File: {path}\n",
                "t_hydra": "\n[!] Attack Command Example:\n    hydra -l [username] -P {file} [target_ip] ssh\n",
                "t_err": "\n[-] System Error: {e}\n",
                "t_cancel": "\n[-] Operation aborted.\n",
                "f_title": "Save Wordlist File"
            }
        }
        self.lang = "TR"

        self.geometry("1400x900")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(1, weight=1)

        try:
            self.iconbitmap("logo.ico")
        except:
            pass

            # --- ÜST BAŞLIK ---
        header_frame = ctk.CTkFrame(self, fg_color="#050505", corner_radius=0)
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

        self.lang_var = ctk.StringVar(value="TR")
        self.lang_selector = ctk.CTkSegmentedButton(header_frame, values=["TR", "EN"], variable=self.lang_var,
                                                    command=self.change_language, fg_color="#111111",
                                                    selected_color="#006600", selected_hover_color="#00aa00",
                                                    text_color="#00ff00")
        self.lang_selector.pack(side="right", padx=20, pady=10)

        self.lbl_h_main = ctk.CTkLabel(header_frame, text="",
                                       font=ctk.CTkFont(family="Consolas", size=28, weight="bold"),
                                       text_color="#00ff00")
        self.lbl_h_main.pack(pady=(15, 0))
        self.lbl_h_sub = ctk.CTkLabel(header_frame, text="", font=ctk.CTkFont(family="Consolas", size=14),
                                      text_color="#00aa00")
        self.lbl_h_sub.pack(pady=(5, 15))

        # ==========================================
        # SOL PANEL (DERİN İSTİHBARAT FORMU)
        # ==========================================
        self.form_frame = ctk.CTkScrollableFrame(self, fg_color="#0a0a0a", border_width=1, border_color="#004400",
                                                 width=450)
        self.form_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")

        self.lbl_1 = ctk.CTkLabel(self.form_frame, text="", font=ctk.CTkFont(family="Consolas", weight="bold", size=14),
                                  text_color="#00ff00")
        self.lbl_1.pack(pady=(10, 5))
        self.entry_ad = self.create_input()
        self.entry_soyad = self.create_input()
        self.entry_lakap = self.create_input()
        self.entry_dogum = self.create_input()

        self.lbl_2 = ctk.CTkLabel(self.form_frame, text="", font=ctk.CTkFont(family="Consolas", weight="bold", size=14),
                                  text_color="#00ff00")
        self.lbl_2.pack(pady=(20, 5))
        self.entry_anne = self.create_input()
        self.entry_baba = self.create_input()
        self.entry_partner = self.create_input()
        self.entry_evcil = self.create_input()

        self.lbl_3 = ctk.CTkLabel(self.form_frame, text="", font=ctk.CTkFont(family="Consolas", weight="bold", size=14),
                                  text_color="#00ff00")
        self.lbl_3.pack(pady=(20, 5))
        self.entry_takim = self.create_input()
        self.entry_okul = self.create_input()
        self.entry_sehir = self.create_input()
        self.entry_plaka = self.create_input()
        self.entry_renk = self.create_input()

        self.lbl_4 = ctk.CTkLabel(self.form_frame, text="", font=ctk.CTkFont(family="Consolas", weight="bold", size=14),
                                  text_color="#00ff00")
        self.lbl_4.pack(pady=(20, 5))
        self.entry_tc_son = self.create_input()

        self.lbl_ex = ctk.CTkLabel(self.form_frame, text="", font=ctk.CTkFont(size=11), text_color="#00aa00")
        self.lbl_ex.pack()
        self.entry_ekstra = ctk.CTkEntry(self.form_frame, font=ctk.CTkFont(size=13), height=40, fg_color="#111111",
                                         text_color="#00ff00")
        self.entry_ekstra.pack(fill="x", padx=20, pady=5)

        self.check_leet = ctk.CTkCheckBox(self.form_frame, text="", text_color="#00ff00", fg_color="#00aa00",
                                          hover_color="#00ff00")
        self.check_leet.pack(anchor="w", padx=20, pady=(15, 5))
        self.check_leet.select()

        self.check_deep = ctk.CTkCheckBox(self.form_frame, text="", text_color="#ff5555", fg_color="#aa0000",
                                          hover_color="#ff0000")
        self.check_deep.pack(anchor="w", padx=20, pady=5)

        self.btn_generate = ctk.CTkButton(self.form_frame, text="",
                                          font=ctk.CTkFont(family="Consolas", size=16, weight="bold"),
                                          fg_color="#006600", hover_color="#00aa00", text_color="#000000", height=50,
                                          command=self.thread_baslat)
        self.btn_generate.pack(fill="x", padx=20, pady=25)

        # ==========================================
        # SAĞ PANEL (STATİK ŞIK TERMİNAL)
        # ==========================================
        term_frame = ctk.CTkFrame(self, fg_color="#020202", border_width=1, border_color="#00ff00")
        term_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")

        self.progress = ctk.CTkProgressBar(term_frame, progress_color="#00ff00", height=8, fg_color="#111111")
        self.progress.pack(fill="x", padx=20, pady=(20, 0))
        self.progress.set(0)

        self.terminal = ctk.CTkTextbox(term_frame, fg_color="transparent", text_color="#00ff00",
                                       font=ctk.CTkFont(family="Consolas", size=13))
        self.terminal.pack(fill="both", expand=True, padx=20, pady=10)

        # SADE, PROFESYONEL VE DİKKAT DAĞITMAYAN ASCII LOGO
        logo = """
   _____                       ____  _____ 
  / ____|                     / __ \|____ |
 | |  __ _ __ ___  _   _ _ __| |  | |   / /
 | | |_ | '__/ _ \| | | | '_ \ |  | |  / / 
 | |__| | | | (_) | |_| | |_) | |__| | / /  
  \_____|_|  \___/ \__,_| .__/ \____/ /_/   
                        | |                 
                        |_|                 
 [ TELEMETRY ONLINE | COMMANDER: MR. 93 ]
======================================================\n"""
        self.guvenli_yazdir(logo)

        self.change_language("TR")

    def create_input(self):
        entry = ctk.CTkEntry(self.form_frame, font=ctk.CTkFont(size=13), height=35, fg_color="#111111",
                             text_color="#00ff00", border_color="#004400")
        entry.pack(fill="x", padx=20, pady=5)
        return entry

    def change_language(self, choice):
        self.lang = choice
        t = self.texts[choice]

        self.title(t["title"])
        self.lbl_h_main.configure(text=t["h_main"])
        self.lbl_h_sub.configure(text=t["h_sub"])

        self.lbl_1.configure(text=t["lbl_1"])
        self.entry_ad.configure(placeholder_text=t["ph_ad"])
        self.entry_soyad.configure(placeholder_text=t["ph_soyad"])
        self.entry_lakap.configure(placeholder_text=t["ph_lakap"])
        self.entry_dogum.configure(placeholder_text=t["ph_dogum"])

        self.lbl_2.configure(text=t["lbl_2"])
        self.entry_anne.configure(placeholder_text=t["ph_anne"])
        self.entry_baba.configure(placeholder_text=t["ph_baba"])
        self.entry_partner.configure(placeholder_text=t["ph_partner"])
        self.entry_evcil.configure(placeholder_text=t["ph_evcil"])

        self.lbl_3.configure(text=t["lbl_3"])
        self.entry_takim.configure(placeholder_text=t["ph_takim"])
        self.entry_okul.configure(placeholder_text=t["ph_okul"])
        self.entry_sehir.configure(placeholder_text=t["ph_sehir"])
        self.entry_plaka.configure(placeholder_text=t["ph_plaka"])
        self.entry_renk.configure(placeholder_text=t["ph_renk"])

        self.lbl_4.configure(text=t["lbl_4"])
        self.entry_tc_son.configure(placeholder_text=t["ph_tc"])
        self.lbl_ex.configure(text=t["lbl_ex"])
        self.entry_ekstra.configure(placeholder_text=t["ph_ex"])

        self.check_leet.configure(text=t["chk_leet"])
        self.check_deep.configure(text=t["chk_deep"])
        self.btn_generate.configure(text=t["btn_start"])

        if self.progress.get() == 0:
            self.guvenli_yazdir(t["t_ready"])

    def guvenli_yazdir(self, metin):
        self.after(0, lambda: self.terminal.insert("end", metin))
        self.after(0, lambda: self.terminal.see("end"))

    def thread_baslat(self):
        t = self.texts[self.lang]
        self.btn_generate.configure(state="disabled", text=t["btn_wait"])
        self.progress.set(0.1)
        threading.Thread(target=self.mutasyon_motoru, daemon=True).start()

    # ==========================================
    # GOD MODE ALGORİTMASI
    # ==========================================
    def mutasyon_motoru(self):
        t = self.texts[self.lang]
        self.terminal.delete("0.0", "end")
        self.guvenli_yazdir(t["t_start"])

        ham_kelimeler = [
            self.entry_ad.get(), self.entry_soyad.get(), self.entry_lakap.get(),
            self.entry_anne.get(), self.entry_baba.get(), self.entry_partner.get(),
            self.entry_evcil.get(), self.entry_takim.get(), self.entry_okul.get(),
            self.entry_sehir.get(), self.entry_renk.get()
        ]
        temiz_kelimeler = [k.strip() for k in ham_kelimeler if k.strip()]

        ekstra = self.entry_ekstra.get().strip()
        if ekstra:
            temiz_kelimeler.extend([k.strip() for k in ekstra.split(",") if k.strip()])

        dogum_tarihi = self.entry_dogum.get().strip()
        tc_son = self.entry_tc_son.get().strip()
        plaka = self.entry_plaka.get().strip()

        if not temiz_kelimeler and not dogum_tarihi and not plaka:
            self.after(0, lambda: messagebox.showerror("Error / Hata", t["err_empty"]))
            self.after(0, lambda: self.btn_generate.configure(state="normal", text=t["btn_start"]))
            self.progress.set(0)
            return

        sifreler = set()

        # 1. RAKAM VE KLAVYE DESENLERİ (GENİŞLETİLDİ)
        sayilar = ["123", "1234", "12345", "123456", "123456789", "1", "12", "01", "00", "99", "69", "31", "qwe", "asd",
                   "zxc"]
        if tc_son: sayilar.append(tc_son)
        if plaka:
            sayilar.append(plaka)
            sayilar.append("0" + plaka if len(plaka) == 1 else plaka)

        # ZAMAN SAPMASI (TIME-SHIFT)
        if dogum_tarihi:
            sayilar.append(dogum_tarihi)
            if len(dogum_tarihi) == 4 and dogum_tarihi.isdigit():  # Sadece yıl girildiyse (Örn: 2004)
                yil = int(dogum_tarihi)
                sayilar.extend([str(yil - 1), str(yil + 1)])  # 2003 ve 2005'i ekle
                sayilar.append(dogum_tarihi[-2:])  # 04
            elif len(dogum_tarihi) == 8 and dogum_tarihi.isdigit():  # GGAAYYYY
                yil = int(dogum_tarihi[-4:])
                sayilar.extend([str(yil - 1), str(yil + 1)])
                sayilar.append(dogum_tarihi[-4:])
                sayilar.append(dogum_tarihi[-2:])
                sayilar.append(dogum_tarihi[:4])
                sayilar.append(dogum_tarihi[4:8])

        self.progress.set(0.3)
        self.guvenli_yazdir(t["t_mut1"])

        # 2. GELİŞMİŞ KELİME VARYASYONLARI VE LEET SPEAK
        varyasyonlar = []
        for kelime in temiz_kelimeler:
            varyasyonlar.extend([
                kelime.lower(),
                kelime.capitalize(),
                kelime.upper(),
                kelime[::-1].lower()
            ])

            if self.check_leet.get() == 1:
                # Seviye 1 Leet
                leet1 = kelime.lower().replace('a', '@').replace('e', '3').replace('i', '1').replace('o', '0').replace(
                    's', '5')
                # Seviye 2 Leet (Daha agresif)
                leet2 = kelime.lower().replace('a', '4').replace('s', '$').replace('e', '3').replace('i', '!').replace(
                    't', '7').replace('g', '9')

                if leet1 != kelime.lower(): varyasyonlar.extend([leet1, leet1.capitalize()])
                if leet2 != kelime.lower(): varyasyonlar.extend([leet2, leet2.capitalize()])

        sifreler.update(varyasyonlar)

        self.progress.set(0.5)
        self.guvenli_yazdir(t["t_mut2"])

        # 3. SEMBOL VE RAKAM ENTEGRASYONU
        semboller = ["", "!", ".", "_", "*", "@", "-", "#", "?"]

        # Optimizasyon: Çok fazla veri varsa terminali dondurmamak için set kullanıyoruz
        for v in varyasyonlar:
            for sayi in sayilar:
                for sembol in semboller:
                    sifreler.add(v + sembol + sayi)
                    sifreler.add(v + sayi + sembol)
                    sifreler.add(sayi + sembol + v)
                    sifreler.add(sembol + v + sayi)

        self.progress.set(0.7)

        # 4. GOD MODE: 2'Lİ VE 3'LÜ ÇAPRAZLAMA
        if self.check_deep.get() == 1 and len(temiz_kelimeler) >= 2:
            self.guvenli_yazdir(t["t_deep"])
            temel_capraz = [k.lower() for k in temiz_kelimeler] + [k.capitalize() for k in temiz_kelimeler]
            ayraclar = ["", ".", "_"]
            kisa_sayilar = sayilar[:6]  # İşlemciyi yakmamak için en olası 6 sayıyı kullanır

            # İkili Permütasyon (John.Doe)
            for v1, v2 in itertools.permutations(temel_capraz, 2):
                for ayrac in ayraclar:
                    saf = v1 + ayrac + v2
                    sifreler.add(saf)
                    for sayi in kisa_sayilar:
                        sifreler.add(saf + sayi)
                        sifreler.add(saf + sayi + "!")

                        # Üçlü Permütasyon (John.Doe.2004) - MİLYONLARCA İHTİMAL
            if len(temiz_kelimeler) >= 3:
                for v1, v2, v3 in itertools.permutations(temel_capraz[:6],
                                                         3):  # Sadece en önemli ilk 6 kelimeyi 3'lü çaprazlar
                    for ayrac in ayraclar[:2]:  # "", "."
                        uc_saf = v1 + ayrac + v2 + ayrac + v3
                        sifreler.add(uc_saf)
                        sifreler.add(uc_saf + "!")
                        sifreler.add(uc_saf + "123")

        self.progress.set(0.9)
        self.guvenli_yazdir(t["t_clean"])

        son_liste = sorted(list(sifreler))
        self.after(0, lambda: self.dosya_kaydet(son_liste))

    def dosya_kaydet(self, son_liste):
        t = self.texts[self.lang]
        dosya_yolu = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile="Group93_Target_Wordlist.txt",
            title=t["f_title"],
            filetypes=[("Text Files", "*.txt")]
        )

        if dosya_yolu:
            try:
                with open(dosya_yolu, "w", encoding="utf-8") as f:
                    for sifre in son_liste:
                        f.write(sifre + "\n")

                self.progress.set(1.0)
                self.guvenli_yazdir(t["t_success"])
                self.guvenli_yazdir(t["t_count"].format(count=f"{len(son_liste):,}"))
                self.guvenli_yazdir(t["t_saved"].format(path=dosya_yolu))
                self.guvenli_yazdir(t["t_hydra"].format(file=os.path.basename(dosya_yolu)))

            except Exception as e:
                self.guvenli_yazdir(t["t_err"].format(e=e))
                self.progress.set(0)
        else:
            self.guvenli_yazdir(t["t_cancel"])
            self.progress.set(0)

        self.btn_generate.configure(state="normal", text=t["btn_start"])


if __name__ == "__main__":
    app = TalonForgeMain()
    app.mainloop()