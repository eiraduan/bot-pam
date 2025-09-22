import sidrapy
import datetime
from pathlib import Path

def main():
    # --- Configuração Inicial ---
    # Define o ano atual a partir da data do sistema
    date_now = datetime.datetime.now().year

    # Define o ano inicial para a busca de dados
    first_year = 2019

    # --- Gerenciamento de Caminhos e Pastas ---
    # Obtém o caminho do diretório onde o script está sendo executado (ex: 'src')
    diretorio_script = Path(__file__).parent

    # Sobe um nível para o diretório raiz do projeto (ex: 'MeuProjeto')
    diretorio_projeto = diretorio_script.parent

    # Exemplo de como usar o diretório do projeto:
    # Criar uma pasta 'dados' dentro do diretório do projeto, se ela não existir.
    pasta_dados = diretorio_projeto / "files"
    pasta_dados.mkdir(parents=True, exist_ok=True)
    print(f"Pasta de dados criada ou já existente em: {pasta_dados}")

    print("Iniciando o processo de download de arquivos anuais...")

    # database 
    # ro_municipios_2022

    # Lista com os códigos dos municípios do estado de Rondônia (extraídos da URL)
    codigos_municipios_ro = [
        "1100106", "1100205", "1100015", "1100023", "1100049", "1100056",
        "1100064", "1100080", "1100098", "1100114", "1100122", "1100155",
        "1100189", "1100254", "1100288", "1100304", "1100320", "1100338",
        "1100130", "1100148", "1100296", "1100346", "1100031", "1100379",
        "1100452", "1100924", "1100940", "1101435", "1101450", "1101468",
        "1101476", "1101484", "1101492", "1101559", "1101757", "1100072",
        "1100262", "1100403", "1100502", "1100601", "1100700", "1100809",
        "1100908", "1101005", "1101104", "1101203", "1101302", "1101401",
        "1101500", "1101609", "1101708", "1101807"
    ]

    # Converte a lista para uma string única separada por vírgulas
    municipios_str = ",".join(codigos_municipios_ro)

    # Faz a requisição à API do SIDRA usando o sidrapy
    for year in range(first_year, date_now):
        try:
            dados_sidra = sidrapy.get_table(
                table_code="5457",
                territorial_level="6",
                ibge_territorial_code=municipios_str,
                period=f"{year}",
                variable="all",
                classifications={"782": "0,40129,40092,45982,40329,40130,40099,40100,40101,40102,40103,40131,40136,40104,40105,40137,40468,40138,40139,40140,40141,40330,40106,40331,40142,40143,40107,40108,40109,40144,40145,40146,40147,40110,40111,40112,40148,40113,40114,40149,40150,40115,40151,40152,40116,40260,40117,40261,40118,40119,40262,40263,40264,40120,40121,40122,40265,40266,40267,40268,40269,40123,40270,40124,40125,40271,40126,40127,40128,40272,40273,40274"}
            )


            nome_arquivo = f"PAM_RO_{year}.xlsx"
            caminho_completo = pasta_dados / nome_arquivo
            dados_sidra.columns = dados_sidra.iloc[0]
            dados_sidra = dados_sidra.iloc[1:,]
            dados_sidra.to_excel(caminho_completo, index=False)

            print(f"Arquivo 'PAM_RO_{year}.xlsx' gerado com sucesso!")

        except Exception as e:
            print(f"Ocorreu um erro ao gerar o arquivo Excel: {e}")

if __name__ == "__main__":
    main()

