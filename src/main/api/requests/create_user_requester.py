from http import HTTPStatus
from requests.models import Response
from api.models.create_user_request import CreateUserRequest
from api.models.create_user_response import CreateUserResponse
from api.requests.requester import Requester
import requests


class CreateUserRequester(Requester):
    def post(self, create_user_request: CreateUserRequest) -> CreateUserResponse | Response:
        url=f"{self.base_url}/api/admin/create"
        response = requests.post(
            url=url,
            json=create_user_request.model_dump(),
            headers=self.headers,
        )

        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return CreateUserResponse(**response.json())
        return response
