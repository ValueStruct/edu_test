from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Immanuel Kant Philosophy",
    description="A tribute to the philosophy of Immanuel Kant",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "page_title": "Home"})

@app.get("/biography", response_class=HTMLResponse)
async def read_biography(request: Request):
    return templates.TemplateResponse("biography.html", {"request": request, "page_title": "Biography"})

@app.get("/philosophy", response_class=HTMLResponse)
async def read_philosophy(request: Request):
    return templates.TemplateResponse("philosophy.html", {"request": request, "page_title": "Philosophy"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
