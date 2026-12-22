import requests

from api.models.login_user_response import LoginUserResponse
from api.requests.requester import Requester
from api.models.login_user_request import LoginUserRequest
from requests.models import Response
import requests



class LoginUserRequester(Requester):
    def post(self, login_user_request: LoginUserRequest) -> LoginUserResponse | Response:
        url=f"{self.base_url}/api/auth/token/login"
        response = requests.post(
            url=url,
            json=login_user_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        return LoginUserResponse(**response.json())



