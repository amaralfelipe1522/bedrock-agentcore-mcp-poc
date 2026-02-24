# SDK + Starter Toolkit (CLI)
pip install bedrock-agentcore bedrock-agentcore-starter-toolkit

agentcore create -p meu-agente

Fluxo de desenvolvimento
# 1. Ativar o virtualenv
source .venv/bin/activate

# 2. Rodar localmente (servidor dev na porta 8080)
agentcore dev

# 3. Em outro terminal, testar
agentcore invoke --dev '{"prompt": "Quanto é 2 + 3?"}'

# 4. Quando pronto, fazer deploy na AWS
agentcore deploy

# 5. Invocar o agente na nuvem
agentcore invoke '{"prompt": "Conte uma piada"}'
💡 Sugestões de próximos passos
Criar suas próprias tools — basta adicionar funções com @tool (como a add_numbers)
Habilitar memória — mude memory.mode no .bedrock_agentcore.yaml para que o agente lembre de conversas anteriores por sessão ou usuário:

    agentcore invoke --dev '{
    "prompt": "Quanto é 2+3?",
    "session_id": "sess-123",
    "user_id": "felipe",
    "user_prefs": {"level": "iniciante", "lang": "pt-BR"}
    }'

Customizar o system prompt no main.py para definir a personalidade/comportamento do agente
Trocar ou adicionar servidores MCP em client.py para dar mais capacidades ao agente (AgentCore Gateway ou qualquer MCP server http)

Chamada via cURL:
curl -X POST http://localhost:8080/invoke \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Quanto é 2+3?"}'
