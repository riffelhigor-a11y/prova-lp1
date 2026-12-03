import os

ARQUIVO = "doacoes.txt"
TIPOS_VALIDOS = {"1": "A", "2": "B", "3": "AB", "4": "O"}
IDADE_MIN = 16
IDADE_MAX = 69


def garantir_arquivo():
    """Cria o doacoes.txt se ele ainda não existir."""
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", encoding="utf-8"):
            pass


def carregar_doacoes():
    """Lê o arquivo e devolve uma lista de dicionários (um por linha)."""
    doacoes = []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            partes = linha.split(";")
            if len(partes) == 3:
                nome, idade, tipo = partes
                doacoes.append({"nome": nome, "idade": int(idade), "tipo": tipo})
    return doacoes


def salvar_doacao(nome, idade, tipo):
    """Acrescenta um registro no final do arquivo (uma linha por doação)."""
    with open(ARQUIVO, "a", encoding="utf-8") as f:
        f.write(f"{nome};{idade};{tipo}\n")


def ler_idade():
    while True:
        entrada = input(f"Idade do doador ({IDADE_MIN} a {IDADE_MAX}): ").strip()
        if not entrada.isdigit():
            print("Digite apenas números inteiros.")
            continue
        idade = int(entrada)
        if IDADE_MIN <= idade <= IDADE_MAX:
            return idade
        print(f"Idade inválida! O doador deve ter entre {IDADE_MIN} e {IDADE_MAX} anos.")


def ler_tipo_sanguineo():
    while True:
        print("\nTipo sanguíneo do doador:")
        print("1. A")
        print("2. B")
        print("3. AB")
        print("4. O")
        escolha = input("Escolha: ").strip()
        if escolha in TIPOS_VALIDOS:
            return TIPOS_VALIDOS[escolha]
        print("Opção inválida! Escolha um número de 1 a 4.")


def cadastrar_doacao():
    print("\n--- CADASTRAR DOAÇÃO ---")
    while True:
        nome = input("Nome do doador: ").strip()
        if nome and ";" not in nome:
            break
        print("Nome inválido! Não deixe vazio e não use ponto e vírgula (;).")

    idade = ler_idade()
    tipo = ler_tipo_sanguineo()

    salvar_doacao(nome, idade, tipo)
    print("\nDoação cadastrada com sucesso!")


def listar_doacoes():
    print("\n--- LISTA DE DOAÇÕES ---")
    doacoes = carregar_doacoes()
    if not doacoes:
        print("Nenhuma doação cadastrada até o momento.")
        return
    for i, d in enumerate(doacoes, start=1):
        print(f"{i}. Doador: {d['nome']} | Idade: {d['idade']} | Tipo Sanguíneo: {d['tipo']}")


def consultar_estatisticas():
    print("\n--- ESTATÍSTICAS ---")
    doacoes = carregar_doacoes()
    total = len(doacoes)
    print(f"Total de doações: {total}")

    if total == 0:
        return

    for tipo in TIPOS_VALIDOS.values():
        qtd = sum(1 for d in doacoes if d["tipo"] == tipo)
        porcentagem = (qtd / total) * 100
        print(f"Tipo {tipo}: {qtd} doação(ões) ({porcentagem:.1f}%)")

    media_idade = sum(d["idade"] for d in doacoes) / total
    print(f"Idade média dos doadores: {media_idade:.1f} anos")


def main():
    garantir_arquivo()

    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Cadastrar doação")
        print("2 - Listar doações")
        print("3 - Consultar estatísticas")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_doacao()
        elif opcao == "2":
            listar_doacoes()
        elif opcao == "3":
            consultar_estatisticas()
        elif opcao == "4":
            print("\nSaindo do sistema... Até logo!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    main()