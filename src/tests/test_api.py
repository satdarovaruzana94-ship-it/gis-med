# coding: utf-8

from fastapi.testclient import TestClient


from openapi_server.models.error import Error  # noqa: F401
from openapi_server.models.verify_packages_request import VerifyPackagesRequest  # noqa: F401
from openapi_server.models.verify_packages_response import VerifyPackagesResponse  # noqa: F401


def test_verify_packages(client: TestClient):
    """Test case for verify_packages

    Асинхронная проверка массива DataMatrix кодов
    """
    verify_packages_request = openapi_server.VerifyPackagesRequest()

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/api/v1/packages/verify",
    #    headers=headers,
    #    json=verify_packages_request,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

