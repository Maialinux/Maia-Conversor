import os
import sys
import customtkinter as ctk
from tkinter import PhotoImage
from datetime import datetime
import requests
# Configurações Iniciais de Aparência
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# Paleta de Cores (Baseada na imagem)
COLOR_BG = "#050505"          # Fundo quase preto
COLOR_CARD = "#161616"        # Fundo do cartão principal
COLOR_ACCENT = "#10B981"      # Verde neon (texto e ícones)
COLOR_TEXT_MAIN = "#FFFFFF"   # Branco
COLOR_TEXT_DIM = "#888888"    # Cinza claro
COLOR_ENTRY_BG = "#1F1F1F"    # Fundo dos campos de entrada

url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
dados = requests.get(url).json()
dolar = float(dados["USDBRL"]["bid"])
print(f"Dólar agora: R$ {dolar:.4f}")

class MaiaConverter(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        
        # Configuração da Janela Principal
        # No início do __init__:
        base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        self.icon = PhotoImage(file=os.path.join(base_dir, "MCV.png")).subsample(16, 16)
        self.iconphoto(True, self.icon)
        self.title("Maia Converter")
        self.geometry("550x650")
        self.configure(fg_color=COLOR_BG)
        self.resizable(False, False)
        self.usd_to_brl = True
        self._updating = False

        # --- CABEÇALHO ---
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(40, 20), padx=20, fill="x")

        # Logo e Título
        self.logo_box = ctk.CTkFrame(self.header_frame, width=40, height=40, corner_radius=8, fg_color=COLOR_ACCENT)
        self.logo_box.pack(side="left", padx=(0, 15))
        
        # Ícone simulado no logo (apenas texto para simplificar)
        self.logo_icon = ctk.CTkLabel(self.logo_box, text="↻", font=("Arial", 20, "bold"), text_color="#000")
        self.logo_icon.place(relx=0.5, rely=0.5, anchor="center")

        self.title_label = ctk.CTkLabel(self.header_frame, text="Maia Converter", font=("Arial", 24, "bold"), text_color=COLOR_TEXT_MAIN)
        self.title_label.pack(side="left", anchor="w")
        
        self.subtitle_label = ctk.CTkLabel(self.header_frame, text=" VERSION 1.0", font=("Consolas", 10), text_color=COLOR_TEXT_DIM)
        self.subtitle_label.pack(side="left", anchor="w", pady=(25, 0)) # Ajuste fino de posição

        # Status Online
        self.status_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.status_frame.pack(side="right")
        
        self.status_dot = ctk.CTkLabel(self.status_frame, text="●", font=("Arial", 10), text_color=COLOR_ACCENT)
        self.status_dot.pack(side="right", padx=(5, 0))
        
        self.status_text = ctk.CTkLabel(self.status_frame, text="Online", font=("Arial", 12, "bold"), text_color=COLOR_TEXT_MAIN)
        self.status_text.pack(side="right")
        
        self.status_label_top = ctk.CTkLabel(self.status_frame, text="STATUS", font=("Arial", 9), text_color=COLOR_TEXT_DIM)
        self.status_label_top.pack(side="right", padx=(0, 5))

        # --- CARTÃO PRINCIPAL (CONVERSOR) ---
        self.card = ctk.CTkFrame(self, corner_radius=20, fg_color=COLOR_CARD, border_width=1, border_color="#222")
        self.card.pack(pady=20, padx=20, fill="both", expand=True)

        # 1. Entrada USD
        self.usd_label = ctk.CTkLabel(self.card, text="$ USD - US DOLLAR", font=("Consolas", 11), text_color=COLOR_TEXT_DIM)
        self.usd_label.pack(pady=(25, 10), padx=25, anchor="w")

        self.usd_entry_frame = ctk.CTkFrame(self.card, fg_color=COLOR_ENTRY_BG, corner_radius=15, height=60)
        self.usd_entry_frame.pack(pady=5, padx=25, fill="x")

        self.usd_var = ctk.StringVar()
        self.usd_entry = ctk.CTkEntry(self.usd_entry_frame, fg_color="transparent", border_width=0, 
                                      font=("Consolas", 32, "bold"), text_color=COLOR_TEXT_MAIN, justify="left",
                                      textvariable=self.usd_var)
        self.usd_entry.pack(side="left", padx=20, fill="x", expand=True)
        self.usd_entry.insert(0, "1")
        
        # Tag USD dentro do input
        self.usd_tag = ctk.CTkLabel(self.usd_entry_frame, text="USD", font=("Arial", 14, "bold"), 
                                    fg_color="#333", text_color="#FFF", corner_radius=5, padx=5, pady=2)
        self.usd_tag.pack(side="right", padx=15, pady=15)

        # Botão de Troca (Swap)
        self.swap_btn = ctk.CTkButton(self.card, text="⇄", width=40, height=40, corner_radius=20, 
                                      fg_color="#2A2A2A", hover_color="#333", font=("Arial", 20), 
                                      command=self.swap_values)
        self.swap_btn.place(relx=0.5, rely=0.38, anchor="center") # Posição absoluta relativa aproximada

        # 2. Entrada BRL
        self.brl_label = ctk.CTkLabel(self.card, text="₿ BRL - BRAZILIAN REAL", font=("Consolas", 11), text_color=COLOR_TEXT_DIM)
        self.brl_label.pack(pady=(10, 10), padx=25, anchor="w")

        self.brl_entry_frame = ctk.CTkFrame(self.card, fg_color=COLOR_ENTRY_BG, corner_radius=15, height=60)
        self.brl_entry_frame.pack(pady=5, padx=25, fill="x")

        self.brl_var = ctk.StringVar()
        self.brl_entry = ctk.CTkEntry(self.brl_entry_frame, fg_color="transparent", border_width=0, 
                                      font=("Consolas", 32, "bold"), text_color=COLOR_ACCENT, justify="left",
                                      textvariable=self.brl_var)
        self.brl_entry.pack(side="left", padx=20, fill="x", expand=True)
        self.brl_entry.insert(0, f"{dolar:.2f}")

        self.usd_var.trace_add("write", self.convert_from_first)
        self.brl_var.trace_add("write", self.convert_from_second)
        
        self.brl_tag = ctk.CTkLabel(self.brl_entry_frame, text="BRL", font=("Arial", 14), text_color=COLOR_TEXT_DIM)
        self.brl_tag.pack(side="right", padx=15, pady=20)

        # --- RODAPÉ DO CARTÃO (TAXA) ---
        self.rate_separator = ctk.CTkFrame(self.card, height=1, fg_color="#222")
        self.rate_separator.pack(pady=(30, 15), padx=25, fill="x")

        self.rate_frame = ctk.CTkFrame(self.card, fg_color="transparent")
        self.rate_frame.pack(padx=25, fill="x")

        # Ícone de gráfico pequeno
        self.chart_icon = ctk.CTkFrame(self.rate_frame, width=30, height=30, corner_radius=8, fg_color="#0f3d2e")
        self.chart_icon.pack(side="left")
        self.chart_line = ctk.CTkLabel(self.chart_icon, text="📈", text_color=COLOR_ACCENT) # Emoji como placeholder
        self.chart_line.place(relx=0.5, rely=0.5, anchor="center")

        self.rate_text_frame = ctk.CTkFrame(self.rate_frame, fg_color="transparent")
        self.rate_text_frame.pack(side="left", padx=15)

        self.rate_title = ctk.CTkLabel(self.rate_text_frame, text="CURRENT RATE", font=("Arial", 9), text_color=COLOR_TEXT_DIM)
        self.rate_title.pack(anchor="w")
        
        self.rate_value = ctk.CTkLabel(self.rate_text_frame, text=f"1 USD = {dolar:.4f} BRL", font=("Consolas", 14, "bold"), text_color=COLOR_TEXT_MAIN)
        self.rate_value.pack(anchor="w")

        # Botão Refresh no rodapé do card
        self.refresh_btn = ctk.CTkButton(self.rate_frame, text="↻", width=30, height=30, corner_radius=15, 
                                         fg_color="transparent", hover_color="#222", font=("Arial", 16), 
                                         command=self.update_rate)
        self.refresh_btn.pack(side="right")

        # --- RODAPÉ DA JANELA ---
        self.footer_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.footer_frame.pack(side="bottom", pady=20)

        self.sync_label = ctk.CTkLabel(self.footer_frame, text=f"LAST SYNC: {datetime.now().strftime('%H:%M:%S')}", 
                                       font=("Consolas", 10), text_color=COLOR_TEXT_DIM)
        self.sync_label.pack(side="left", padx=25)

        self.api_label = ctk.CTkLabel(self.footer_frame, text="CREATED IN CUSTOMTKINTER", 
                                      font=("Arial", 9), text_color=COLOR_TEXT_DIM)
        self.api_label.pack(side="right", padx=25)

    def convert_from_first(self, *args):
        if self._updating:
            return
        texto = self.usd_entry.get().strip().replace(",", ".")
        self._updating = True
        try:
            if texto == "":
                self.brl_entry.delete(0, 'end')
                return
            valor = float(texto)
            resultado = valor * dolar if self.usd_to_brl else valor / dolar
            self.brl_entry.delete(0, 'end')
            self.brl_entry.insert(0, f"{resultado:.2f}")
        except ValueError:
            pass
        finally:
            self._updating = False

    def convert_from_second(self, *args):
        if self._updating:
            return
        texto = self.brl_entry.get().strip().replace(",", ".")
        self._updating = True
        try:
            if texto == "":
                self.usd_entry.delete(0, 'end')
                return
            valor = float(texto)
            resultado = valor / dolar if self.usd_to_brl else valor * dolar
            self.usd_entry.delete(0, 'end')
            self.usd_entry.insert(0, f"{resultado:.2f}")
        except ValueError:
            pass
        finally:
            self._updating = False

    def swap_values(self):
        self.usd_to_brl = not self.usd_to_brl
        if self.usd_to_brl:
            self.usd_label.configure(text="$ USD - US DOLLAR")
            self.usd_tag.configure(text="USD")
            self.brl_label.configure(text="₿ BRL - BRAZILIAN REAL")
            self.brl_tag.configure(text="BRL")
            self.rate_value.configure(text=f"1 USD = {dolar:.4f} BRL")
        else:
            self.usd_label.configure(text="₿ BRL - BRAZILIAN REAL")
            self.usd_tag.configure(text="BRL")
            self.brl_label.configure(text="$ USD - US DOLLAR")
            self.brl_tag.configure(text="USD")
            self.rate_value.configure(text=f"1 BRL = {1 / dolar:.4f} USD")

        val_usd = self.usd_entry.get()
        val_brl = self.brl_entry.get()
        self._updating = True
        try:
            self.usd_entry.delete(0, 'end')
            self.usd_entry.insert(0, val_brl)
            self.brl_entry.delete(0, 'end')
            self.brl_entry.insert(0, val_usd)
        finally:
            self._updating = False
        self.convert_from_first()

    def update_rate(self):
        global dolar
        try:
            dados = requests.get(url, timeout=5).json()
            dolar = float(dados["USDBRL"]["bid"])
        except Exception:
            pass
        new_rate = dolar
        if self.usd_to_brl:
            self.rate_value.configure(text=f"1 USD = {new_rate:.4f} BRL")
        else:
            self.rate_value.configure(text=f"1 BRL = {1 / new_rate:.4f} USD")
        self.sync_label.configure(text=f"LAST SYNC: {datetime.now().strftime('%H:%M:%S')}")
        self.convert_from_first()

if __name__ == "__main__":
    app = MaiaConverter()
    app.mainloop()