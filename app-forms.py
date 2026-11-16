import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk


class SistemaCadastroClientes:

  def __init__(self, root):
    self.root = root
    self.root.title("Cadastro de Clientes")
    self.root.geometry("460x260")
    self.root.resizable(False, False)

    # Inicializa o banco de dados e cria a tabela
    self.conectar_banco()

    # Monta os elementos visuais na tela principal
    self.criar_interface()

  def conectar_banco(self):
    """Conecta ao SQLite e cria a tabela de clientes caso não exista."""
    self.conn = sqlite3.connect("clientes.db")
    self.cursor = self.conn.cursor()
    self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL
            )
        """)
    self.conn.commit()

  def criar_interface(self):
    """Cria os rótulos, campos de entrada e botões do formulário."""
    frame_principal = tk.Frame(self.root, padx=20, pady=20)
    frame_principal.pack(fill="both", expand=True)

    # Campo Nome
    tk.Label(frame_principal, text="Nome:", font=("Arial", 10, "bold")).grid(
        row=0, column=0, sticky="w", pady=5
    )
    self.entry_nome = tk.Entry(frame_principal, width=42, font=("Arial", 10))
    self.entry_nome.grid(row=0, column=1, pady=5, padx=(10, 0))

    # Campo E-mail
    tk.Label(frame_principal, text="E-mail:", font=("Arial", 10, "bold")).grid(
        row=1, column=0, sticky="w", pady=5
    )
    self.entry_email = tk.Entry(frame_principal, width=42, font=("Arial", 10))
    self.entry_email.grid(row=1, column=1, pady=5, padx=(10, 0))

    # Campo Telefone
    tk.Label(frame_principal, text="Telefone:", font=("Arial", 10, "bold")).grid(
        row=2, column=0, sticky="w", pady=5
    )
    self.entry_telefone = tk.Entry(frame_principal, width=42, font=("Arial", 10))
    self.entry_telefone.grid(row=2, column=1, pady=5, padx=(10, 0))

    # Frame para os botões
    frame_botoes = tk.Frame(frame_principal)
    frame_botoes.grid(row=3, column=0, columnspan=2, pady=25)

    # Botão Salvar
    btn_salvar = tk.Button(
        frame_botoes,
        text="Salvar",
        width=12,
        bg="#2e7d32",
        fg="white",
        font=("Arial", 10, "bold"),
        command=self.salvar_cliente,
    )
    btn_salvar.pack(side="left", padx=5)

    # Botão Limpar
    btn_limpar = tk.Button(
        frame_botoes,
        text="Limpar",
        width=12,
        bg="#c62828",
        fg="white",
        font=("Arial", 10, "bold"),
        command=self.limpar_formulario,
    )
    btn_limpar.pack(side="left", padx=5)

    # Novo Botão: Visualizar Clientes
    btn_visualizar = tk.Button(
        frame_botoes,
        text="Visualizar Clientes",
        width=16,
        bg="#1565c0",
        fg="white",
        font=("Arial", 10, "bold"),
        command=self.visualizar_clientes,
    )
    btn_visualizar.pack(side="left", padx=5)

    # Coloca o cursor automaticamente no campo Nome ao abrir
    self.entry_nome.focus()

  def salvar_cliente(self):
    """Valida os dados e insere o cliente no banco de dados SQLite."""
    nome = self.entry_nome.get().strip()
    email = self.entry_email.get().strip()
    telefone = self.entry_telefone.get().strip()

    if not nome or not email or not telefone:
      messagebox.showwarning(
          "Campos Obrigatórios",
          "Por favor, preencha todos os campos (Nome, E-mail e Telefone) antes"
          " de salvar.",
      )
      return

    try:
      self.cursor.execute(
          "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
          (nome, email, telefone),
      )
      self.conn.commit()
      messagebox.showinfo(
          "Sucesso", f"Cliente '{nome}' cadastrado com sucesso!"
      )
      self.limpar_formulario()
    except sqlite3.Error as erro:
      messagebox.showerror(
          "Erro no Banco de Dados", f"Não foi possível salvar os dados:\n{erro}"
      )

  def limpar_formulario(self):
    """Apaga o conteúdo de todos os campos e retorna o foco para o início."""
    self.entry_nome.delete(0, tk.END)
    self.entry_email.delete(0, tk.END)
    self.entry_telefone.delete(0, tk.END)
    self.entry_nome.focus()

  def visualizar_clientes(self):
    """Abre uma nova janela exibindo todos os clientes salvos no banco."""
    try:
      self.cursor.execute("SELECT id, nome, email, telefone FROM clientes")
      registros = self.cursor.fetchall()
    except sqlite3.Error as erro:
      messagebox.showerror(
          "Erro no Banco de Dados", f"Erro ao consultar os dados:\n{erro}"
      )
      return

    if not registros:
      messagebox.showinfo(
          "Lista Vazia", "Nenhum cliente cadastrado até o momento."
      )
      return

    # Cria a janela secundária
    janela_lista = tk.Toplevel(self.root)
    janela_lista.title("Clientes Cadastrados")
    janela_lista.geometry("620x320")

    frame_tabela = tk.Frame(janela_lista, padx=10, pady=10)
    frame_tabela.pack(fill="both", expand=True)

    # Barra de rolagem vertical
    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical")
    scrollbar.pack(side="right", fill="y")

    # Tabela (Treeview) para exibir as colunas
    colunas = ("id", "nome", "email", "telefone")
    tabela = ttk.Treeview(
        frame_tabela,
        columns=colunas,
        show="headings",
        yscrollcommand=scrollbar.set,
    )

    # Definição dos cabeçalhos
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("email", text="E-mail")
    tabela.heading("telefone", text="Telefone")

    # Ajuste da largura e alinhamento das colunas
    tabela.column("id", width=50, anchor="center")
    tabela.column("nome", width=200, anchor="w")
    tabela.column("email", width=220, anchor="w")
    tabela.column("telefone", width=120, anchor="center")

    # Insere cada linha retornada do banco na tabela
    for cliente in registros:
      tabela.insert("", tk.END, values=cliente)

    tabela.pack(fill="both", expand=True)
    scrollbar.config(command=tabela.yview)

  def fechar_aplicacao(self):
    """Fecha a conexão com o banco de dados ao encerrar a janela."""
    self.conn.close()
    self.root.destroy()


if __name__ == "__main__":
  janela = tk.Tk()
  app = SistemaCadastroClientes(janela)
  janela.protocol("WM_DELETE_WINDOW", app.fechar_aplicacao)
  janela.mainloop()
