import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = BASE_DIR / "data" / "assinaturas.json"

# Limites de custo por hora (R$/h) para classificar eficiência de uso
LIMITE_OTIMO = 2.00
LIMITE_REGULAR = 5.00

CATEGORIAS = [
    "Streaming de Vídeo",
    "Música",
    "Jogos",
    "Leitura / Audiobooks",
    "Outro",
]


def dados_exemplo() -> list[dict]:
    """Retorna um conjunto inicial de assinaturas para demonstração rápida."""
    return [
        {
            "nome": "Netflix",
            "categoria": "Streaming de Vídeo",
            "valor_mensal": 44.90,
            "horas_uso_mes": 25.0,
        },
        {
            "nome": "Spotify",
            "categoria": "Música",
            "valor_mensal": 21.90,
            "horas_uso_mes": 40.0,
        },
        {
            "nome": "Prime Video",
            "categoria": "Streaming de Vídeo",
            "valor_mensal": 19.90,
            "horas_uso_mes": 3.0,
        },
        {
            "nome": "Disney+",
            "categoria": "Streaming de Vídeo",
            "valor_mensal": 43.90,
            "horas_uso_mes": 0.0,
        },
        {
            "nome": "Xbox Game Pass",
            "categoria": "Jogos",
            "valor_mensal": 35.99,
            "horas_uso_mes": 18.0,
        },
        {
            "nome": "Max",
            "categoria": "Streaming de Vídeo",
            "valor_mensal": 39.90,
            "horas_uso_mes": 4.0,
        },
    ]


def calcular_custo_por_hora(valor_mensal: float, horas_uso: float) -> float | None:
    """Calcula o custo por hora de uso. Retorna None se não houve uso no mês."""
    if horas_uso <= 0:
        return None
    return valor_mensal / horas_uso


def classificar_assinatura(valor_mensal: float, horas_uso: float) -> str:
    """Classifica uma assinatura de acordo com o custo por hora de utilização."""
    custo_hora = calcular_custo_por_hora(valor_mensal, horas_uso)
    if custo_hora is None:
        return "Sem uso (Desperdício)"
    if custo_hora <= LIMITE_OTIMO:
        return "Ótimo custo-benefício"
    if custo_hora <= LIMITE_REGULAR:
        return "Uso regular"
    return "Subutilizada"


def analisar_assinaturas(assinaturas: list[dict], orcamento_mensal: float) -> dict:
    """
    Processa a lista de assinaturas e gera: Totais mensal e anual, Lista de desperdícios (sem uso ou subutilizadas)
    e Plano de rodízio: quais manter agora dentro do orçamento e quais pausar
    """
    gasto_mensal_total = sum(a["valor_mensal"] for a in assinaturas)
    gasto_anual_total = gasto_mensal_total * 12

    enriquecidas = []
    for item in assinaturas:
        custo_h = calcular_custo_por_hora(item["valor_mensal"], item["horas_uso_mes"])
        status = classificar_assinatura(item["valor_mensal"], item["horas_uso_mes"])
        enriquecidas.append(
            {
                **item,
                "custo_por_hora": custo_h,
                "status": status,
            }
        )

    # Ordena priorizando menor custo por hora; serviços sem uso vão para o fim
    ordenadas = sorted(
        enriquecidas,
        key=lambda x: (
            x["custo_por_hora"] is None,
            x["custo_por_hora"] if x["custo_por_hora"] is not None else float("inf"),
            -x["horas_uso_mes"],
        ),
    )

    manter = []
    pausar_rodizio = []
    gasto_otimizado = 0.0

    for item in ordenadas:
        # Serviços sem uso nunca entram no plano recomendado
        if item["custo_por_hora"] is None:
            pausar_rodizio.append(item)
            continue

        if gasto_otimizado + item["valor_mensal"] <= orcamento_mensal:
            manter.append(item)
            gasto_otimizado += item["valor_mensal"]
        else:
            pausar_rodizio.append(item)

    desperdicios = [
        item
        for item in ordenadas
        if item["status"] in ("Sem uso (Desperdício)", "Subutilizada")
    ]

    economia_mensal = max(0.0, gasto_mensal_total - gasto_otimizado)

    return {
        "gasto_mensal_total": gasto_mensal_total,
        "gasto_anual_total": gasto_anual_total,
        "orcamento_mensal": orcamento_mensal,
        "gasto_otimizado": gasto_otimizado,
        "economia_mensal": economia_mensal,
        "economia_anual": economia_mensal * 12,
        "manter": manter,
        "pausar_rodizio": pausar_rodizio,
        "desperdicios": desperdicios,
        "ordenadas": ordenadas,
    }


