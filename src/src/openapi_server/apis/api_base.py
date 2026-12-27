# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from openapi_server.models.error import Error
from openapi_server.models.verify_packages_request import VerifyPackagesRequest
from openapi_server.models.verify_packages_response import VerifyPackagesResponse


class BaseApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseApi.subclasses = BaseApi.subclasses + (cls,)
    async def verify_packages(
        self,
        verify_packages_request: VerifyPackagesRequest,
    ) -> VerifyPackagesResponse:
        """Передает массив отсканированных кодов в ИС «Честный Знак». При валидности кодов партия оприходуется; при выявлении невалидных кодов формируется акт расхождений и партия блокируется. """
        ...
