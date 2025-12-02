import tkinter as tk
from tkinter import messagebox, ttk

# ==============================
# OOP 1 : CLASS DASAR
# ==============================
class AlatListrik:
    def __init__(self, nama, daya):
        self.nama = nama
        self.daya = daya  # Watt

    def info(self):
        return f"{self.nama} - {self.daya} W"


# ==============================
# OOP 2 : INHERITANCE
# ==============================
class AlatDenganDurasi(AlatListrik):
    def __init__(self, nama, daya, durasi):
        super().__init__(nama, daya)
        self.durasi = durasi  # jam

    def konsumsi(self):
        return self.daya * self.durasi  # Wh

    def info(self):
        return f"{self.nama} - {self.daya}W x {self.durasi} jam = {self.konsumsi()} Wh"


# ==============================
# STACK & QUEUE
# ==============================
histori_stack = []       # untuk undo
antrian_queue = []       # untuk pengecekan alat berikutnya


# ==============================
# Program GUI
# ==============================
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Monitoring Konsumsi Listrik Rumah")
        self.root.configure(bg="#b7f7b0")  # hijau muda

        # List penyimpanan alat
        self.daftar_alat = []

        # Frame input
        frm_input = tk.LabelFrame(root, text="Input Alat Listrik", bg="#b7f7b0", fg="black")
        frm_input.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_input, text="Nama Alat", bg="#b7f7b0").grid(row=0, column=0)
        self.ent_nama = tk.Entry(frm_input)
        self.ent_nama.grid(row=0, column=1)

        tk.Label(frm_input, text="Daya (Watt)", bg="#b7f7b0").grid(row=1, column=0)
        self.ent_daya = tk.Entry(frm_input)
        self.ent_daya.grid(row=1, column=1)

        tk.Label(frm_input, text="Durasi (Jam)", bg="#b7f7b0").grid(row=2, column=0)
        self.ent_durasi = tk.Entry(frm_input)
        self.ent_durasi.grid(row=2, column=1)

        tk.Button(
            frm_input, 
            text="Tambah", 
            command=self.tambah_alat,
            bg="#4CAF50", fg="white", activebackground="#45a049"
        ).grid(row=3, column=0, columnspan=2, pady=5)

        # Tabel
        style = ttk.Style()
        style.configure("Treeview.Heading", background="#4CAF50", foreground="black")  # header hijau
        style.configure("Treeview", background="#e8ffe4", fieldbackground="#131312")    # isi hijau lembut

        self.tree = ttk.Treeview(root, columns=("nama", "daya", "durasi", "konsumsi"), show="headings")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        for col in ("nama", "daya", "durasi", "konsumsi"):
            self.tree.heading(col, text=col.capitalize())

        # Tombol operasi
        frm_btn = tk.Frame(root, bg="#b7f7b0")
        frm_btn.pack(pady=10)

        tk.Button(
            frm_btn, text="Hitung Total Konsumsi", command=self.hitung_total,
            bg="#4CAF50", fg="white", activebackground="#45a049"
        ).pack(side="left", padx=5)

        tk.Button(
            frm_btn, text="Undo", command=self.undo,
            bg="#4CAF50", fg="white", activebackground="#45a049"
        ).pack(side="left", padx=5)

        tk.Button(
            frm_btn, text="Panggil Antrian", command=self.panggil_antrian,
            bg="#4CAF50", fg="white", activebackground="#45a049"
        ).pack(side="left", padx=5)

    # ==============================
    # FUNCTION & METHOD
    # ==============================
    def tambah_alat(self):
        nama = self.ent_nama.get()
        try:
            daya = int(self.ent_daya.get())
            durasi = float(self.ent_durasi.get())
        except:
            messagebox.showerror("Error", "Input daya/durasi harus angka!")
            return

        alat = AlatDenganDurasi(nama, daya, durasi)

        # Tambah ke daftar
        self.daftar_alat.append(alat)

        # Push ke stack histori
        histori_stack.append(alat)

        # Push ke queue antrian
        antrian_queue.append(alat)

        self.tree.insert("", "end", values=(alat.nama, alat.daya, alat.durasi, alat.konsumsi()))

        # Clear input
        self.ent_nama.delete(0, tk.END)
        self.ent_daya.delete(0, tk.END)
        self.ent_durasi.delete(0, tk.END)

    def hitung_total(self):
        total = 0
        for alat in self.daftar_alat:   # perulangan
            total += alat.konsumsi()
        messagebox.showinfo("Total", f"Total Konsumsi Listrik: {total} Wh")

    def undo(self):
        if not histori_stack:
            messagebox.showwarning("Undo", "Tidak ada data untuk di-undo!")
            return

        alat = histori_stack.pop()
        if alat in self.daftar_alat:
            self.daftar_alat.remove(alat)

        # Hapus dari antrian jika ada
        if alat in antrian_queue:
            antrian_queue.remove(alat)

        # Hapus dari tabel
        for row in self.tree.get_children():
            if self.tree.item(row)["values"][0] == alat.nama:
                self.tree.delete(row)
                break

        messagebox.showinfo("Undo", f"Data {alat.nama} berhasil dihapus.")

    def panggil_antrian(self):
        if not antrian_queue:
            messagebox.showinfo("Antrian", "Tidak ada antrian.")
            return
        
        alat = antrian_queue.pop(0)
        messagebox.showinfo("Antrian", f"Memproses alat: {alat.info()}")


# ==============================
# MAIN PROGRAM
# ==============================
root = tk.Tk()
app = App(root)
root.mainloop()
