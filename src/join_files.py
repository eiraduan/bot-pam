import pandas as pd
from pathlib import Path

def juntar_arquivos_excel(pasta_origem: Path):
    """
    Lê todos os arquivos .xlsx em uma pasta, os concatena em um único DataFrame
    e salva o resultado em um novo arquivo, substituindo o antigo se existir.

    Args:
        pasta_origem (Path): O objeto Path da pasta com os arquivos Excel.
    """
    # 1. Define o caminho do arquivo final
    nome_arquivo_saida = "PAM_RO_FINAL.xlsx"
    caminho_completo_saida = pasta_origem / nome_arquivo_saida
    
    # 2. Verifica se o arquivo final existe e o apaga
    if caminho_completo_saida.exists():
        print(f"Arquivo '{nome_arquivo_saida}' existente. Apagando...")
        caminho_completo_saida.unlink()
    
    print(f"Buscando arquivos na pasta: {pasta_origem}")
    
    lista_de_dataframes = []

    # Encontra todos os arquivos .xlsx que começam com "PAM_RO_"
    # E garante que o arquivo final não será lido acidentalmente
    arquivos_excel = sorted(list(pasta_origem.glob("PAM_RO_*.xlsx")))

    if not arquivos_excel:
        print("Não foram encontrados arquivos .xlsx para serem unidos.")
        return

    # Itera sobre cada arquivo e lê o conteúdo para um DataFrame
    for arquivo in arquivos_excel:
        print(f"Lendo arquivo: {arquivo.name}")
        try:
            df_temp = pd.read_excel(arquivo)
            lista_de_dataframes.append(df_temp)
        except Exception as e:
            print(f"Erro ao ler o arquivo {arquivo.name}: {e}")
            continue

    # Concatena todos os DataFrames da lista em um só
    df_final = pd.concat(lista_de_dataframes, ignore_index=True)

    # 3. Salva o novo DataFrame no arquivo
    df_final.to_excel(caminho_completo_saida, index=False)

    print("\nProcesso de união concluído com sucesso!")
    print(f"Todos os dados foram salvos no arquivo: {caminho_completo_saida}")
    print(f"O DataFrame final possui {len(df_final)} linhas.")


def main():
    diretorio_script = Path(__file__).parent
    pasta_origem_dados = diretorio_script.parent / "files"
    juntar_arquivos_excel(pasta_origem_dados)

# --- Exemplo de como usar no seu main.py ---
if __name__ == "__main__":
    # Simula o seu ambiente de projeto
    main()