import tkinter as tk
from tkinter import messagebox

MAX_VAL = 9_999_999
FONT_LABEL = ("Arial", 11)
FONT_ENTRY = ("Arial", 11)
FONT_NAME = ("Arial", 9)


def parse_positive_int(s: str) -> int:
    """Pozitív egész szám beolvasása és ellenőrzése."""
    s = s.strip()
    value = int(s)
    if value <= 0:
        raise ValueError("csak pozitív egész (>= 1)")
    if value > MAX_VAL:
        raise ValueError(f"legfeljebb {MAX_VAL}")
    return value


def beolvas_pont_from_entries(ex: tk.Entry, ey: tk.Entry, nev: str):
    """Két entryből beolvassa az adott pont koordinátáit."""
    try:
        x = parse_positive_int(ex.get())
        y = parse_positive_int(ey.get())
        return x, y
    except ValueError as e:
        raise ValueError(f"{nev} pont hibás: {e}.")


def haromszog_terulet_shoelace(A, B, C) -> float:
    """Shoelace-formula háromszög területére."""
    xA, yA = A
    xB, yB = B
    xC, yC = C
    det = (xA * yB + xB * yC + xC * yA) - (yA * xB + yB * xC + yC * xA)
    return abs(det) / 2.0


def egyenes_egyenlet(P, Q) -> str:
    """Két pont alapján visszaadja az egyenes egyenletét."""
    x1, y1 = P
    x2, y2 = Q

    if x1 == x2:
        return f"x = {x1}"

    m = (y2 - y1) / (x2 - x1)
    b = y1 - m * x1

    def fmt(v: float) -> str:
        """Formázás: egész értéket egésznek írunk ki, különben 6 tizedesre."""
        if abs(v - round(v)) < 1e-12:
            return str(int(round(v)))
        return f"{v:.6f}".rstrip("0").rstrip(".")

    sign = "+" if b >= 0 else "-"
    return f"y = {fmt(m)}*x {sign} {fmt(abs(b))}"


def kollinearitas_magyarazat(A, B, C) -> str:
    """Magyarázat arra, ha a három pont egyvonalban vagy duplikált."""
    duplicates = []

    if A == B:
        duplicates.append("A és B azonos")
    if B == C:
        duplicates.append("B és C azonos")
    if A == C:
        duplicates.append("A és C azonos")

    if duplicates:
        pts = [A, B, C]
        uniq = []
        for p in pts:
            if p not in uniq:
                uniq.append(p)

        if len(uniq) == 1:
            x, y = uniq[0]
            line = f"x = {x} (minden pont {uniq[0]})"
        else:
            line = egyenes_egyenlet(uniq[0], uniq[1])

        return (f"Figyelem: {', '.join(duplicates)}. "
                f"Emiatt a három pont nem határoz meg területet. "
                f"Egyenes: {line}.")

    lineAB = egyenes_egyenlet(A, B)
    return (f"A, B és C pontok egy egyenesbe esnek. Az egyenes: {lineAB}. "
            f"A C pont is ezen az egyenesen található → terület = 0.")


class App(tk.Tk):
    """Háromszög területszámító alkalmazás."""

    def __init__(self):
        super().__init__()
        self.title("Háromszög területszámítás")
        self._build_ui()

    def _build_ui(self):
        labels = [
            "A pont X koordináta (1–9 999 999):",
            "A pont Y koordináta (1–9 999 999):",
            "B pont X koordináta (1–9 999 999):",
            "B pont Y koordináta (1–9 999 999):",
            "C pont X koordináta (1–9 999 999):",
            "C pont Y koordináta (1–9 999 999):",
        ]
        self.entries = []

        for i, text in enumerate(labels):
            tk.Label(self, text=text, font=FONT_LABEL).grid(
                row=i, column=0, padx=8, pady=4, sticky="w"
            )
            entry = tk.Entry(self, font=FONT_ENTRY)
            entry.grid(row=i, column=1, padx=8, pady=4)
            self.entries.append(entry)

        btn_frame = tk.Frame(self)
        btn_frame.grid(row=len(labels), column=0, columnspan=2, pady=(8, 4))

        tk.Button(btn_frame, text="Számítás", command=self.on_calc).grid(
            row=0, column=0, padx=6
        )
        tk.Button(btn_frame, text="Törlés", command=self.on_clear).grid(
            row=0, column=1, padx=6
        )

        self.msg_var = tk.StringVar(value="")
        tk.Label(self, textvariable=self.msg_var, font=FONT_LABEL, fg="#004085").grid(
            row=len(labels) + 1, column=0, columnspan=2, padx=8, pady=6, sticky="w"
        )

        tk.Label(self, text="Készítette: Implom Simon", font=FONT_NAME).grid(
            row=len(labels) + 2, column=1, sticky="e", pady=6
        )

    def on_clear(self):
        """Entry-k törlése."""
        for e in self.entries:
            e.delete(0, tk.END)
        self.msg_var.set("")

    def on_calc(self):
        """Számítás gomb eseménykezelő."""
        try:
            A = beolvas_pont_from_entries(self.entries[0], self.entries[1], "A")
            B = beolvas_pont_from_entries(self.entries[2], self.entries[3], "B")
            C = beolvas_pont_from_entries(self.entries[4], self.entries[5], "C")
        except ValueError as err:
            messagebox.showerror("Beviteli hiba", str(err))
            self.msg_var.set(str(err))
            return

        area = haromszog_terulet_shoelace(A, B, C)

        if area == 0.0:
            explanation = kollinearitas_magyarazat(A, B, C)
            self.msg_var.set(
                f"A megadott pontok: A={A}, B={B}, C={C}.\n{explanation}"
            )
        else:
            self.msg_var.set(
                f"A megadott pontok: A={A}, B={B}, C={C}. "
                f"Háromszög területe: {area}"
            )

if __name__ == "__main__":
    app = App()
    app.mainloop()
