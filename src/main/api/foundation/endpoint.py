from dataclasses import dataclass
from enum import Enum

from api.models.create_account_response import CreateAccountResponse
from api.models.create_user_request import CreateUserRequest
from api.models.create_user_response import CreateUserResponse
from api.models.credit_repay_request import CreditRepayRequest
from api.models.credit_repay_response import CreditRepayResponse
from api.models.credit_request import CreditRequest
from api.models.credit_response import CreditResponse
from api.models.login_user_request import LoginUserRequest
from api.models.login_user_response import LoginUserResponse
from api.models.transfer_request import TransferRequest
from api.models.transfer_response import TransferResponse
from src.main.api.models.base_model import BaseModel
from typing import Optional, Type
from api.models.deposit_request import DepositRequest
from api.models.deposit_response import DepositResponse



@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url="/api/admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = "/api/admin/users",
        response_model = None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model = LoginUserRequest,
        url = "/api/auth/token/login",
        response_model = LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/api/account/create",
        response_model = CreateAccountResponse
    )

    DEPOSIT = EndpointConfiguration(
        request_model=DepositRequest,
        url="/api/account/deposit",
        response_model=DepositResponse
    )

    TRANSFER = EndpointConfiguration(
        request_model = TransferRequest,
        url="/api/account/transfer",
        response_model=TransferResponse
    )

    CREDIT_REQUEST = EndpointConfiguration(
        request_model = CreditRequest,
        url="/api/credit/request",
        response_model=CreditResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        request_model = CreditRepayRequest,
        url="/api/credit/repay",
        response_model=CreditRepayResponse
    )