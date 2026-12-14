
import tkinter as tk
import config


class AirMouseDashboard:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("Air Mouse Control Panel")
        self.root.geometry("420x700+800-30")
        self.root.minsize(380, 650)
        self.root.configure(bg="#171B22")

        self.settings = config.SETTINGS
        self.variables = {}
        self.value_labels = {}

        self.bg = "#171B22"
        self.panel = "#242C38"
        self.blue = "#60A5FA"
        self.white = "#F1F5F9"
        self.grey = "#9CA3AF"

        self.running = True

        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self._build_interface()

    # INTERFACE

    def _build_interface(self):

        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=22, pady=(22, 12))

        tk.Label(
            header,
            text="AIR MOUSE",
            font=("Segoe UI", 21, "bold"),
            fg=self.white,
            bg=self.bg
        ).pack(anchor="w")

        tk.Label(
            header,
            text="VISION CONTROL PANEL",
            font=("Segoe UI", 9),
            fg=self.blue,
            bg=self.bg
        ).pack(anchor="w", pady=(3, 0))

        status_panel = tk.Frame(
            self.root,
            bg=self.panel,
            padx=15,
            pady=12
        )
        status_panel.pack(fill="x", padx=20, pady=10)

        tk.Label(
            status_panel,
            text="SYSTEM STATUS",
            font=("Segoe UI", 10, "bold"),
            fg=self.white,
            bg=self.panel
        ).pack(anchor="w")

        tk.Label(
            status_panel,
            text="Dashboard connected",
            font=("Segoe UI", 10),
            fg=self.blue,
            bg=self.panel
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            self.root,
            text="CONTROL SETTINGS",
            font=("Segoe UI", 11, "bold"),
            fg=self.white,
            bg=self.bg
        ).pack(anchor="w", padx=22, pady=(16, 8))

        settings_frame = tk.Frame(self.root, bg=self.bg)
        settings_frame.pack(fill="both", expand=True, padx=20)

        controls = [
            ("smoothening", "Cursor Smoothness", 1, 20, 1),
            ("pinch_threshold", "Pinch Sensitivity", 0.02, 0.12, 0.01),
            ("release_threshold", "Release Sensitivity", 0.04, 0.18, 0.01),
            ("scroll_interval", "Scroll Interval", 0.02, 0.30, 0.01),
            ("scroll_step", "Scroll Speed (Step)", 1, 50, 1),
            ("tracking_margin", "Tracking Area (px)", 20, 250, 5)
        ]

        for name, label, minimum, maximum, resolution in controls:
            self._create_slider(
                settings_frame,
                name,
                label,
                minimum,
                maximum,
                resolution
            )

        reset_button = tk.Button(
            self.root,
            text="↻   RESET TO DEFAULTS",
            font=("Segoe UI", 11, "bold"),
            bg="#263B59",
            fg=self.white,
            activebackground="#345783",
            activeforeground=self.white,
            relief="flat",
            cursor="hand2",
            command=self.reset_defaults,
            pady=12
        )
        reset_button.pack(fill="x", padx=20, pady=(12, 8))

        tk.Label(
            self.root,
            text="AIR MOUSE  |  VERSION 1.0",
            font=("Segoe UI", 8),
            fg=self.grey,
            bg=self.bg
        ).pack(pady=(4, 12))

    # SLIDER CREATION

    def _create_slider(
        self,
        parent,
        name,
        label,
        minimum,
        maximum,
        resolution
    ):

        container = tk.Frame(
            parent,
            bg=self.panel,
            padx=12,
            pady=7
        )
        container.pack(fill="x", pady=4)

        top_row = tk.Frame(container, bg=self.panel)
        top_row.pack(fill="x")

        tk.Label(
            top_row,
            text=label,
            font=("Segoe UI", 9, "bold"),
            fg=self.white,
            bg=self.panel
        ).pack(side="left")

        value_label = tk.Label(
            top_row,
            text="",
            font=("Segoe UI", 9, "bold"),
            fg=self.blue,
            bg=self.panel
        )
        value_label.pack(side="right")

        if resolution == 1:
            variable = tk.IntVar(value=self.settings[name])
        else:
            variable = tk.DoubleVar(value=self.settings[name])

        self.variables[name] = variable
        self.value_labels[name] = value_label

        slider = tk.Scale(
            container,
            from_=minimum,
            to=maximum,
            resolution=resolution,
            orient="horizontal",
            variable=variable,
            showvalue=False,
            highlightthickness=1,
            bd=0,
            troughcolor="#4269A0",
            activebackground="#000000",
            bg=self.panel,
            fg=self.white,
            sliderrelief="flat",
            sliderlength=22,
            width=7,
            cursor="hand2",
            command=lambda value, key=name:
                self._setting_changed(key, value)
        )

        slider.pack(fill="x", pady=(3, 0))

        self._update_value_label(name, self.settings[name])

    # LIVE SETTINGS UPDATE

    def _setting_changed(self, name, value):

        if name in (
            "smoothening",
            "scroll_step",
            "tracking_margin"
        ):
            value = int(float(value))
        else:
            value = round(float(value), 2)

        self.settings[name] = value

        self._update_value_label(name, value)

    # VALUE DISPLAY

    def _update_value_label(self, name, value):

        if name in (
            "pinch_threshold",
            "release_threshold",
            "scroll_interval"
        ):
            display_value = f"{value:.2f}"
        else:
            display_value = str(value)

        self.value_labels[name].config(text=display_value)

    # RESET

    def reset_defaults(self):

        config.reset_defaults()

        for name, default_value in config.DEFAULT_SETTINGS.items():

            self.variables[name].set(default_value)

            self._update_value_label(
                name,
                default_value
            )

        print("Settings restored to defaults!")

    # DASHBOARD UPDATE

    def update(self):
        if self.running:
            self.root.update_idletasks()
            self.root.update()

    # CLOSE

    def close(self):

        self.running = False
        self.root.destroy()
