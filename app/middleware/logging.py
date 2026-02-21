def add_logging_middleware(app):
    @app.middleware("http")
    async def log_requests(request, call_next):
        print(f"Incoming: {request.method} {request.url}", flush=True)
        response = await call_next(request)
        return response
