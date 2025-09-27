import tkinter as tk
from tkinter import messagebox
import random, string

# Şifre oluşturma
def sifre_olustur():
    try:
        uzunluk = int(uzunluk_entry.get())
        if uzunluk < 4: raise ValueError
    except ValueError:
        messagebox.showwarning("Uyarı", "Geçerli bir sayı girin (en az 4)!")
        return
    karakterler = "".join([string.ascii_uppercase if var_buyuk.get() else "",
                           string.ascii_lowercase if var_kucuk.get() else "",
                           string.digits if var_rakam.get() else "",
                           string.punctuation if var_ozel.get() else ""])
    if not karakterler:
        messagebox.showwarning("Uyarı", "En az bir karakter türü seçin!")
        return
    sifre = "".join(random.choice(karakterler) for _ in range(uzunluk))
    sifre_entry.delete(0, tk.END)
    sifre_entry.insert(0, sifre)
    guc_label.config(text=f"Şifre Gücü: {guc_degerlendir(sifre)[0]}", fg=guc_degerlendir(sifre)[1])

def guc_degerlendir(s):
    if len(s)>=12 and any(c.isupper() for c in s) and any(c.islower() for c in s) \
       and any(c.isdigit() for c in s) and any(c in string.punctuation for c in s):
        return "Güçlü", "green"
    elif len(s)>=8: return "Orta", "orange"
    else: return "Zayıf", "red"

def kopyala(): 
    if sifre_entry.get(): 
        pencere.clipboard_clear(); pencere.clipboard_append(sifre_entry.get())
        messagebox.showinfo("Bilgi","Şifre panoya kopyalandı!")

def temizle(): sifre_entry.delete(0,tk.END); guc_label.config(text="")

# Ana pencere
pencere = tk.Tk()
pencere.title("Detaylı Şifre Oluşturucu")
pencere.geometry("500x350")
pencere.resizable(False, False)

tk.Label(pencere, text="Detaylı Şifre Oluşturucu", font=("Arial", 18, "bold")).pack(pady=10)

# Uzunluk
frame_uzunluk = tk.Frame(pencere)
frame_uzunluk.pack(pady=5)
tk.Label(frame_uzunluk, text="Şifre Uzunluğu:").pack(side=tk.LEFT)
uzunluk_entry = tk.Entry(frame_uzunluk, width=5)
uzunluk_entry.pack(side=tk.LEFT)
uzunluk_entry.insert(0,"12")

# Karakter türleri
frame_secim = tk.Frame(pencere)
frame_secim.pack(pady=5)
var_buyuk = tk.BooleanVar(value=True)
var_kucuk = tk.BooleanVar(value=True)
var_rakam = tk.BooleanVar(value=True)
var_ozel = tk.BooleanVar(value=True)
for txt,var in [("Büyük Harf",var_buyuk),("Küçük Harf",var_kucuk),("Rakam",var_rakam),("Özel Karakter",var_ozel)]:
    tk.Checkbutton(frame_secim, text=txt, variable=var).pack(side=tk.LEFT,padx=5)

# Şifre ve güç
sifre_entry = tk.Entry(pencere, font=("Arial",14), width=35, justify='center')
sifre_entry.pack(pady=10)
guc_label = tk.Label(pencere, text="", font=("Arial",12))
guc_label.pack(pady=5)

# Butonlar
frame_buton = tk.Frame(pencere)
frame_buton.pack(pady=10)
for txt,cmd in [("Şifre Oluştur",sifre_olustur),("Kopyala",kopyala),("Temizle",temizle)]:
    tk.Button(frame_buton, text=txt, command=cmd, width=15).pack(side=tk.LEFT,padx=5)

pencere.mainloop()
