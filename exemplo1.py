# -*- coding: utf-8 -*-

from java.util import ArrayList, Collections

print('Gerenciador de Repertório Musical')

repertorio = ArrayList()

repertorio.add('The Beatles - Let It Be')
repertorio.add('O Terno - Volta')
repertorio.add('The Strokes - Someday')

print('Musicas na lista: ', repertorio.size())

Collections.sort(repertorio)

print('Musicas ordenadas: ')

for musica in repertorio:
    print('- ' + musica)