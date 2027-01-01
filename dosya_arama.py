import os
from pathlib import Path


MAX_RESULTS = 500


def find_files(root, query, max_results=MAX_RESULTS):
    """Search file names under a selected directory without following symlinks."""
    directory = Path(root)
    if not directory.is_dir():
        raise NotADirectoryError("Geçerli bir klasör seçin.")
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Arama metni boş olamaz.")
    if len(query) > 255:
        raise ValueError("Arama metni en fazla 255 karakter olabilir.")
    if isinstance(max_results, bool) or not isinstance(max_results, int) or not 1 <= max_results <= MAX_RESULTS:
        raise ValueError(f"Sonuç sınırı 1 ile {MAX_RESULTS} arasında olmalıdır.")

    needle = query.strip().casefold()
    matches = []
    for current_root, directories, filenames in os.walk(directory, followlinks=False):
        directories[:] = [
            name for name in directories
            if not (Path(current_root) / name).is_symlink()
        ]
        for filename in filenames:
            candidate = Path(current_root) / filename
            if needle in filename.casefold() and not candidate.is_symlink():
                matches.append(candidate)
                if len(matches) >= max_results:
                    return matches
    return matches


def run_app():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("Dosya Arama")
    root.geometry("700x480")

    selected_directory = tk.StringVar()
    query = tk.StringVar()
    toolbar = ttk.Frame(root, padding=12)
    toolbar.pack(fill="x")
    ttk.Label(toolbar, text="Klasör").grid(row=0, column=0, sticky="w")
    ttk.Entry(toolbar, textvariable=selected_directory, width=56).grid(row=0, column=1, sticky="ew", padx=6)

    def choose_directory():
        chosen = filedialog.askdirectory(title="Aranacak klasörü seç")
        if chosen:
            selected_directory.set(chosen)

    ttk.Button(toolbar, text="Gözat", command=choose_directory).grid(row=0, column=2)
    ttk.Label(toolbar, text="Dosya adında ara").grid(row=1, column=0, sticky="w", pady=(10, 0))
    ttk.Entry(toolbar, textvariable=query, width=40).grid(row=1, column=1, sticky="ew", padx=6, pady=(10, 0))
    toolbar.columnconfigure(1, weight=1)

    output = tk.Listbox(root)
    output.pack(fill="both", expand=True, padx=12, pady=8)
    status = ttk.Label(root, text="Bir klasör seçin ve dosya adı girin.")
    status.pack(fill="x", padx=12, pady=(0, 10))

    def search():
        try:
            results = find_files(selected_directory.get(), query.get())
        except (OSError, ValueError) as exc:
            messagebox.showerror("Arama yapılamadı", str(exc))
            return
        output.delete(0, tk.END)
        for result in results:
            output.insert(tk.END, str(result))
        status.config(text=f"{len(results)} sonuç gösteriliyor (en fazla {MAX_RESULTS}).")

    ttk.Button(toolbar, text="Ara", command=search).grid(row=1, column=2, pady=(10, 0))
    root.mainloop()


if __name__ == "__main__":
    run_app()
