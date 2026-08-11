import requests
import os

# ============================================================
#  PREENCHA AQUI
CLIENT_ID    = "SEU_CLIENT_ID"
ACCESS_TOKEN = "SEU_ACCESS_TOKEN"
CANAL        = "SEU_CANAL"
PASTA        = r"C:\emotes"
# ============================================================

headers = {
    "Client-Id": CLIENT_ID,
    "Authorization": f"Bearer {ACCESS_TOKEN}",
}

print(f"Buscando ID do canal '{CANAL}'...")
r = requests.get(f"https://api.twitch.tv/helix/users?login={CANAL}", headers=headers)
r.raise_for_status()
dados = r.json()

if not dados["data"]:
    print("Canal não encontrado.")
    exit(1)

broadcaster_id = dados["data"][0]["id"]
print(f"ID do canal: {broadcaster_id}")

print("Buscando emotes...")
r = requests.get(f"https://api.twitch.tv/helix/chat/emotes?broadcaster_id={broadcaster_id}", headers=headers)
r.raise_for_status()
emotes = r.json().get("data", [])

if not emotes:
    print("Nenhum emote personalizado encontrado.")
    exit(0)

print(f"{len(emotes)} emote(s) encontrado(s).")
os.makedirs(PASTA, exist_ok=True)

# template oficial da Twitch para emotes
TEMPLATE = r.json().get("template", "https://static-cdn.jtvnw.net/emoticons/v2/{{id}}/{{format}}/{{theme_mode}}/{{scale}}")

for emote in emotes:
    nome     = emote["name"]
    eid      = emote["id"]
    tipo     = emote.get("emote_type", "")
    formatos = emote.get("format", ["static"])
    escalas  = emote.get("scale", ["1.0"])

    fmt   = "animated" if "animated" in formatos else "static"
    escala = "3.0" if "3.0" in escalas else ("2.0" if "2.0" in escalas else "1.0")
    ext   = "gif" if fmt == "animated" else "png"

    url = (TEMPLATE
           .replace("{{id}}", eid)
           .replace("{{format}}", fmt)
           .replace("{{theme_mode}}", "dark")
           .replace("{{scale}}", escala))

    print(f"  [{ext.upper()}] {nome} ({tipo}) escala {escala}...", end=" ")
    try:
        img = requests.get(url, timeout=10)
        img.raise_for_status()
        caminho = os.path.join(PASTA, f"{nome}.{ext}")
        with open(caminho, "wb") as f:
            f.write(img.content)
        print("OK")
    except Exception as e:
        print(f"ERRO: {e}")

print(f"\nPronto! Emotes salvos em {PASTA}")
