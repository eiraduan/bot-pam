import download
import clean_table
import create_table_map
import insert
import join_files

print("Baixando os dados")
download.main()

print("Juntados os arquivos")
join_files.main()

print("Limpando a tabela da 'dados_pam' e apagando a tabela 'dados_pam_mapa'")
clean_table.main()

print("Inserindo dados na tabela 'dados_pam'")
insert.main()

print("Criando a tabela do mapa da pam 'dados_pam_mapa'")
create_table_map.main()

