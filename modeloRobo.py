import customtkinter as ctk

ctk.set_default_color_theme("blue")
ctk.set_appearance_mode("dark")

class Inputs(): # Use nomes de classes com CapsLock (PascalCase)
    def __init__(self, parent_frame, text, placeholder, variable=None):
        self.frame_son = ctk.CTkFrame(parent_frame)
        self.frame_son.pack(side="top", fill="x", pady=5, padx=10)
        
        self.label = ctk.CTkLabel(self.frame_son, text=text, width=200, anchor="w")
        self.label.pack(side="left", pady=5, padx=10)

        self.entry = ctk.CTkEntry(self.frame_son, placeholder_text=placeholder, 
                                  textvariable=variable, width=100)
        self.entry.pack(side="left", pady=5, padx=10)

class App(ctk.CTk): # Herança direta
    def __init__(self): 
        super().__init__() # Inicializa a janela principal

        self.vars_dh = {}
        
        self.current_joint_count = 0
        self.geometry("600x720")
        self.title("Denavit-Hartenberg Parâmetros")

        # Frame principal para organizar tudo
        self.frame_main = ctk.CTkScrollableFrame(self, scrollbar_fg_color=("lightgray", "gray"))
        self.frame_main.pack(pady=20, padx=20, fill="both", expand=True)

        # Entrada para número de juntas
        self.input_joints = Inputs(self.frame_main, "Número total de juntas:", "Ex: 3")
        self.input_joints.entry.bind("<Return>", lambda event: self.gerar_campos())

        # Frame onde os parâmetros DH aparecerão
        self.frame_parameters = ctk.CTkFrame(self.frame_main)
        self.frame_parameters.pack(side="top", pady=10, padx=10, fill="both", expand=True)

    def gerar_campos(self):
      self.input_joints.entry.configure(state="disabled")  # Desabilitar a entrada para evitar múltiplas gerações
      # Limpar campos anteriores antes de gerar novos
      for widget in self.frame_parameters.winfo_children():
        widget.destroy()
        
      try:
        total_juntas = int(self.input_joints.entry.get())
        self.vars_dh = {}
        if total_juntas < 1: return

        for i in range(1, total_juntas + 1):
          label_titulo = ctk.CTkLabel(self.frame_parameters, text=f"JUNTA {i}", font=("Arial", 14, "bold"))
          label_titulo.pack(pady=(10, 0))

          self.vars_dh[i] = {
              "theta": ctk.StringVar(value="0"),
              "d":     ctk.StringVar(value="0"),
              "a":     ctk.StringVar(value="0"),
              "alpha": ctk.StringVar(value="0")
          }
                
          # Criando os inputs para cada junta
          theta = Inputs(self.frame_parameters, f"θ (theta) {i}:", "Ângulo", variable=self.vars_dh[i]["theta"])
          d = Inputs(self.frame_parameters, f"d {i}:", "Offset", variable=self.vars_dh[i]["d"])
          a = Inputs(self.frame_parameters, f"a {i}:", "Comprimento", variable=self.vars_dh[i]["a"])
          alpha = Inputs(self.frame_parameters, f"α (alpha) {i}:", "Torção", variable=self.vars_dh[i]["alpha"])

        
        self.button_calculate = ctk.CTkButton(self.frame_parameters, text="Calcular", width=50,
                                              height=30, command=self.calcular_dh)
        self.button_calculate.pack(pady=10)
                
      except ValueError:
        print("Insira um número inteiro válido.")
    
    def calcular_dh(self):
       print("Parâmetros DH:")
       for i, parameters in self.vars_dh.items():
          print(f"Junta {i}: θ={parameters['theta'].get()}, d={parameters['d'].get()}, a={parameters['a'].get()}, α={parameters['alpha'].get()}")

if __name__ == "__main__":
  app = App()
  app.mainloop()