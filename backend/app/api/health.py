from fastapi import APIRouter

router = APIRouter(
    tags=["Health"]
)


@router.get("/")
async def home():

    return {

        "application": "MyJobAssistant",

        "status": "Running"

    }


@router.get("/health")
async def health():

    return {

        "status": "Healthy"

    }