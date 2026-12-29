# Scripts Python

Scripts utilitários em Python. Os dois usam só a biblioteca padrão, então não é preciso instalar nada além do Python 3.

## remove-prefixo.py

Remove um prefixo do nome dos arquivos de uma pasta.

```bash
python3 remove-prefixo.py /caminho/da/pasta "prefixo_"
```

Com esse comando, `prefixo_aula1.mp4` vira `aula1.mp4`. Se a pasta ou o prefixo não forem informados, o script pergunta.

Se já existir um arquivo com o nome final, o script mostra um aviso e não renomeia.

## buscaIP2Json.py

Lista as faixas de IP de um arquivo JSON no formato do [ip-ranges.json da AWS](https://ip-ranges.amazonaws.com/ip-ranges.json). Mostra só as faixas IPv4 de `us-east-1` e `GLOBAL`, em ordem e sem repetição.

```bash
python3 buscaIP2Json.py ip-ranges.json
```

## Criar ambiente virtual no Python

Criar ambiente virtual
```bash
python3 -m venv venv
```
Ativar ambiente virtual
```bash
source venv/bin/activate
```
Desativar ambiente virtual
```bash
deactivate
```

## Criar .exe com PyInstaller

```bash
py -m PyInstaller --onefile remove-prefixo.py
```
