"""
Módulo para buscar notícias reais via NewsAPI
"""
import requests
import os
from typing import List, Dict
from datetime import datetime, timedelta


class NewsAggregator:
    """Classe para agregar notícias de fontes reais"""
    
    def __init__(self):
        """Inicializa o agregador de notícias"""
        self.news_api_key = os.getenv("NEWS_API_KEY")
        self.news_api_url = "https://newsapi.org/v2/everything"
    
    def get_news_by_topic(self, topic: str, limit: int = 10) -> Dict:
        """
        Busca as principais notícias sobre um tópico
        
        Args:
            topic: Tema para buscar notícias
            limit: Número máximo de notícias (padrão: 10)
        
        Returns:
            Dict com notícias formatadas
        """
        
        if not self.news_api_key:
            return {
                "error": True,
                "message": "NEWS_API_KEY não configurada",
                "solution": "Configure NEWS_API_KEY no arquivo .env (obtenha em https://newsapi.org)"
            }
        
        try:
            # Data de 7 dias atrás para ter notícias recentes
            seven_days_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            
            params = {
                "q": topic,
                "sortBy": "relevancy",
                "language": "pt",
                "pageSize": limit,
                "from": seven_days_ago,
                "apiKey": self.news_api_key
            }
            
            response = requests.get(self.news_api_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get("status") != "ok":
                return {
                    "error": True,
                    "message": data.get("message", "Erro ao buscar notícias"),
                    "articles": []
                }
            
            # Formata as notícias
            articles = []
            for article in data.get("articles", [])[:limit]:
                # Limita descrição a 3 linhas (aprox 300 caracteres)
                description = article.get("description", "")
                if description:
                    description = description[:300] + "..." if len(description) > 300 else description
                
                articles.append({
                    "title": article.get("title", ""),
                    "description": description,
                    "url": article.get("url", ""),
                    "source": article.get("source", {}).get("name", ""),
                    "published_at": article.get("publishedAt", ""),
                    "image": article.get("urlToImage", "")
                })
            
            return {
                "error": False,
                "topic": topic,
                "total_articles": len(articles),
                "articles": articles
            }
        
        except requests.exceptions.RequestException as e:
            return {
                "error": True,
                "message": f"Erro ao conectar à API de notícias: {str(e)}",
                "articles": []
            }
        except Exception as e:
            return {
                "error": True,
                "message": f"Erro ao processar notícias: {str(e)}",
                "articles": []
            }
