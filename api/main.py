from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import trace

app = FastAPI(title="Recall Blast Radius API")

# The page at recall.lailarallc.com (Cloudflare Pages) only reads /api/scenarios.
# Allow that site, its pages.dev previews and local development; nothing else.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://recall.lailarallc.com",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_origin_regex=r"https://([a-z0-9-]+\.)?recall-blast-radius\.pages\.dev",
    allow_methods=["GET"],
    allow_headers=[],
)

app.include_router(trace.router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
