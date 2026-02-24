# 🚀 rapidIvory

Projeto gerado pela CLI do Amazon Bedrock AgentCore com o template `basic`.

```bash
agentcore create --template basic
```

---

## 📁 Estrutura do Projeto

```
rapidIvory/
├── src/
│   ├── main.py                 # Ponto de entrada da aplicação (ASGI + Starlette)
│   ├── mcp_client/
│   │   └── client.py           # Cliente MCP (GitHub, Streamable HTTP)
│   └── model/
│       └── load.py             # Instanciação do modelo (Amazon Bedrock)
├── test/                       # Testes pytest (adicione os seus aqui)
├── .bedrock_agentcore.yaml     # Configuração do AgentCore (deploy, dev, invoke)
├── .gitignore
├── cheatsheet.md
├── pyproject.toml
└── README.md
```

### `src/main.py`

Ponto de entrada principal. Utiliza o decorator `@app.entrypoint` do SDK do AgentCore para criar uma aplicação ASGI (Starlette) com o framework [Strands Agents](https://github.com/strands-agents/sdk-python).

- Define ferramentas personalizadas com o decorator `@tool`
- Integra o **Code Interpreter** do AgentCore
- Conecta ferramentas MCP (ex.: GitHub)
- Utiliza streaming assíncrono para respostas

### `src/mcp_client/client.py`

Implementa clientes MCP compatíveis com o Strands Agents:

- **GitHub MCP** — acesso à API do GitHub Copilot via `streamable_http_client`
- **Streamable HTTP** — cliente genérico para qualquer servidor MCP HTTP

### `src/model/load.py`

Instancia o provedor de modelo via Amazon Bedrock. Modelo padrão:

```
global.anthropic.claude-sonnet-4-5-20250929-v1:0
```

Utiliza autenticação IAM através da execution role configurada.

### `test/`

Diretório para testes. Nenhum teste é gerado por padrão — adicione suas definições `pytest` aqui.

---

## 🛠️ Desenvolvimento Local

### Pré-requisitos

Após a instalação, o ambiente virtual (`.venv`) já estará criado com as dependências instaladas.

### Passo a passo

1. **Ative o ambiente virtual:**

   ```bash
   source .venv/bin/activate
   ```

2. **Inicie o servidor local** (porta `8080`):

   ```bash
   agentcore dev
   ```

3. **Em outro terminal**, invoque o agente:

   ```bash
   agentcore invoke --dev "O que você pode fazer?"
   ```

   Ou via `cURL`:

   ```bash
   curl -X POST http://localhost:8080/invoke \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Quanto é 2+3?"}'
   ```

---

## ☁️ Deploy

1. **(Opcional)** Personalize o projeto antes do deploy:

   ```bash
   agentcore configure
   ```

   > Caso contrário, as configurações padrão em `.bedrock_agentcore.yaml` serão utilizadas.

2. **Faça o deploy** no Amazon Bedrock AgentCore:

   ```bash
   agentcore deploy
   ```

3. **Invoque o agente** na nuvem:

   ```bash
   agentcore invoke '{"prompt": "Conte uma piada"}'
   ```

---

## 💡 Próximos Passos

- **Criar ferramentas personalizadas** — adicione funções com `@tool` (como a `add_numbers` em `main.py`)
- **Customizar o system prompt** — edite o `system_prompt` em `src/main.py` para definir a personalidade do agente
- **Adicionar servidores MCP** — configure novos clientes em `src/mcp_client/client.py` (AgentCore Gateway ou qualquer servidor MCP HTTP)
- **Habilitar memória** — altere `memory.mode` no `.bedrock_agentcore.yaml` para que o agente lembre de conversas anteriores

---

## 📦 Dependências Principais

| Pacote | Descrição |
|---|---|
| `bedrock-agentcore` | SDK do Amazon Bedrock AgentCore |
| `strands-agents` | Framework de agentes (Strands) |
| `strands-agents-tools` | Ferramentas integradas (Code Interpreter, etc.) |
| `mcp` | Protocolo MCP (Model Context Protocol) |
| `aws-opentelemetry-distro` | Observabilidade e telemetria |
