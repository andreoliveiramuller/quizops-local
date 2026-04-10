from fastapi import FastAPI
from prometheus_client import Counter, Histogram, make_asgi_app
from time import perf_counter
import random

app = FastAPI(title="QuizOps Local")

QUESTOES = [
    {
        "id": 1,
        "tema": "Git",
        "enunciado": "Qual comando envia commits locais para o repositório remoto?",
        "resposta": "git push"
    },
    {
        "id": 2,
        "tema": "Docker",
        "enunciado": "Qual arquivo descreve como construir uma imagem Docker?",
        "resposta": "Dockerfile"
    },
    {
        "id": 3,
        "tema": "CI/CD",
        "enunciado": "Qual arquivo costuma definir um pipeline do GitLab CI?",
        "resposta": ".gitlab-ci.yml"
    }
]

REQUESTS_TOTAL = Counter(
    "quizops_requests_total",
    "Total de requisições ao endpoint de questão aleatória"
)

REQUEST_LATENCY = Histogram(
    "quizops_request_latency_seconds",
    "Latência do endpoint de questão aleatória"
)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)


@app.get("/")
def home():
    return {
        "mensagem": "QuizOps Local no ar",
        "endpoints": ["/health", "/questions", "/questions/random", "/metrics"]
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/questions")
def listar_questoes():
    return {"total": len(QUESTOES), "questoes": QUESTOES}


@app.get("/questions/random")
def questao_aleatoria():
    inicio = perf_counter()
    try:
        questao = random.choice(QUESTOES)
        return questao
    finally:
        REQUESTS_TOTAL.inc()
        REQUEST_LATENCY.observe(perf_counter() - inicio)