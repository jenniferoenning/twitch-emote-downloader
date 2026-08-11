# twitch-emote-downloader

Script Python para baixar todos os emotes personalizados de um canal da Twitch (PNG e GIF) em alta resolução.

## O que ele faz

- Busca todos os emotes do canal via API oficial da Twitch (Helix)
- Detecta automaticamente se o emote é estático ou animado
- Baixa PNGs em resolução 3x e GIFs animados na maior escala disponível
- Salva tudo em uma pasta local com o nome de cada emote

## Pré-requisitos

- Python 3.7+
- Biblioteca `requests`

```bash
pip install requests
```

## Configuração

### 1. Criar um app na Twitch

1. Acesse [dev.twitch.tv/console](https://dev.twitch.tv/console) e faça login com sua conta Twitch
2. Clique em **Register Your Application**
3. Preencha:
   - **Name:** qualquer nome
   - **OAuth Redirect URLs:** `https://localhost`
   - **Category:** Other
4. Clique em **Create**
5. Clique em **Manage** no app criado e copie o **Client ID**
6. Clique em **New Secret** e copie o **Client Secret**

### 2. Gerar o Access Token

No terminal, rode:

```bash
curl -X POST "https://id.twitch.tv/oauth2/token" \
  -d "client_id=SEU_CLIENT_ID" \
  -d "client_secret=SEU_CLIENT_SECRET" \
  -d "grant_type=client_credentials"
```

> **Windows (PowerShell):** use `curl.exe` em vez de `curl` para evitar conflito com o alias do PowerShell.

A resposta será algo como:

```json
{"access_token":"abc123...","expires_in":5363824,"token_type":"bearer"}
```

Copie o valor de `access_token`.

### 3. Configurar o script

Abra o arquivo `baixar_emotes_twitch.py` e preencha as variáveis no topo:

```python
CLIENT_ID    = "seu_client_id_aqui"
ACCESS_TOKEN = "seu_access_token_aqui"
CANAL        = "nome_do_canal"
PASTA        = r"C:\emotes"        # caminho onde os arquivos serão salvos
```

## Uso

```bash
python baixar_emotes_twitch.py
```

O script vai exibir o progresso no terminal e salvar cada emote com seu nome original:

```
Buscando ID do canal 'jenni'...
ID do canal: 123456789
Buscando emotes...
37 emote(s) encontrado(s).
  [PNG] jenniLove (subscriptions) escala 3.0... OK
  [GIF] jenniShy (subscriptions) escala 3.0... OK
  [PNG] jenniHype (follower) escala 3.0... OK
  ...

Pronto! Emotes salvos em C:\emotes
```

## Estrutura dos arquivos gerados

```
C:\emotes\
├── jenniLove.png
├── jenniShy.gif
├── jenniHype.png
└── ...
```

## Observações

- O token de acesso expira em alguns dias. Se receber erro de autenticação, gere um novo com o mesmo `curl`.
- O script usa o campo `template` retornado pela própria API da Twitch para montar as URLs, garantindo compatibilidade com todos os formatos de ID de emote.
- Emotes animados são salvos como `.gif`, estáticos como `.png`.

## Licença

MIT
