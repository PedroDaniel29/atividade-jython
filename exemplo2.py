# -*- coding: utf-8 -*-

from java.io import File, FileWriter, BufferedReader, FileReader
from java.util import Date
from java.text import SimpleDateFormat

print("Sistema de Log de Analise de Dados")

data_atual = Date()
formatador = SimpleDateFormat("dd/MM/yyyy HH:mm:ss")
data_formatada = formatador.format(data_atual)

nome_arquivo = "log_dados.txt"

print("Escrevendo relatorio no arquivo...")
arquivo_saida = FileWriter(File(nome_arquivo))
arquivo_saida.write("Log gerado em: " + data_formatada + "\n")
arquivo_saida.write("Acao: Iniciando modelagem conceitual.\n")
arquivo_saida.write("Status: Sucesso.\n")
arquivo_saida.close()

print("\nLendo o conteudo salvo no disco:")
leitor = BufferedReader(FileReader(nome_arquivo))

linha = leitor.readLine()
while linha is not None:
    print(">> " + linha.upper())
    linha = leitor.readLine()

leitor.close()