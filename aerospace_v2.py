import tkinter as tk
from tkinter import ttk, messagebox
import math
import webbrowser
import os
import pathlib
import threading
import numpy as np

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None


class AeroSimAppAI:
    def __init__(self, root):
        self.root = root
        self.root.title("AeroSim Enterprise AI — Dynamic Engineering Suite")
        self.root.geometry("1280x820")
        self.root.configure(bg="#1e1e2e")

        # Material Specs
        self.materials = {
            "Aluminum 6061-T6": {"E": 68.9e9, "yield": 276e6, "density": 2700},
            "Titanium Ti-6Al-4V": {"E": 113.8e9, "yield": 880e6, "density": 4430},
            "Carbon Fiber Composite": {"E": 150.0e9, "yield": 900e6, "density": 1600},
            "Stainless Steel 304": {"E": 193.0e9, "yield": 215e6, "density": 8000}
        }

        # Flight Presets
        self.presets = {
            "Subsonic Training Flight": {"v": 150.0, "alt": 1000.0},
            "Supersonic Dash": {"v": 600.0, "alt": 12000.0},
            "Atmospheric Re-entry": {"v": 800.0, "alt": 20000.0}
        }

        # Control Variables
        self.mat_var = tk.StringVar(value="Aluminum 6061-T6")
        self.velocity_var = tk.DoubleVar(value=250.0)
        self.altitude_var = tk.DoubleVar(value=3000.0)
        self.preset_var = tk.StringVar(value="Select Preset...")

        self.colorbar = None

        self.configure_styles()
        self.build_ui()
        self.init_matplotlib_figure()
        
        # Initial render call
        self.root.after(100, self.calculate_and_render)

    def configure_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TFrame", background="#1e1e2e")
        self.style.configure("TLabel", background="#1e1e2e", foreground="#cdd6f4", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"), foreground="#89b4fa")
        self.style.configure("TButton", font=("Segoe UI", 10, "bold"), background="#89b4fa", foreground="#11111b")
        self.style.map("TButton", background=[("active", "#b4befe")])
        self.style.configure("TNotebook", background="#1e1e2e", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#313244", foreground="#cdd6f4", padding=[12, 6])
        self.style.map("TNotebook.Tab", background=[("selected", "#45475a")], foreground=[("selected", "#89b4fa")])

    def build_ui(self):
        self.root.columnconfigure(0, weight=0, minsize=320)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        # LEFT SIDEBAR
        sidebar = ttk.Frame(self.root, padding=15)
        sidebar.grid(row=0, column=0, sticky="nsew")

        ttk.Label(sidebar, text="⚙️ Flight & Geometry Controls", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 10))

        ttk.Label(sidebar, text="Flight Preset Scenarios:").pack(anchor=tk.W)
        preset_cb = ttk.Combobox(sidebar, textvariable=self.preset_var, values=list(self.presets.keys()), state="readonly")
        preset_cb.pack(fill=tk.X, pady=(0, 10))
        preset_cb.bind("<<ComboboxSelected>>", self.apply_preset)

        ttk.Label(sidebar, text="Material Selection:").pack(anchor=tk.W)
        mat_dropdown = ttk.Combobox(sidebar, textvariable=self.mat_var, values=list(self.materials.keys()), state="readonly")
        mat_dropdown.pack(fill=tk.X, pady=(0, 10))
        mat_dropdown.bind("<<ComboboxSelected>>", self.on_parameter_change)

        ttk.Label(sidebar, text="Flight Velocity (m/s):").pack(anchor=tk.W)
        v_scale = ttk.Scale(sidebar, from_=50, to=800, variable=self.velocity_var, command=self.on_parameter_change)
        v_scale.pack(fill=tk.X)
        self.v_label = ttk.Label(sidebar, text="250 m/s")
        self.v_label.pack(anchor=tk.E, pady=(0, 10))

        ttk.Label(sidebar, text="Altitude (m):").pack(anchor=tk.W)
        a_scale = ttk.Scale(sidebar, from_=0, to=20000, variable=self.altitude_var, command=self.on_parameter_change)
        a_scale.pack(fill=tk.X)
        self.a_label = ttk.Label(sidebar, text="3000 m")
        self.a_label.pack(anchor=tk.E, pady=(0, 10))

        ttk.Separator(sidebar, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)

        btn_opt = ttk.Button(sidebar, text="✨ AI Auto-Optimize Material", command=self.ai_auto_optimize)
        btn_opt.pack(fill=tk.X, pady=5)

        self.metrics_frame = ttk.Frame(sidebar, padding=10)
        self.metrics_frame.pack(fill=tk.X, pady=10)

        self.lbl_q = ttk.Label(self.metrics_frame, text="Dynamic Press (q): --")
        self.lbl_q.pack(anchor=tk.W, pady=2)

        self.lbl_stress = ttk.Label(self.metrics_frame, text="Von Mises Stress: --")
        self.lbl_stress.pack(anchor=tk.W, pady=2)

        self.lbl_fos = ttk.Label(self.metrics_frame, text="Factor of Safety: --")
        self.lbl_fos.pack(anchor=tk.W, pady=2)

        ttk.Button(sidebar, text="📄 Export PDF Report", command=self.export_html_report).pack(fill=tk.X, side=tk.BOTTOM, pady=5)

        # RIGHT WORKSPACE / NOTEBOOK
        self.notebook = ttk.Notebook(self.root)
        self.notebook.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # TAB 1: FEA
        self.tab_fem = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_fem, text="🛡️ Smooth FEA Stress Map")

        # TAB 2: CFD
        self.tab_cfd = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_cfd, text="💨 Aerodynamic Flow Field")
        self.canvas_cfd = tk.Canvas(self.tab_cfd, bg="#11111b", highlightthickness=0)
        self.canvas_cfd.pack(fill=tk.BOTH, expand=True)

        # TAB 3: AI Co-Pilot
        self.tab_ai = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_ai, text="🤖 AI Chief Engineer Co-Pilot")
        self.build_ai_tab()

    def build_ai_tab(self):
        frame = ttk.Frame(self.tab_ai, padding=15)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="🤖 Live Structural & Aerodynamic AI Diagnostic", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 10))

        self.ai_text = tk.Text(
            frame, bg="#11111b", fg="#a6e3a1", font=("Consolas", 11),
            wrap=tk.WORD, borderwidth=0, padx=10, pady=10
        )
        self.ai_text.pack(fill=tk.BOTH, expand=True, pady=5)

        btn_voice = ttk.Button(frame, text="🔊 Speak AI Diagnostic Summary", command=self.speak_ai_summary)
        btn_voice.pack(anchor=tk.E, pady=5)

    def init_matplotlib_figure(self):
        self.fig, self.ax = plt.subplots(figsize=(8, 6), facecolor='#1e1e2e')
        self.fig.tight_layout(pad=3.0)
        self.canvas_matplotlib = FigureCanvasTkAgg(self.fig, master=self.tab_fem)
        widget = self.canvas_matplotlib.get_tk_widget()
        widget.pack(fill=tk.BOTH, expand=True)

    def apply_preset(self, event=None):
        p_name = self.preset_var.get()
        if p_name in self.presets:
            p = self.presets[p_name]
            self.velocity_var.set(p["v"])
            self.altitude_var.set(p["alt"])
            self.calculate_and_render()

    def on_parameter_change(self, *args):
        self.calculate_and_render()

    def calculate_and_render(self):
        try:
            v = float(self.velocity_var.get())
            alt = float(self.altitude_var.get())
            mat_name = self.mat_var.get()
            mat = self.materials[mat_name]
        except Exception:
            return

        self.v_label.config(text=f"{v:.0f} m/s")
        self.a_label.config(text=f"{alt:.0f} m")

        # Physics Calculations
        rho = 1.225 * math.exp(-alt / 8500.0)
        q_dyn = 0.5 * rho * (v ** 2)
        mach = v / 340.0

        fin_area = 0.012
        aero_force = q_dyn * fin_area * 1.2
        span = 0.12
        thickness = 0.006
        moment = aero_force * (span / 2.0)
        section_modulus = (0.150 * (thickness ** 2)) / 6.0
        max_stress = moment / section_modulus
        fos = mat["yield"] / max_stress if max_stress > 0 else 999.0

        # Sidebar Metrics
        self.lbl_q.config(text=f"Dynamic Press (q): {q_dyn/1000:.2f} kPa")
        self.lbl_stress.config(text=f"Von Mises Stress: {max_stress/1e6:.2f} MPa")

        if fos >= 1.5:
            self.lbl_fos.config(text=f"Factor of Safety: {fos:.2f} (SAFE)", foreground="#a6e3a1")
        else:
            self.lbl_fos.config(text=f"Factor of Safety: {fos:.2f} (CRITICAL)", foreground="#f38ba8")

        self.sim_data = {
            "material": mat_name, "velocity": v, "altitude": alt, "mach": mach,
            "q_dyn": q_dyn, "force": aero_force, "stress": max_stress, "fos": fos
        }

        self.render_smooth_fem(max_stress)
        self.draw_cfd_vectors(v)
        self.generate_ai_copilot_analysis()

    def render_smooth_fem(self, peak_stress):
        self.ax.clear()
        self.ax.set_facecolor('#11111b')

        # 2D Grid Setup for Structural Stress Distribution
        x = np.linspace(0, 15, 100)  # Spanwise (cm)
        y = np.linspace(0, 12, 100)  # Chordwise (cm)
        X, Y = np.meshgrid(x, y)

        # Stress Math Formula across Structural Surface
        peak_mpa = max(peak_stress / 1e6, 0.1)
        Z = peak_mpa * (1.0 - (Y / 12.0)**0.7) * (0.8 + 0.4 * (X / 15.0))

        # Filled Contour Plot
        contour = self.ax.contourf(X, Y, Z, levels=30, cmap='inferno')

        # Colorbar configuration
        if self.colorbar:
            try:
                self.colorbar.remove()
            except Exception:
                pass
        self.colorbar = self.fig.colorbar(contour, ax=self.ax)
        self.colorbar.set_label("Von Mises Stress (MPa)", color="#cdd6f4")
        self.colorbar.ax.yaxis.set_tick_params(color="#cdd6f4")
        plt.setp(plt.getp(self.colorbar.ax.axes, 'yticklabels'), color="#cdd6f4")

        self.ax.set_title("Finite Element Stress Analysis Heatmap", color='#89b4fa', fontsize=12, fontweight='bold', pad=12)
        self.ax.set_xlabel("Spanwise Position (cm)", color='#cdd6f4')
        self.ax.set_ylabel("Chordwise Position (cm)", color='#cdd6f4')
        self.ax.tick_params(colors='#cdd6f4')
        for spine in self.ax.spines.values():
            spine.set_color('#45475a')

        self.canvas_matplotlib.draw()

    def draw_cfd_vectors(self, v):
        self.canvas_cfd.delete("all")
        self.canvas_cfd.create_text(20, 20, text="External Flow Field Streamlines & Velocity Vectors", fill="#cdd6f4", font=("Segoe UI", 12, "bold"), anchor=tk.W)

        # Draw Rocket Fin Profile
        self.canvas_cfd.create_polygon(250, 280, 380, 280, 330, 150, 270, 150, fill="#313244", outline="#89b4fa", width=2)

        # Draw Streamlines
        for y in range(80, 380, 20):
            for x in range(50, 550, 40):
                dx = (v / 20) + (10 if x < 250 else -5)
                dy = -4 if 150 < y < 280 and 240 < x < 380 else 0
                color = "#89b4fa" if math.sqrt(dx**2 + dy**2) > 20 else "#f9e2af"
                self.canvas_cfd.create_line(x, y, x + dx, y + dy, fill=color, arrow=tk.LAST, width=1.5)

    def generate_ai_copilot_analysis(self):
        d = self.sim_data
        status = "CRITICAL WARNING" if d["fos"] < 1.5 else "OPERATIONAL NOMINAL"
        
        diag = f"=== 🤖 AI CHIEF ENGINEER DIAGNOSTIC REPORT ===\n"
        diag += f"STATUS: [{status}]\n\n"
        diag += f"• Dynamic Flight State: Mach {d['mach']:.2f} at {d['altitude']:.0f}m altitude.\n"
        diag += f"• Dynamic Pressure Load: {d['q_dyn']/1000:.2f} kPa imposing {d['force']:.2f} N dynamic force.\n"
        diag += f"• Peak Von Mises Stress: {d['stress']/1e6:.2f} MPa against {d['material']} yield.\n"
        diag += f"• Current Factor of Safety (FoS): {d['fos']:.2f}.\n\n"

        if d["fos"] < 1.0:
            diag += f"❌ EXTREME STRUCTURAL FAILURE RISK: Yielding detected! Click '✨ AI Auto-Optimize Material'.\n"
        elif d["fos"] < 1.5:
            diag += f"⚠️ MARGIN VIOLATION: FoS of {d['fos']:.2f} is below safety threshold (1.50).\n"
        else:
            diag += f"✅ STRUCTURAL INTEGRITY OPTIMAL: Structural safety margins are satisfied.\n"

        self.ai_text.delete("1.0", tk.END)
        self.ai_text.insert(tk.END, diag)

    def speak_ai_summary(self):
        if not pyttsx3:
            messagebox.showinfo("Voice Assistant", "pyttsx3 is not installed.")
            return

        def _speak():
            try:
                engine = pyttsx3.init()
                engine.setProperty('rate', 165)
                d = self.sim_data
                msg = f"Factor of safety is {d['fos']:.2f}. Status is {'critical' if d['fos'] < 1.5 else 'nominal'}."
                engine.say(msg)
                engine.runAndWait()
            except Exception:
                pass
        threading.Thread(target=_speak, daemon=True).start()

    def ai_auto_optimize(self):
        v = self.velocity_var.get()
        alt = self.altitude_var.get()
        rho = 1.225 * math.exp(-alt / 8500.0)
        q_dyn = 0.5 * rho * (v ** 2)
        aero_force = q_dyn * 0.012 * 1.2
        moment = aero_force * (0.12 / 2.0)
        section_modulus = (0.150 * (0.006 ** 2)) / 6.0
        max_stress = moment / section_modulus

        best_mat = None
        best_fos = 0

        for m_name, props in self.materials.items():
            calc_fos = props["yield"] / max_stress
            if calc_fos >= 2.0:
                best_mat = m_name
                best_fos = calc_fos
                break

        if best_mat:
            self.mat_var.set(best_mat)
            self.calculate_and_render()
            messagebox.showinfo("AI Auto-Optimizer", f"✨ Optimization Complete!\n\nMaterial: {best_mat}\nNew FoS: {best_fos:.2f}")
        else:
            messagebox.showwarning("AI Auto-Optimizer", "⚠️ Flight loads exceed safety limit for available materials.")

    def export_html_report(self):
        d = self.sim_data
        html_content = f"""<!DOCTYPE html>
<html>
<head><title>Aerospace AI Report</title></head>
<body style="font-family:sans-serif; background:#0f172a; color:#f8fafc; padding:30px;">
    <h2>🚀 Aerospace AI Simulation Report</h2>
    <p>Material: {d['material']}</p>
    <p>Speed: {d['velocity']} m/s (Mach {d['mach']:.2f})</p>
    <p>Dynamic Pressure: {d['q_dyn']/1000:.2f} kPa</p>
    <p>Factor of Safety: {d['fos']:.2f}</p>
    <button onclick="window.print()">Print PDF</button>
</body>
</html>"""
        filename = "Aerospace_AI_Report.html"
        file_path = os.path.abspath(filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        webbrowser.open(pathlib.Path(file_path).as_uri())


if __name__ == "__main__":
    root = tk.Tk()
    app = AeroSimAppAI(root)
    root.mainloop()