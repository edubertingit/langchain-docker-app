"""
Aplicação principal com LangChain - Buscador de Notícias
"""
import logging
from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from pydantic import BaseModel

from chains import NewsAggregator

# Carrega variáveis de ambiente
load_dotenv()

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NewsRequest(BaseModel):
    """Modelo para requisição de notícias"""
    topic: str
    limit: int = 10


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação"""
    logger.info("🚀 Iniciando aplicação LangChain News API")
    yield
    logger.info("🛑 Encerrando aplicação LangChain News API")


# Criação da aplicação FastAPI
app = FastAPI(
    title="LangChain News API",
    description="API para buscar notícias reais sobre qualquer tema",
    version="1.0.0",
    lifespan=lifespan
)

# Monta arquivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health")
async def health_check():
    """Verifica a saúde da aplicação"""
    news_api_key = "✓ Configurada" if os.getenv("NEWS_API_KEY") else "✗ Não configurada"
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "message": "LangChain News API está funcionando",
            "news_api": news_api_key
        }
    )


@app.post("/news")
async def get_news(request: NewsRequest):
    """
    Endpoint para buscar notícias sobre um tema
    
    Body:
        - topic: Tema para buscar (ex: "inteligência artificial")
        - limit: Número de notícias (1-100, padrão: 10)
    
    Retorna:
        - 10 principais notícias com máximo 3 linhas de descrição cada
        - URL, fonte e data de publicação
    """
    # Valida o tema
    if not request.topic or len(request.topic.strip()) < 2:
        return JSONResponse(
            status_code=400,
            content={"error": "O tema deve ter pelo menos 2 caracteres"}
        )
    
    # Valida o limite
    if request.limit < 1 or request.limit > 100:
        return JSONResponse(
            status_code=400,
            content={"error": "O limite deve estar entre 1 e 100"}
        )
    
    try:
        aggregator = NewsAggregator()
        result = aggregator.get_news_by_topic(request.topic, request.limit)
        
        if result.get("error"):
            return JSONResponse(
                status_code=400,
                content=result
            )
        
        logger.info(f"Notícias encontradas para tema: {request.topic} - Total: {result.get('total_articles')}")
        
        return JSONResponse(
            status_code=200,
            content=result
        )
    
    except Exception as e:
        logger.error(f"Erro ao buscar notícias: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Erro ao buscar notícias: {str(e)}"}
        )


@app.get("/")
async def root():
    """Serve o frontend HTML"""
    return FileResponse("static/index.html", media_type="text/html")


@app.get("/api")
async def api_root():
    """Endpoint raiz da API"""
    return JSONResponse(
        status_code=200,
        content={
            "application": "LangChain News API",
            "version": "1.0.0",
            "description": "Busque as 10 principais notícias sobre qualquer tema",
            "endpoints": {
                "/": "GET - Frontend HTML",
                "/health": "GET - Verificar saúde da aplicação",
                "/news": "POST - Buscar notícias sobre um tema",
                "/docs": "GET - Documentação interativa (Swagger UI)"
            }
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
        log_level="info"
    )
