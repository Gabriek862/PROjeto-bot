# Bot de Vendas no Telegram

Este projeto é um bot de vendas desenvolvido para o Telegram, permitindo que os usuários escolham produtos e realizem pagamentos de forma simples e eficiente.

## Estrutura do Projeto

```
bot-vendas-telegram
├── src
│   ├── bot.py                # Ponto de entrada do bot
│   ├── handlers              # Manipuladores de mensagens
│   │   └── __init__.py
│   ├── payments              # Lógica de processamento de pagamentos
│   │   └── __init__.py
│   ├── products              # Lista de produtos disponíveis
│   │   └── __init__.py
│   └── utils                 # Funções utilitárias
│       └── __init__.py
├── requirements.txt          # Dependências do projeto
└── README.md                 # Documentação do projeto
```

## Instalação

1. Clone o repositório:
   ```
   git clone <URL_DO_REPOSITORIO>
   cd bot-vendas-telegram
   ```

2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

## Configuração

1. Crie um bot no Telegram e obtenha o token de acesso.
2. Configure o token no arquivo `src/bot.py`.

## Uso

1. Execute o bot:
   ```
   python src/bot.py
   ```

2. Interaja com o bot no Telegram, utilizando os comandos disponíveis para selecionar produtos e realizar pagamentos.

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.