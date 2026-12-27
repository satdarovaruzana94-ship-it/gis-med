# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field, field_validator
from typing_extensions import Annotated
from openapi_server.models.batch_response import BatchResponse
from openapi_server.models.error import Error
from openapi_server.models.stock_balance_response import StockBalanceResponse
from openapi_server.models.writeoff_create_request import WriteoffCreateRequest
from openapi_server.models.writeoff_response import WriteoffResponse


class BaseDefaultApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseDefaultApi.subclasses = BaseDefaultApi.subclasses + (cls,)
    async def get_batch_by_id(
        self,
        batch_id: Annotated[int, Field(ge=1, description="PK таблицы batches")],
    ) -> BatchResponse:
        ...


    async def get_stock_balance(
        self,
        gtin: Annotated[str, Field(description="14-значный код препарата (GTIN)")],
    ) -> StockBalanceResponse:
        """Возвращает количество верифицированных упаковок на аптечном складе из products и marking_codes."""
        ...


    async def create_writeoff(
        self,
        writeoff_create_request: WriteoffCreateRequest,
    ) -> WriteoffResponse:
        """Выполняется Старшей медсестрой при выдаче упаковок в отделения больницы (таблица writeoffs)."""
        ...
