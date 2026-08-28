Atividade: Interoperabilidade Python e Java com Jython

Link Vídeo Explicativo:

https://youtu.be/fIaKJXV8mUI

1. Definição Jython:
O Jython é uma implementação da linguagem Python escrita inteiramente em Java. Ele roda sobre a JVM, o que permite uma integração bidirecional e transparente entre as duas linguagens. Com o Jython, é possível escrever código usando a sintaxe clara e concisa do Python enquanto se importa e utiliza nativamente qualquer classe, biblioteca ou framework do ecossistema Java.

2. Descrição dos Programas Desenvolvidos:
- exemplo1.py - Gerenciador de repertório musical: Um script que instancia uma coleção do Java, adiciona elementos a ela e utiliza uma classe utilitária do Java para ordená-los. Em seguida, os dados são exibidos no terminal.
- exemplo2.py - Sistema de log de dados: Um script que captura a data atual, formata-a e escreve um relatório de execução em um arquivo de texto. Logo após, o arquivo é lido e seu conteúdo é exibido.

3. Classes e Bibliotecas Java Utilizadas
* No `exemplo1.py`:
  * `java.util.ArrayList`: Para criar a estrutura de dados dinâmica.
  * `java.util.Collections`: Para realizar a ordenação (`sort`) da lista.
* No `exemplo2.py`:
  * `java.util.Date`: Para capturar o momento exato da execução.
  * `java.text.SimpleDateFormat`: Para formatar a data para o padrão brasileiro.
  * `java.io.File`, `java.io.FileWriter`: Para criar e escrever no arquivo de texto.
  * `java.io.BufferedReader`, `java.io.FileReader`: Para ler o arquivo de texto gerado.

4. Integração Python e Java:
A interoperabilidade fica evidente na forma como a fronteira entre as linguagens desaparece no código. 
- Exemplo 1: Foi instanciado um `ArrayList` puramente Java, mas foi utilizado o laço de repetição nativo do Python (`for musica in repertorio:`) para iterar sobre esse objeto Java, demonstrando que o Jython traduz a estrutura iterável perfeitamente.
- Exemplo 2: O Java é responsável pela leitura (I/O) das linhas do arquivo através do `BufferedReader`, porém, logo após a leitura, a string resultante (Java) sofre a aplicação de um método nativo de string do Python (`.upper()`), unindo a robustez do I/O do Java com a facilidade de manipulação de strings do Python.

5. Instruções para Executar o Projeto:
- Este projeto foi empacotado em um contêiner Docker, contendo o Java e o executável standalone do Jython. Portanto, não é necessário instalar o Jython localmente.

Para executar, abra o terminal na raiz do projeto e siga os passos:

1. Construir a imagem Docker:
   ```bash
   docker build -t atividade-jython .

2. Executar os programas: 
docker run --rm atividade-jython