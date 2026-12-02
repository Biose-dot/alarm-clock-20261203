import os

# ENTRY adalah excuse satu baris yang diucapkan alarm clock:
# alarm berbunyi jam 6, dilempar bantal oleh pemilik, lalu pemilik
# justru minta maaf ke bantal dan kembali tidur.
# Harus tetap dalam gate 1-100 karakter.
ENTRY = "I rang at 6. You threw a pillow at me, apologized to the pillow, and went back to sleep."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # ENTRY ditulis apa adanya ke entry.txt di dalam MAKEFUN_OUTPUT_DIR
    # (fallback /output), karena grader berjalan dari CWD read-only
    # sehingga path output wajib dari environment.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
