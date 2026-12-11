from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions import ItemNotFoundError
from app.routers import items

app = FastAPI(title="Production Ready FastAPI Service")
app.include_router(items.router)


@app.exception_handler(ItemNotFoundError)
async def item_not_found_handler(request: Request, exc: ItemNotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})
