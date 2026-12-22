import pytest

from api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:
    def test_deposit_valid(self, api_manager, create_user_request):
        account = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(accountId=account.id, amount=1000)

        response = api_manager.user_steps.deposit(create_user_request, deposit_request)

        assert response.id == account.id
        assert response.balance == 1000


    def test_deposit_invalid(self, api_manager, create_user_request):
        deposit_request = DepositRequest(accountId=2147483647, amount=1000)

        response = api_manager.user_steps.deposit_invalid(create_user_request, deposit_request)

        assert "not found" in response.json()["error"]