def salvar_dados(assinaturas: list[dict], caminho: Path = ARQUIVO_DADOS) -> None:
    """Salva a lista de assinaturas em arquivo JSON."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", encoding="utf-8") as arquivo:
        json.dump(assinaturas, arquivo, ensure_ascii=False, indent=2)


def carregar_dados(caminho: Path = ARQUIVO_DADOS) -> list[dict]:
    """Carrega a lista de assinaturas do arquivo JSON, se existir."""
    if not caminho.exists():
        return []
    try:
        with caminho.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            if isinstance(dados, list):
                return dados
    except (json.JSONDecodeError, OSError):
        pass
    return []


def ler_float(mensagem: str, permitir_zero: bool = True) -> float:
    """Lê um número decimal do usuário aceitando vírgula ou ponto."""
    while True:
        bruto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(bruto)
            if valor < 0 or (not permitir_zero and valor == 0):
                print("  Erro: informe um valor positivo.")
                continue
            return valor
        except ValueError:
            print("  Erro: digite um número válido (ex: 39.90).")


def formatar_reais(valor: float) -> str:
    """Formata um número float no padrão monetário brasileiro."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def exibir_assinaturas(assinaturas: list[dict]) -> None:
    """Imprime a tabela de assinaturas cadastradas com métricas."""
    if not assinaturas:
        print("\nNenhuma assinatura cadastrada no momento.")
        return

    print("\n" + "=" * 86)
    print(f"{'#':<3} {'Serviço':<20} {'Categoria':<20} {'Valor':>10} {'Uso (h)':>8} {'R$/hora':>10}  Status")
    print("-" * 86)
    for idx, item in enumerate(assinaturas, start=1):
        custo_h = calcular_custo_por_hora(item["valor_mensal"], item["horas_uso_mes"])
        custo_str = formatar_reais(custo_h) if custo_h is not None else "—"
        status = classificar_assinatura(item["valor_mensal"], item["horas_uso_mes"])
        print(
            f"{idx:<3} {item['nome']:<20} {item['categoria']:<20} "
            f"{formatar_reais(item['valor_mensal']):>10} {item['horas_uso_mes']:>8.1f} "
            f"{custo_str:>10}  {status}"
        )
    print("=" * 86)
    total = sum(a["valor_mensal"] for a in assinaturas)
    print(f"Total mensal atual: {formatar_reais(total)}  |  Projeção anual: {formatar_reais(total * 12)}")


def exibir_relatorio(resultado: dict) -> None:
    """Exibe no terminal o diagnóstico completo e o plano de rodízio."""
    print("\n" + "=" * 72)
    print("DIAGNÓSTICO DE GASTOS E PLANO DE RODÍZIO")
    print("=" * 72)
    print(f"Gasto mensal atual:      {formatar_reais(resultado['gasto_mensal_total'])}")
    print(f"Projeção anual atual:    {formatar_reais(resultado['gasto_anual_total'])}")
    print(f"Orçamento desejado:      {formatar_reais(resultado['orcamento_mensal'])}")
    print(f"Gasto após otimização:   {formatar_reais(resultado['gasto_otimizado'])}")
    print(f"Economia mensal:         {formatar_reais(resultado['economia_mensal'])}")
    print(f"Economia anual estimada: {formatar_reais(resultado['economia_anual'])}")

    print("\n--- ALERTAS DE DESPERDÍCIO (sem uso ou subutilizadas) ---")
    if resultado["desperdicios"]:
        for item in resultado["desperdicios"]:
            custo_h = item["custo_por_hora"]
            detalhe = f"{formatar_reais(custo_h)}/h" if custo_h is not None else "0h de uso"
            print(
                f"  - {item['nome']} ({formatar_reais(item['valor_mensal'])}/mês): "
                f"{item['status']} [{detalhe}]"
            )
    else:
        print("  Nenhum desperdício identificado.")

    print("\n--- MANTER ATIVAS NESTE MÊS (melhor custo-benefício no orçamento) ---")
    if resultado["manter"]:
        for item in resultado["manter"]:
            print(
                f"  + {item['nome']} — {formatar_reais(item['valor_mensal'])}/mês "
                f"({item['horas_uso_mes']:.1f}h | {formatar_reais(item['custo_por_hora'])}/h)"
            )
    else:
        print("  Nenhuma assinatura coube no orçamento informado.")

    print("\n--- PAUSAR OU COLOCAR EM RODÍZIO PARA OS PRÓXIMOS MESES ---")
    if resultado["pausar_rodizio"]:
        for item in resultado["pausar_rodizio"]:
            motivo = "sem uso no mês" if item["custo_por_hora"] is None else "acima do teto mensal"
            print(f"  * {item['nome']} — {formatar_reais(item['valor_mensal'])}/mês ({motivo})")
    else:
        print("  Todas as assinaturas cabem no orçamento atual.")
    print("=" * 72)


