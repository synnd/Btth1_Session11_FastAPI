from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import HTTPException
from schemy import create_response


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exception: HTTPException):
        res = create_response(
            request,
            status_code=exception.status_code,
            message="Failed",
            error=exception.detail
        )
        return JSONResponse(
            content=res.model_dump(),
            status_code=res.status_code
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exception: RequestValidationError):
        res = create_response(
            request,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            message="Validation Error",
            error=exception.errors()
        )
        return JSONResponse(
            content=res.model_dump(),
            status_code=res.status_code
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exception: Exception):
        res = create_response(
            request,
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Failed",
            error=str(exception)
        )
        return JSONResponse(
            content=res.model_dump(),
            status_code=res.status_code
        )