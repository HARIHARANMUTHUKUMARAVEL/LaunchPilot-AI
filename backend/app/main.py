from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.chat import router
from api.report import router as report_router
from api.pdf import router as pdf_router
from api.agent_chat import router as agent_chat_router
from api.change import router as change_router
from api.business_memory import router as business_memory_router
from api.milestone import router as milestone_router
from api.roadmap_router import router as roadmap_router
from api.roadmap_chat_router import router as roadmap_chat_router
from routers.business_health_router import router as business_health_router
from routers.timeline_router import router as timeline_router
from api.command_center import router as command_center_router
from routers.auth import router as auth_router

app = FastAPI(
    title="LaunchPilot AI",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(router)
app.include_router(report_router)
app.include_router(pdf_router)
app.include_router(agent_chat_router)
app.include_router(change_router)
app.include_router(business_memory_router)
app.include_router(milestone_router)
app.include_router(roadmap_router)
app.include_router(roadmap_chat_router)
app.include_router(business_health_router)
app.include_router(timeline_router)
app.include_router(command_center_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "LaunchPilot AI is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }