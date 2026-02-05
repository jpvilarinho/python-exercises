#  Crie um código em Python que teste se o site pudim está acessível pelo computador usado.

from urllib.request import urlopen
from urllib.error import URLError

try:
    site = urlopen('http://www.uol.com.br')
except URLError:
    print('O site não está acessível no momento!')
else:
    print('O site foi acessado com sucesso!!')
