# 🔐 Guia de Segurança - LangChain News API

## ⚠️ IMPORTANTE: Proteção de Chaves de API

### O que NUNCA fazer:

```bash
❌ ERRADO: Commitar .env com chaves reais
❌ ERRADO: Colocar chaves em código fonte
❌ ERRADO: Compartilhar chaves em repositórios públicos
❌ ERRADO: Logar chaves em arquivos de erro
```

### O que fazer:

```bash
✅ CERTO: Usar .env.example com placeholders
✅ CERTO: Adicionar .env ao .gitignore
✅ CERTO: Usar variáveis de ambiente
✅ CERTO: Renovar chaves se comprometidas
```

## 📋 Checklist de Segurança

- [ ] **Chaves de API** - Guardadas apenas em `.env` local
- [ ] **Variáveis de Ambiente** - Configuradas no Docker via `env_file`
- [ ] **.gitignore** - `.env` está na lista de exclusão
- [ ] **`.env.example`** - Contém apenas placeholders
- [ ] **Logs** - Não contêm chaves sensíveis
- [ ] **Docker** - Não expõe chaves nos Dockerfiles

## 🔑 Como Gerenciar Chaves com Segurança

### 1. Gerar Nova Chave NewsAPI

```bash
# Acesse: https://newsapi.org/account
# Click em "Regenerate Key"
# Copie a nova chave
```

### 2. Atualizar .env localmente

```bash
# Edite o arquivo .env
NEWS_API_KEY=sua_nova_chave_gerada
```

### 3. Nunca commitar chaves reais

```bash
# Verificar se .env está no .gitignore
grep ".env" .gitignore

# Confirmar que .env não será commitado
git status  # .env NÃO deve aparecer aqui
```

### 4. Compartilhar apenas .env.example

```bash
# Apenas .env.example é commitado
# Ele contém:
NEWS_API_KEY=sua_news_api_key_aqui
```

## 🚀 Deploy Seguro

### Em Produção (GitHub Actions, Railway, Heroku):

1. **Adicione secretos no CI/CD:**
   ```yaml
   # Exemplo GitHub Actions
   env:
     NEWS_API_KEY: ${{ secrets.NEWS_API_KEY }}
   ```

2. **Configure variáveis no Docker:**
   ```bash
   docker run -e NEWS_API_KEY=$SECRET_KEY langchain-app
   ```

3. **Use arquivos .env separados:**
   ```
   .env.development   # Local
   .env.production    # Produção (nunca commitar)
   ```

## 🔍 Verificar se há keys expostas no Git

```bash
# Ver histórico de commits
git log --all --oneline

# Procurar por padrões de chaves (cuidado!)
git log -S "NEWS_API_KEY" --all

# Usar ferramentas especializadas
# - git-secrets: https://github.com/awslabs/git-secrets
# - truffleHog: https://github.com/trufflesecurity/trufflehog
```

## ⚠️ Se você acidentalmente commitou uma chave:

### Opção 1: Reescrever histórico (se repositório privado)
```bash
# Remove arquivo do histórico
git filter-branch --tree-filter 'rm -f .env' HEAD

# Force push (CUIDADO!)
git push --force
```

### Opção 2: Rotacionar a chave (MAIS SEGURO)
```bash
# 1. Revogue a chave no site da NewsAPI
# 2. Crie uma nova chave
# 3. Atualize .env localmente
# 4. Faça um novo commit
git add .env.example
git commit -m "chore: update env example"
git push
```

## 📦 Exemplo de Deploy Seguro com Docker

```bash
# Não exponha chaves no Dockerfile
docker build -t langchain-app .

# Passe chaves como variáveis
docker run \
  -e NEWS_API_KEY=$NEWS_API_KEY \
  -p 8000:8000 \
  langchain-app
```

## 🛡️ Ferramentas Recomendadas

1. **git-secrets** - Previne commit de chaves
   ```bash
   brew install git-secrets
   git secrets --install
   ```

2. **pre-commit** - Git hooks automáticos
   ```bash
   pip install pre-commit
   pre-commit install
   ```

3. **truffleHog** - Escaneia repositórios
   ```bash
   pip install truffleHog
   truffleHog filesystem .
   ```

## 📚 Recursos Adicionais

- [OWASP - Secret Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [12 Factor App - Config](https://12factor.net/config)
- [GitHub - Managing sensitive data](https://docs.github.com/en/code-security/secret-scanning)

## ✅ Status Atual do Projeto

| Aspecto | Status | Ação |
|---------|--------|------|
| .env protegido | ✅ | Nenhuma |
| .gitignore correto | ✅ | Nenhuma |
| Keys no código | ✅ | Nenhuma |
| Exemplo template | ✅ | Nenhuma |
| Documentação | ✅ | Leia este arquivo |

---

**Última atualização:** 28/01/2026
**Versão:** 1.0
