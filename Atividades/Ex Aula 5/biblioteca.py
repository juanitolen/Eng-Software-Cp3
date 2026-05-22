# ============================================================
# 🏛️ SISTEMA DE BIBLIOTECA DIGITAL — Biblioteca FIAP
# Cada seção = um Caso de Uso do diagrama que você fez no Miro
# ============================================================
# ----------------------------
# 📦 DADOS DO SISTEMA
# (imagine como o "banco de dados" por enquanto)
# ----------------------------
catalogo = [
    {"titulo": "Clean Code",            "autor": "Robert C. Martin", "disponivel": True},
    {"titulo": "The Pragmatic Programmer", "autor": "Hunt & Thomas", "disponivel": True},
    {"titulo": "Design Patterns",       "autor": "Gang of Four",     "disponivel": True},
]
emprestimos = []   # lista de {"leitor": ..., "livro": ...}
# ============================================================
# UC-01: LISTAR CATÁLOGO
# Ator: Leitor
# ============================================================
print("📚 Catálogo disponível:")
for livro in catalogo:
    status = "✅" if livro["disponivel"] else "❌"
    print(f"  {status} {livro['titulo']} — {livro['autor']}")
# ============================================================
# UC-02: BUSCAR LIVRO  ←← complete aqui!
# Ator: Leitor
# Pré-condição: catálogo não vazio
# ============================================================
print("\n🔍 Buscando livro...")
busca = "clean"   # o leitor digitou isso
# TODO: percorra o catálogo e imprima apenas os livros
#       cujo título contenha o texto da busca (ignore maiúsculas/minúsculas)
#       Dica: use  busca.lower() in livro["titulo"].lower()
# --- seu código aqui ---

for livro in catalogo:
    if busca.lower() in livro["titulo"].lower():
        status = "✅" if livro["disponivel"] else "❌"
        print(f"  {status} {livro['titulo']} — {livro['autor']}")
# ============================================================
# UC-03: EMPRESTAR LIVRO
# Ator: Leitor
# <<include>> UC-04 Verificar Disponibilidade
# ============================================================
print("\n📌 Empréstimo:")
leitor  = "Ana Silva"
titulo  = "Clean Code"
# <<include>> — verificar disponibilidade (sempre acontece)
livro_encontrado = None
for livro in catalogo:
    if livro["titulo"] == titulo:
        livro_encontrado = livro
        break
if livro_encontrado is None:
    print("❌ Livro não encontrado no catálogo.")
elif livro_encontrado["disponivel"] == False:
    # Fluxo de exceção
    print(f"⚠️  '{titulo}' já está emprestado!")
else:
    # Fluxo principal
    livro_encontrado["disponivel"] = False
    emprestimos.append({"leitor": leitor, "livro": titulo})
    print(f"✅ '{titulo}' emprestado para {leitor}!")
# ============================================================
# UC-04: DEVOLVER LIVRO  ←← complete aqui!
# Ator: Leitor
# <<extend>> UC-05 Aplicar Multa (só se atrasado)
# ============================================================
print("\n🔄 Devolução:")
leitor_devolvendo = "Ana Silva"
titulo_devolvendo = "Clean Code"
# TODO: implemente a devolução seguindo os passos:
#   1. Procure na lista `emprestimos` o registro correspondente
#   2. Se encontrado: marque o livro como disponivel=True no catálogo
#      e remova o registro de `emprestimos`
#   3. Se não encontrado: mostre mensagem de erro
#   Bônus <<extend>>: pergunte se houve atraso e imprima "📋 Multa aplicada!"
# --- seu código aqui ---
print("\n🔄 Devolução:")
leitor_devolvendo = "Ana Silva"
titulo_devolvendo = "Clean Code"

registro_encontrado = None

# 1. Procurar empréstimo
for emp in emprestimos:
    if emp["leitor"] == leitor_devolvendo and emp["livro"] == titulo_devolvendo:
        registro_encontrado = emp
        break

# 2. Processar devolução
if registro_encontrado is None:
    print("❌ Empréstimo não encontrado.")

else:
    # marcar como disponível no catálogo
    for livro in catalogo:
        if livro["titulo"] == titulo_devolvendo:
            livro["disponivel"] = True
            break

    # remover da lista de empréstimos
    emprestimos.remove(registro_encontrado)
    print(f"✅ '{titulo_devolvendo}' devolvido com sucesso!")

    # <<extend>> multa (simulação de atraso)
    atraso = "sim"  # pode mudar para "nao"
    if atraso.lower() == "sim":
        print("📋 Multa aplicada!")
# ============================================================
# 🔎 ESTADO FINAL — confira o resultado
# ============================================================
print("\n📖 Catálogo após operações:")
for livro in catalogo:
    status = "✅" if livro["disponivel"] else "❌"
    print(f"  {status} {livro['titulo']}")
print(f"\n📋 Empréstimos ativos: {emprestimos}")