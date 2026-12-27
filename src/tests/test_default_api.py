# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field, field_validator  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from openapi_server.models.batch_response import BatchResponse  # noqa: F401
from openapi_server.models.error import Error  # noqa: F401
from openapi_server.models.stock_balance_response import StockBalanceResponse  # noqa: F401
from openapi_server.models.writeoff_create_request import WriteoffCreateRequest  # noqa: F401
from openapi_server.models.writeoff_response import WriteoffResponse  # noqa: F401


def test_get_batch_by_id(client: TestClient):
    """Test case for get_batch_by_id

    Получить статус и данные партии по ID
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/api/v1/batches/{batch_id}".format(batch_id=101),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_get_stock_balance(client: TestClient):
    """Test case for get_stock_balance

    Запрос остатков по GTIN
    """
    params = [("gtin", '04607001234567')]
    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/api/v1/stock/balance",
    #    headers=headers,
    #    params=params,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_create_writeoff(client: TestClient):
    """Test case for create_writeoff

    Зарегистрировать списание препарата в отделение
    """
    writeoff_create_request = openapi_server.WriteoffCreateRequest()

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/api/v1/writeoffs",
    #    headers=headers,
    #    json=writeoff_create_request,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

