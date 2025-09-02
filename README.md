# 🤖 whatsapp-ai-chatbot

<p align="center">
  <img src="https://skillicons.dev/icons?i=python" width="50"/>
  <img src="https://cdn.simpleicons.org/flask/000000/ffffff" width="50"/>
  <img src="https://cdn.simpleicons.org/openai/412991/ffffff" width="50"/>
  <img src="https://cdn.simpleicons.org/whatsapp/25D366/ffffff" width="50"/>
  <img src="https://cdn.simpleicons.org/gnometerminal/FF6600/ffffff" width="50"/>
</p>

---

## 📌 Sobre o Projeto

Este é um **chatbot inteligente para WhatsApp** desenvolvido em **Python + Flask**, integrado à **API da OpenAI** e à **WhatsApp Cloud API (Meta)**.

O bot foi configurado como **assistente virtual da Clínica Vida & Saúde**, capaz de:

- Responder de forma educada e profissional.
- Informar horários de funcionamento, endereço e telefone.
- Listar especialidades médicas e convênios aceitos.
- Orientar sobre agendamento de consultas.

> 🚀 Este projeto demonstra como unir **IA generativa** com **integração em mensageria real** para criar experiências de atendimento modernas.  
> 💡 O comportamento do bot pode ser totalmente alterado editando a instrução de **prompt system** no arquivo `server.py`.  
> Assim, você pode adaptar facilmente para **restaurante, e-commerce, suporte técnico, etc.**

---

## ⚙️ Tecnologias Utilizadas

- **Python 3 + Flask** → Servidor Web e Webhook.
- **OpenAI GPT-4o-mini** → Motor de IA para respostas inteligentes.
- **WhatsApp Cloud API (Meta)** → Canal de comunicação com usuários.
- **ngrok** → Exposição local do servidor Flask.
- **dotenv** → Gerenciamento de variáveis de ambiente.
- **logging** → Registro detalhado de conversas e eventos.

---

## 📂 Estrutura do Projeto

```
whatsapp-clinica-bot/
├── server.py          # Código principal (Flask + OpenAI + WhatsApp)
├── .env.example       # Exemplo de variáveis de ambiente
├── requirements.txt   # Dependências do Python
├── logs/              # Pasta de logs (criada automaticamente)
└── README.md          # Documentação
```

---

## 🔄 Fluxo de Funcionamento

```mermaid
flowchart TD
    A[Usuário no WhatsApp] -->|Mensagem| B[API WhatsApp Cloud - Meta]
    B -->|Webhook| C[Servidor Flask]
    C -->|Pergunta| D[OpenAI GPT-4o-mini]
    D -->|Resposta| C
    C -->|Mensagem via API| B
    B -->|Resposta entregue| A
```

---

## 🚀 Como Rodar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/SEUUSUARIO/whatsapp-clinica-bot.git
cd whatsapp-clinica-bot
```

### 2. Criar ambiente virtual e instalar dependências

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### 3. Criar arquivo `.env`

Copie o conteúdo do `.env.example` e preencha com seus dados:

```env
OPENAI_API_KEY=sk-xxxxxxx
WHATSAPP_TOKEN=EAAGxxxxxxx
PHONE_NUMBER_ID=796511553539810
WABA_ID=1457957528681692
VERIFY_TOKEN=clinica123
```

#### 🔑 Como preencher cada campo:

- **OPENAI_API_KEY** → Crie uma chave em [OpenAI API Keys](https://platform.openai.com/api-keys).
- **WHATSAPP_TOKEN** → No painel do [Meta for Developers](https://developers.facebook.com/), em **WhatsApp → Token de acesso**.
  - Para extender para **60 dias** use o [Access Token Debugger](https://developers.facebook.com/tools/debug/accesstoken/).
- **PHONE_NUMBER_ID** → Em **WhatsApp → Configurações**, campo _Identificação do número de telefone_.
- **WABA_ID** → Em **WhatsApp → Configurações**, campo _ID da conta do WhatsApp Business_.
- **VERIFY_TOKEN** → Um valor inventado (ex.: `clinica123`) que deve ser o mesmo no `.env` e no painel do Meta.

### 4. Baixar e configurar ngrok

- Baixe em [ngrok.com](https://ngrok.com/download).
- Adicione o caminho do .exe no PATH.
- Crie conta gratuita → copie seu **authtoken**.
- Configure no terminal:
  ```bash
  ngrok config add-authtoken SEUAUTHTOKEN
  ```

### 5. Rodar o servidor Flask

- Execute o arquivo server.py

```bash
python server.py
```

### 6. Expor com ngrok

- Abra outro terminal e execute o comando:

```bash
ngrok http 3000
```

Copie a URL pública, ex.:

```
https://abcd1234.ngrok-free.app
```

### 7. Configurar Webhook no Meta

No painel do app (Meta for Developers → WhatsApp → Configurações):

- **URL de callback** → `https://abcd1234.ngrok-free.app/webhook`
- **Token de verificação** → `clinica123`
- **Assinar campo** → `messages`

### 8. Testar no WhatsApp

- Cadastre seu número pessoal como **número verificado** no painel.
- Mande mensagem para o **número de teste** (ex.: `+1 555 181 3792`).
- O bot deve responder com informações da clínica ou com o serviço descrito no arquivo server.py.

---

## 📝 Logs

- Todas as interações são salvas em `logs/chatbot.log`.
- Cada execução gera logs com horário, mensagem recebida, resposta da OpenAI e status de envio ao WhatsApp.

Exemplo:

```
2025-08-28 15:48:09 [INFO] 👤 Mensagem recebida de 5519999255022: Ola tudo bem?
2025-08-28 15:48:09 [INFO] 🤖 Resposta da OpenAI: Olá! Tudo ótimo por aqui. Como posso ajudar você hoje?
2025-08-28 15:48:09 [INFO] 📤 Resposta enviada para 5519999255022: Olá! Tudo ótimo por aqui. Como posso ajudar você hoje?
```

---

## 🔮 Possíveis Extensões

- Alterar o **prompt system** no `server.py` para que o bot se comporte como:
  - Atendimento de restaurante (reservas, cardápio).
  - E-commerce (status de pedidos, recomendações).
  - Suporte técnico (FAQ, triagem automática).

Isso mostra a flexibilidade do projeto para diferentes áreas.

---

## ⚠️ Observações

- Em **modo Desenvolvimento**, só números **verificados** conseguem falar com o número de teste da Meta.
- Para **modo Produção**, é necessário adicionar um número de telefone oficial e configurar forma de pagamento.
- Tokens do WhatsApp expiram → sempre estenda para 60 dias antes do vencimento.

---

## 🔗 Projetos Relacionados

- [🍳 Culinary AI Chat – Assistente Web](https://github.com/KauaAissa/culinary-ai-chat)

---

## 📌 Autor

Desenvolvido por **Kauã Aissa** 💻
<img src="assets/blackcat.png" alt="Logo Gato Preto" width="120" align="right" />

🔗 [LinkedIn](https://www.linkedin.com/in/kauaaissa)  
🔗 [GitHub](https://github.com/KauaAissa)

---