def cadastrar_assinatura(assinaturas: list[dict]) -> None:
    """Coleta os dados de uma nova assinatura via terminal."""
    print("\n--- Nova Assinatura ---")
    nome = input("Nome do serviço (ex: Netflix, Spotify): ").strip()
    if not nome:
        print("  Cadastro cancelado: o nome não pode ficar vazio.")
        return

    print("Categorias disponíveis:")
    for i, cat in enumerate(CATEGORIAS, start=1):
        print(f"  {i}. {cat}")
    escolha = input("Escolha o número da categoria (Enter para 'Outro'): ").strip()
    if escolha.isdigit() and 1 <= int(escolha) <= len(CATEGORIAS):
        categoria = CATEGORIAS[int(escolha) - 1]
    else:
        categoria = "Outro"

    valor_mensal = ler_float("Valor mensal (R$): ", permitir_zero=False)
    horas_uso = ler_float("Horas estimadas de uso por mês: ", permitir_zero=True)

    assinaturas.append(
        {
            "nome": nome,
            "categoria": categoria,
            "valor_mensal": valor_mensal,
            "horas_uso_mes": horas_uso,
        }
    )
    print(f"Assinatura '{nome}' cadastrada com sucesso!")


def remover_assinatura(assinaturas: list[dict]) -> None:
    """Remove uma assinatura da lista pelo índice exibido."""
    exibir_assinaturas(assinaturas)
    if not assinaturas:
        return
    escolha = input("\nDigite o número da assinatura para remover (0 para cancelar): ").strip()
    if escolha.isdigit():
        idx = int(escolha)
        if 1 <= idx <= len(assinaturas):
            removida = assinaturas.pop(idx - 1)
            print(f"Assinatura '{removida['nome']}' removida.")
            return
    print("Operação cancelada.")


def executar_demo() -> None:
    """Executa uma demonstração não-interativa com dados de exemplo."""
    assinaturas = dados_exemplo()
    exibir_assinaturas(assinaturas)
    resultado = analisar_assinaturas(assinaturas, orcamento_mensal=110.00)
    exibir_relatorio(resultado)


def menu_principal() -> None:
    """Loop principal da interface de linha de comando."""
    assinaturas = carregar_dados()
    print("Bem-vindo ao Gerenciador de Assinaturas de Entretenimento!")
    if assinaturas:
        print(f"({len(assinaturas)} assinaturas carregadas de 'data/assinaturas.json')")

    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Cadastrar nova assinatura")
        print("2. Listar assinaturas e custo por hora")
        print("3. Remover assinatura")
        print("4. Analisar gastos e gerar plano de rodízio")
        print("5. Carregar dados de exemplo")
        print("6. Salvar dados em JSON")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_assinatura(assinaturas)
        elif opcao == "2":
            exibir_assinaturas(assinaturas)
        elif opcao == "3":
            remover_assinatura(assinaturas)
        elif opcao == "4":
            if not assinaturas:
                print("\nCadastre ao menos uma assinatura (ou carregue os dados de exemplo) antes de analisar.")
                continue
            orcamento = ler_float("\nQual o seu teto de gastos mensal com assinaturas (R$)? ", permitir_zero=False)
            resultado = analisar_assinaturas(assinaturas, orcamento)
            exibir_relatorio(resultado)
        elif opcao == "5":
            assinaturas = dados_exemplo()
            print(f"\n{len(assinaturas)} assinaturas de exemplo carregadas!")
            exibir_assinaturas(assinaturas)
        elif opcao == "6":
            salvar_dados(assinaturas)
            print("\nDados salvos com sucesso em 'data/assinaturas.json'.")
        elif opcao == "0":
            salvar_dados(assinaturas)
            print("Dados salvos. Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 0 a 6.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        executar_demo()
    else:
        menu_principal()
