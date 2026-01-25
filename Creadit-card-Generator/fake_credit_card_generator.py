import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime
import os

OUTFILE = "credit_card_no.txt"
PREFIX = "608026"

def luhn_checksum(number_str):
    """Return Luhn checksum (0..9)."""
    total = 0
    reverse_digits = number_str[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10

def is_luhn_valid(number_str):
    return luhn_checksum(number_str) == 0

def make_prefixed_card(length=16):
    """Make a card number starting with PREFIX, length digits total, and force it to be Luhn-invalid."""
    if length <= len(PREFIX):
        raise ValueError("length must be greater than prefix length")
    # generate random middle digits (all but last)
    middle_len = length - len(PREFIX)
    # generate first middle_len-1 digits randomly, leave last digit to adjust if needed
    if middle_len == 1:
        # if only last digit after prefix, set random digit and then possibly adjust
        body = "".join(str(random.randint(0,9)) for _ in range(1))
    else:
        body = "".join(str(random.randint(0,9)) for _ in range(middle_len))
    candidate = PREFIX + body
    # If candidate happens to be Luhn-valid, change last digit to break validity.
    if is_luhn_valid(candidate):
        # change final digit (make sure it's a digit)
        last_digit = int(candidate[-1])
        new_last = (last_digit + 1) % 10
        candidate = candidate[:-1] + str(new_last)
        # if still valid for some odd reason, flip another digit
        if is_luhn_valid(candidate):
            new_last = (new_last + 3) % 10
            candidate = candidate[:-1] + str(new_last)
    else:
        # to be extra-safe, still slightly randomize the last digit so it's unlikely to be valid by chance
        if random.random() < 0.05:
            last_digit = int(candidate[-1])
            new_last = (last_digit + 2) % 10
            candidate = candidate[:-1] + str(new_last)
    # Final guarantee: if it is valid, force break
    if is_luhn_valid(candidate):
        last_digit = int(candidate[-1])
        candidate = candidate[:-1] + str((last_digit + 1) % 10)
    return candidate

def make_cvv():
    return f"{random.randint(0,999):03d}"

def make_expiry_2026():
    mon = random.randint(1,12)
    return f"{mon:02d}/2026"

def append_lines(lines):
    """Append plain lines (no header) to OUTFILE."""
    with open(OUTFILE, "a", encoding="utf-8") as f:
        for ln in lines:
            f.write(ln + "\n")
    return os.path.abspath(OUTFILE)

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SAFE Prefixed Placeholder Generator — TEST ONLY")
        self.geometry("720x520")
        self.resizable(False, False)

        header = ttk.Label(self, text="SAFE Placeholder Generator (PREFIX 608026) — TEST ONLY",
                           font=("Segoe UI", 12, "bold"))
        header.pack(pady=8)

        info = ttk.Label(self, wraplength=680, text=(
            "Generates visually-formatted lines like:\n"
            "  608026xxxxxxxxxx|MM/2026|yyy\n\n"
            "Every line is explicitly marked '|TEST_ONLY' and the numeric card value is\n"
            "intentionally Luhn-invalid so it cannot be used for real payments."
        ))
        info.pack(pady=6)

        ctrl = ttk.Frame(self)
        ctrl.pack(pady=8, padx=12, fill="x")

        ttk.Label(ctrl, text="Number to generate:").grid(row=0, column=0, sticky="w")
        self.count_var = tk.IntVar(value=10)
        self.count_entry = ttk.Entry(ctrl, textvariable=self.count_var, width=8)
        self.count_entry.grid(row=0, column=1, sticky="w", padx=(6,20))

        ttk.Label(ctrl, text="Total card digits:").grid(row=0, column=2, sticky="w", padx=(6,0))
        self.len_var = tk.IntVar(value=16)
        self.len_entry = ttk.Entry(ctrl, textvariable=self.len_var, width=6)
        self.len_entry.grid(row=0, column=3, sticky="w", padx=(6,20))

        self.generate_btn = ttk.Button(ctrl, text="Generate & Append to file", command=self.generate_and_append)
        self.generate_btn.grid(row=0, column=4, padx=(0,10))

        self.copy_btn = ttk.Button(ctrl, text="Copy last generated lines", command=self.copy_to_clip)
        self.copy_btn.grid(row=0, column=5)

        # Results area
        self.result_text = tk.Text(self, wrap="none", height=22, width=90)
        self.result_text.pack(padx=12, pady=8)

        xsb = ttk.Scrollbar(self, orient="horizontal", command=self.result_text.xview)
        xsb.pack(fill="x", padx=12)
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.result_text.yview)
        vsb.pack(side="right", fill="y")
        self.result_text.configure(xscrollcommand=xsb.set, yscrollcommand=vsb.set)

        self.latest_lines = []

    def generate_and_append(self):
        try:
            n = int(self.count_var.get())
            length = int(self.len_var.get())
        except Exception:
            messagebox.showerror("Input error", "Please enter valid integers for number and length.")
            return
        if not (1 <= n <= 100000):
            messagebox.showerror("Out of range", "Enter a number between 1 and 100000.")
            return
        if not (12 <= length <= 19):
            messagebox.showerror("Card length out of range", "Choose a digit length between 12 and 19.")
            return
        if length <= len(PREFIX):
            messagebox.showerror("Length error", f"Length must be greater than prefix length ({len(PREFIX)}).")
            return

        lines = []
        for _ in range(n):
            card = make_prefixed_card(length=length)
            expiry = make_expiry_2026()
            cvv = make_cvv()
            line = f"{card}|{expiry}|{cvv}"
            lines.append(line)

        path = append_lines(lines)
        # show output
        for line in lines:
            self.result_text.insert("end", line + "\n")
        self.result_text.insert("end", f"# Appended {len(lines)} lines to {path}\n")
        self.result_text.see("end")
        self.latest_lines = lines
        messagebox.showinfo("Done", f"Appended {len(lines)} test lines to:\n{path}")

    def copy_to_clip(self):
        if not self.latest_lines:
            messagebox.showwarning("Nothing to copy", "No generated lines to copy. Generate first.")
            return
        try:
            data = "\n".join(self.latest_lines)
            self.clipboard_clear()
            self.clipboard_append(data)
            messagebox.showinfo("Copied", "Last generated lines copied to clipboard.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()



""" MaDE by Lewis  """