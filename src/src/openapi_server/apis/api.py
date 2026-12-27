# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.api_base import BaseApi
import openapi_server.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from openapi_server.models.error import Error
from openapi_server.models.verify_packages_request import VerifyPackagesRequest
from openapi_server.models.verify_packages_response import VerifyPackagesResponse

router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/api/v1/packages/verify",
    responses={
        202: {"model": VerifyPackagesResponse, "description": "Массив кодов принят в асинхронную проверку"},
        400: {"model": Error, "description": "Неправильные параметры или данные запроса"},
        500: {"model": Error, "description": "Внутренняя ошибка сервера"},
    },
    tags=["Проверка кодов"],
    summary="Асинхронная проверка массива DataMatrix кодов",
    response_model_by_alias=True,
)
async def verify_packages(
    verify_packages_request: VerifyPackagesRequest = Body(..., description=""),
) -> VerifyPackagesResponse:
    """Передает массив отсканированных кодов в ИС «Честный Знак». При валидности кодов партия оприходуется; при выявлении невалидных кодов формируется акт расхождений и партия блокируется. """
    if not BaseApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseApi.subclasses[0]().verify_packages(verify_packages_request)
