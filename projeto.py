import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
 

def conectar():
    con = sqlite3.connect("banco.db")
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT NOT NULL,
            email TEXT,
            endereco TEXT
        )
    """)
    con.commit()
    return con
 
con = conectar()
 

def adicionar_contato():
    nome = entry_nome.get()
    tel = entry_tel.get()
    email = entry_email.get()
    end = entry_end.get()
 
    if nome == "" or tel == "":
        messagebox.showerror("Erro", "Nome e telefone são obrigatórios.")
        return
 
    con.execute("INSERT INTO contatos (nome, telefone, email, endereco) VALUES (?, ?, ?, ?)",
                (nome, tel, email, end))
    con.commit()
 
    limpar_campos()
    carregar_contatos()
    messagebox.showinfo("Sucesso", "Contato adicionado!")
 
 
def carregar_contatos():
    for item in tabela.get_children():
        tabela.delete(item)
 
    for linha in con.execute("SELECT id, nome, telefone, email, endereco FROM contatos"):
        tabela.insert("", tk.END, values=linha)
 
 
def excluir_contato():
    try:
        item = tabela.selection()[0]
        contato_id = tabela.item(item)["values"][0]
 
        con.execute("DELETE FROM contatos WHERE id=?", (contato_id,))
        con.commit()
 
        carregar_contatos()
        messagebox.showinfo("Sucesso", "Contato excluído!")
    except:
        messagebox.showwarning("Aviso", "Selecione um contato para excluir.")
 
 
def preencher_campos(event):
    item = tabela.selection()[0]
    valores = tabela.item(item)["values"]
 
    entry_id.delete(0, tk.END)
    entry_nome.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_end.delete(0, tk.END)
 
    entry_id.insert(0, valores[0])
    entry_nome.insert(0, valores[1])
    entry_tel.insert(0, valores[2])
    entry_email.insert(0, valores[3])
    entry_end.insert(0, valores[4])
 
 
def atualizar_contato():
    contato_id = entry_id.get()
 
    if contato_id == "":
        messagebox.showwarning("Aviso", "Selecione um contato para atualizar.")
        return
 
    con.execute("UPDATE contatos SET nome=?, telefone=?, email=?, endereco=? WHERE id=?",
                (entry_nome.get(), entry_tel.get(), entry_email.get(), entry_end.get(), contato_id))
    con.commit()
 
    carregar_contatos()
    messagebox.showinfo("Sucesso", "Contato atualizado!")
 
 
def buscar_contato():
    busca = entry_busca.get()
 
    for item in tabela.get_children():
        tabela.delete(item)
 
    query = f"SELECT * FROM contatos WHERE nome LIKE '%{busca}%'"
    for linha in con.execute(query):
        tabela.insert("", tk.END, values=linha)
 
 
def limpar_campos():
    entry_id.delete(0, tk.END)
    entry_nome.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_end.delete(0, tk.END)
 
 
app = tk.Tk()
app.title("Agenda de Contatos")
app.geometry("750x500")
 
# --- Formulário ---
tk.Label(app, text="ID").grid(row=0, column=0)
entry_id = tk.Entry(app, width=10)
entry_id.grid(row=0, column=1)
 
tk.Label(app, text="Nome").grid(row=1, column=0)
entry_nome = tk.Entry(app, width=30)
entry_nome.grid(row=1, column=1)
 
tk.Label(app, text="Telefone").grid(row=2, column=0)
entry_tel = tk.Entry(app, width=30)
entry_tel.grid(row=2, column=1)
 
tk.Label(app, text="Email").grid(row=3, column=0)
entry_email = tk.Entry(app, width=30)
entry_email.grid(row=3, column=1)
 
tk.Label(app, text="Endereço").grid(row=4, column=0)
entry_end = tk.Entry(app, width=30)
entry_end.grid(row=4, column=1)
 
tk.Button(app, text="Adicionar", command=adicionar_contato).grid(row=5, column=0, pady=5)
tk.Button(app, text="Atualizar", command=atualizar_contato).grid(row=5, column=1)
tk.Button(app, text="Excluir", command=excluir_contato).grid(row=5, column=2)
tk.Button(app, text="Limpar", command=limpar_campos).grid(row=5, column=3)
 
tk.Label(app, text="Buscar por nome").grid(row=6, column=0)
entry_busca = tk.Entry(app, width=30)
entry_busca.grid(row=6, column=1)
tk.Button(app, text="Buscar", command=buscar_contato).grid(row=6, column=2)
 
colunas = ("ID", "Nome", "Telefone", "Email", "Endereço")
tabela = ttk.Treeview(app, columns=colunas, show="headings")
 
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=120)
 
tabela.grid(row=7, column=0, columnspan=5, padx=10, pady=10)
tabela.bind("<ButtonRelease-1>", preencher_campos)
 
carregar_contatos()
 
app.mainloop()