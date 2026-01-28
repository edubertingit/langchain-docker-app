# 📤 Guia Seguro para Publicar no GitHub

## ✅ Antes de fazer Push

### 1. Verificar que .env não será commitado

```bash
# Confirme que .env está no .gitignore
cat .gitignore | grep "^.env$"

# Listou? Ótimo! Não vai ser commitado.
```

### 2. Verificar arquivos staged

```bash
# Ver o que será commitado
git status

# Confirme que NÃO aparece:
# - .env
# - .env.local
# - Arquivos com chaves
```

### 3. Remover .env do staging (se necessário)

```bash
# Se .env foi acidentalmente adicionado
git rm --cached .env
git commit -m "chore: remove .env from tracking"
```

## 🚀 Passo a Passo Seguro

### 1. Inicializar Git (se não estiver)

```bash
cd langchain-docker-app
git init
git add .
git commit -m "Initial commit: LangChain News API with Docker"
```

### 2. Conectar com GitHub

```bash
# Crie repositório vazio em github.com

# Adicione o remote
git remote add origin https://github.com/seu-usuario/langchain-docker-app.git

# Verifique o remote
git remote -v
```

### 3. Fazer Push com Segurança

```bash
# Antes de fazer push, verifique o que será enviado
git log --oneline -10

# Faça push
git branch -M main
git push -u origin main
```

### 4. Verificar no GitHub

- Acesse seu repositório
- Confirme que NÃO aparece arquivo `.env` 
- Confirme que aparecem:
  - ✅ `.env.example` (com placeholders)
  - ✅ `SEGURANCA.md`
  - ✅ `Dockerfile`
  - ✅ `docker-compose.yml`
  - ✅ `README.md`
  - ✅ `requirements.txt`

## 🔍 Verificação Final de Segurança

```bash
# 1. Listar arquivos que serão commitados
git status

# 2. Ver diferenças antes de commitar
git diff

# 3. Ver diferenças staged
git diff --cached

# 4. Contar arquivos que serão commitados
git ls-files | wc -l

# 5. Não deve incluir:
git ls-files | grep -E "\.env$|.*\.key$|.*secret.*"
```

## ❌ Problemas Comuns

### Problema: .env foi acidentalmente commitado

**Solução:**
```bash
# Se ainda não fez push:
git reset HEAD~1
git rm --cached .env
git commit -m "chore: remove .env"
git push

# Se já fez push (repositório privado):
# Revogue a chave e crie uma nova no site da NewsAPI
```

### Problema: Aparecem branches antigos

```bash
# Listar todos os branches
git branch -a

# Deletar branch local
git branch -d branch-name

# Deletar branch remoto
git push origin --delete branch-name
```

## 🌍 Publicar Repositório Público com Segurança

Se você quer deixar público:

### 1. Criar .env.example com dados fictícios

```env
# .env.example
NEWS_API_KEY=seu_news_api_key_aqui
DEBUG=False
LOG_LEVEL=INFO
HOST=0.0.0.0
PORT=8000
```

### 2. Adicionar instruções no README

```markdown
## Configuração

1. Copie `.env.example` para `.env`
   ```bash
   cp .env.example .env
   ```

2. Configure suas chaves no `.env`
   - Obtenha NewsAPI em https://newsapi.org

3. Execute
   ```bash
   docker-compose up
   ```
```

### 3. Criar CONTRIBUTING.md

```markdown
# Contribuindo

## Segurança

- NUNCA commitar `.env` com dados reais
- NUNCA expor API keys no código
- Sempre usar variáveis de ambiente
```

## 📋 Checklist Antes de Push

- [ ] `.env` criado e não commitado
- [ ] `.env.example` com placeholders
- [ ] `.gitignore` contém `.env`
- [ ] Nenhuma key no código-fonte
- [ ] `SEGURANCA.md` incluído
- [ ] Logs não expõem secrets
- [ ] Dockerfile não copia .env
- [ ] README explica como configurar
- [ ] Executado `git status` e confirma
- [ ] Executado `git log` e revisa commits

## 🔐 Status Atual

```bash
✅ .env protegido no .gitignore
✅ .env.example com placeholders
✅ Nenhuma key no código
✅ Pronto para publicar
```

## 🚀 Comando Final

```bash
# Se tudo ok:
git add -A
git commit -m "docs: add security guidelines"
git push origin main

# Verifique em:
# https://github.com/seu-usuario/langchain-docker-app
```

---

**Lembrete:** Quando clonar ou compartilhar o projeto, sempre:
1. Copie `.env.example` para `.env`
2. Adicione suas chaves reais
3. NUNCA commite `.env`

