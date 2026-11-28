@app.get("/", include_in_schema=False)
@app.get("/painel", include_in_schema=False)
def painel():
    return FileResponse(os.path.join(os.path.dirname(__file__), "static", "painel.html"))