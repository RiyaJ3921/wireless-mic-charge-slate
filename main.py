
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

# ==========================================
# WIRELESS MIC CHARGE SLATE
# Theatre Microphone Battery Management
# ==========================================

BG = "#071426"
PANEL = "#102442"
CARD = "#153254"
CYAN = "#20D9E8"
WHITE = "#F1F7FF"
MUTED = "#9DB2CC"
GREEN = "#32D583"
YELLOW = "#FBBF24"
RED = "#FF5B65"


class WirelessMicChargeSlate:

    def __init__(self, root):
        self.root = root
        self.root.title("Wireless Mic Charge Slate")
        self.root.geometry("1100x750")
        self.root.minsize(850, 620)
        self.root.configure(bg=BG)

        self.microphones = [
            {"name": "MIC-01", "battery": 95},
            {"name": "MIC-02", "battery": 72},
            {"name": "MIC-03", "battery": 38},
            {"name": "MIC-04", "battery": 15},
        ]

        self.create_styles()
        self.create_header()
        self.create_dashboard()
        self.create_controls()
        self.create_mic_area()
        self.refresh_dashboard()

    # --------------------------------------
    # STYLES
    # --------------------------------------

    def create_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Mic.Horizontal.TProgressbar",
            troughcolor="#263E5C",
            background=CYAN,
            thickness=14,
            bordercolor="#263E5C",
            lightcolor=CYAN,
            darkcolor=CYAN
        )

    # --------------------------------------
    # HEADER
    # --------------------------------------

    def create_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=30, pady=(25, 10))

        tk.Label(
            header,
            text="WIRELESS MIC CHARGE SLATE",
            font=("Segoe UI", 25, "bold"),
            fg=CYAN,
            bg=BG
        ).pack(anchor="w")

        tk.Label(
            header,
            text="THEATRE MICROPHONE BATTERY MANAGEMENT SYSTEM",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=BG
        ).pack(anchor="w", pady=5)

    # --------------------------------------
    # DASHBOARD SUMMARY
    # --------------------------------------

    def create_dashboard(self):
        self.dashboard = tk.Frame(self.root, bg=BG)
        self.dashboard.pack(fill="x", padx=30, pady=15)

        self.total_label = self.create_stat(
            self.dashboard, "TOTAL MICROPHONES", "0"
        )

        self.good_label = self.create_stat(
            self.dashboard, "GOOD BATTERY", "0"
        )

        self.medium_label = self.create_stat(
            self.dashboard, "MEDIUM BATTERY", "0"
        )

        self.low_label = self.create_stat(
            self.dashboard, "LOW BATTERY", "0"
        )

    def create_stat(self, parent, title, value):
        card = tk.Frame(
            parent,
            bg=PANEL,
            padx=15,
            pady=15,
            highlightbackground="#244568",
            highlightthickness=1
        )
        card.pack(side="left", fill="both", expand=True, padx=5)

        tk.Label(
            card,
            text=title,
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        label = tk.Label(
            card,
            text=value,
            bg=PANEL,
            fg=CYAN,
            font=("Segoe UI", 23, "bold")
        )
        label.pack(anchor="w", pady=(5, 0))

        return label

    # --------------------------------------
    # CONTROL BUTTONS
    # --------------------------------------

    def create_controls(self):
        panel = tk.Frame(self.root, bg=PANEL, padx=15, pady=15)
        panel.pack(fill="x", padx=30, pady=10)

        tk.Label(
            panel,
            text="MICROPHONE CONTROLS",
            bg=PANEL,
            fg=CYAN,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=(0, 12))

        buttons = [
            ("+ ADD MICROPHONE", self.add_microphone, CYAN),
            ("UPDATE BATTERY", self.update_battery, GREEN),
            ("REMOVE MICROPHONE", self.remove_microphone, RED),
            ("RESET ALL", self.reset_all, YELLOW)
        ]

        for text, command, color in buttons:
            tk.Button(
                panel,
                text=text,
                command=command,
                bg=color,
                fg=BG,
                activebackground=WHITE,
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                cursor="hand2",
                padx=14,
                pady=9
            ).pack(side="left", padx=(0, 10))

    # --------------------------------------
    # MICROPHONE DISPLAY
    # --------------------------------------

    def create_mic_area(self):
        container = tk.Frame(self.root, bg=BG)
        container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(10, 20)
        )

        heading = tk.Frame(container, bg=BG)
        heading.pack(fill="x", pady=(0, 12))

        tk.Label(
            heading,
            text="MICROPHONE BATTERY STATUS",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 15, "bold")
        ).pack(side="left")

        tk.Label(
            heading,
            text="LIVE DASHBOARD",
            bg=BG,
            fg=CYAN,
            font=("Segoe UI", 9, "bold")
        ).pack(side="right")

        # Scrollable microphone cards
        canvas = tk.Canvas(
            container,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=canvas.yview
        )

        self.mic_frame = tk.Frame(canvas, bg=BG)

        self.mic_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=self.mic_frame,
            anchor="nw"
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                canvas_window,
                width=event.width
            )
        )

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse wheel scrolling
        def scroll(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)), "units"
            )

        canvas.bind_all("<MouseWheel>", scroll)

    # --------------------------------------
    # BATTERY STATUS
    # --------------------------------------

    def get_status(self, battery):
        if battery >= 70:
            return "GOOD", GREEN

        elif battery >= 30:
            return "MEDIUM", YELLOW

        return "LOW - CHARGE REQUIRED", RED

    # --------------------------------------
    # REFRESH DASHBOARD
    # --------------------------------------

    def refresh_dashboard(self):

        for widget in self.mic_frame.winfo_children():
            widget.destroy()

        good = 0
        medium = 0
        low = 0

        for mic in self.microphones:
            battery = mic["battery"]

            if battery >= 70:
                good += 1
            elif battery >= 30:
                medium += 1
            else:
                low += 1

            status, color = self.get_status(battery)

            card = tk.Frame(
                self.mic_frame,
                bg=CARD,
                padx=20,
                pady=15,
                highlightbackground="#244568",
                highlightthickness=1
            )

            card.pack(fill="x", pady=7, padx=5)

            top = tk.Frame(card, bg=CARD)
            top.pack(fill="x")

            tk.Label(
                top,
                text=mic["name"],
                bg=CARD,
                fg=WHITE,
                font=("Segoe UI", 13, "bold")
            ).pack(side="left")

            tk.Label(
                top,
                text=status,
                bg=CARD,
                fg=color,
                font=("Segoe UI", 10, "bold")
            ).pack(side="right")

            progress = ttk.Progressbar(
                card,
                style="Mic.Horizontal.TProgressbar",
                maximum=100,
                value=battery
            )
            progress.pack(fill="x", pady=12)

            bottom = tk.Frame(card, bg=CARD)
            bottom.pack(fill="x")

            tk.Label(
                bottom,
                text=f"Battery Level: {battery}%",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 10)
            ).pack(side="left")

            tk.Label(
                bottom,
                text=self.battery_message(battery),
                bg=CARD,
                fg=color,
                font=("Segoe UI", 9)
            ).pack(side="right")

        self.total_label.config(text=str(len(self.microphones)))
        self.good_label.config(text=str(good))
        self.medium_label.config(text=str(medium))
        self.low_label.config(text=str(low))

    def battery_message(self, battery):
        if battery >= 70:
            return "Ready for performance"

        elif battery >= 30:
            return "Monitor battery"

        return "Connect to charger"

    # --------------------------------------
    # ADD MICROPHONE
    # --------------------------------------

    def add_microphone(self):

        name = simpledialog.askstring(
            "Add Microphone",
            "Enter microphone name:",
            parent=self.root
        )

        if name is None:
            return

        name = name.strip()

        if not name:
            messagebox.showwarning(
                "Invalid Name",
                "Please enter a microphone name."
            )
            return

        if any(mic["name"].lower() == name.lower()
               for mic in self.microphones):
            messagebox.showwarning(
                "Duplicate Microphone",
                "This microphone already exists."
            )
            return

        battery = simpledialog.askinteger(
            "Battery Level",
            "Enter battery percentage (0-100):",
            minvalue=0,
            maxvalue=100,
            parent=self.root
        )

        if battery is None:
            return

        self.microphones.append({
            "name": name,
            "battery": battery
        })

        self.refresh_dashboard()

        messagebox.showinfo(
            "Success",
            f"{name} added successfully!"
        )

    # --------------------------------------
    # UPDATE BATTERY
    # --------------------------------------

    def update_battery(self):

        if not self.microphones:
            messagebox.showwarning(
                "No Microphones",
                "Add a microphone first."
            )
            return

        names = [mic["name"] for mic in self.microphones]

        selected = simpledialog.askstring(
            "Update Battery",
            "Enter microphone name:\n" + ", ".join(names),
            parent=self.root
        )

        if selected is None:
            return

        mic = next(
            (m for m in self.microphones
             if m["name"].lower() == selected.strip().lower()),
            None
        )

        if mic is None:
            messagebox.showerror(
                "Not Found",
                "Microphone not found."
            )
            return

        battery = simpledialog.askinteger(
            "Update Battery",
            f"Enter new battery level for {mic['name']} (0-100):",
            minvalue=0,
            maxvalue=100,
            parent=self.root
        )

        if battery is None:
            return

        mic["battery"] = battery

        self.refresh_dashboard()

        messagebox.showinfo(
            "Updated",
            f"{mic['name']} battery updated to {battery}%."
        )

    # --------------------------------------
    # REMOVE MICROPHONE
    # --------------------------------------

    def remove_microphone(self):

        if not self.microphones:
            messagebox.showwarning(
                "No Microphones",
                "There are no microphones to remove."
            )
            return

        names = [mic["name"] for mic in self.microphones]

        selected = simpledialog.askstring(
            "Remove Microphone",
            "Enter microphone name:\n" + ", ".join(names),
            parent=self.root
        )

        if selected is None:
            return

        mic = next(
            (m for m in self.microphones
             if m["name"].lower() == selected.strip().lower()),
            None
        )

        if mic is None:
            messagebox.showerror(
                "Not Found",
                "Microphone not found."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Removal",
            f"Remove {mic['name']}?"
        )

        if confirm:
            self.microphones.remove(mic)
            self.refresh_dashboard()

    # --------------------------------------
    # RESET ALL MICROPHONES
    # --------------------------------------

    def reset_all(self):

        confirm = messagebox.askyesno(
            "Reset Dashboard",
            "Restore all microphones to their original sample values?"
        )

        if confirm:
            self.microphones = [
                {"name": "MIC-01", "battery": 95},
                {"name": "MIC-02", "battery": 72},
                {"name": "MIC-03", "battery": 38},
                {"name": "MIC-04", "battery": 15},
            ]

            self.refresh_dashboard()

            messagebox.showinfo(
                "Reset Complete",
                "Microphone dashboard has been reset."
            )


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()
    app = WirelessMicChargeSlate(root)
    root.mainloop()
