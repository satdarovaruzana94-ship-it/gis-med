# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.default_api_base import BaseDefaultApi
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

from pydantic import Field, field_validator
from typing_extensions import Annotated
from openapi_server.models.batch_response import BatchResponse
from openapi_server.models.error import Error
from openapi_server.models.stock_balance_response import StockBalanceResponse
from openapi_server.models.writeoff_create_request import WriteoffCreateRequest
from openapi_server.models.writeoff_response import WriteoffResponse

router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/api/v1/batches/{batch_id}",
    responses={
        200: {"model": BatchResponse, "description": "Данные партии (pending, accepted или rejected)"},
        400: {"model": Error, "description": "Неправильные параметры или данные запроса"},
        500: {"model": Error, "description": "Внутренняя ошибка сервера"},
    },
    tags=["Партии"],
    summary="Получить статус и данные партии по ID",
    response_model_by_alias=True,
)
async def get_batch_by_id(
    batch_id: Annotated[int, Field(ge=1, description="PK таблицы batches")] = Path(..., description="PK таблицы batches", ge=1, examples=[101]),
) -> BatchResponse:
    if not BaseDefaultApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseDefaultApi.subclasses[0]().get_batch_by_id(batch_id)


@router.get(
    "/api/v1/stock/balance",
    responses={
        200: {"model": StockBalanceResponse, "description": "Актуальный остаток по GTIN"},
        400: {"model": Error, "description": "Неправильные параметры или данные запроса"},
        500: {"model": Error, "description": "Внутренняя ошибка сервера"},
    },
    tags=["Склад"],
    summary="Запрос остатков по GTIN",
    response_model_by_alias=True,
)
async def get_stock_balance(
    gtin: Annotated[str, Field(description="14-значный код препарата (GTIN)")] = Query(..., description="14-значный код препарата (GTIN)", alias="gtin", regex=r"^[0-9]{14}$", examples=["04607001234567"]),
) -> StockBalanceResponse:
    """Возвращает количество верифицированных упаковок на аптечном складе из products и marking_codes."""
    if not BaseDefaultApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseDefaultApi.subclasses[0]().get_stock_balance(gtin)


@router.post(
    "/api/v1/writeoffs",
    responses={
        200: {"model": WriteoffResponse, "description": "Препарат успешно списан по отделению"},
        400: {"model": Error, "description": "Неправильные параметры или данные запроса"},
        500: {"model": Error, "description": "Внутренняя ошибка сервера"},
    },
    tags=["Списания"],
    summary="Зарегистрировать списание препарата в отделение",
    response_model_by_alias=True,
)
async def create_writeoff(
    writeoff_create_request: WriteoffCreateRequest = Body(..., description=""),
) -> WriteoffResponse:
    """Выполняется Старшей медсестрой при выдаче упаковок в отделения больницы (таблица writeoffs)."""
    if not BaseDefaultApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseDefaultApi.subclasses[0]().create_writeoff(writeoff_create_request)
