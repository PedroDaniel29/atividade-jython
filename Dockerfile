FROM eclipse-temurin:11-jre

RUN apt-get update && apt-get install -y wget && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN wget -O jython.jar "https://search.maven.org/remotecontent?filepath=org/python/jython-standalone/2.7.3/jython-standalone-2.7.3.jar"

COPY exemplo1.py exemplo2.py ./

CMD java -jar jython.jar exemplo1.py && \
    echo "\n--- Executando Exemplo 2 ---\n" && \
    java -jar jython.jar exemplo2.py