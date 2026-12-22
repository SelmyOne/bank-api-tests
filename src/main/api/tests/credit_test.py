from api.models.credit_request import CreditRequest
from src.main.db.account_db import get_account_balance

class TestCredit:
    def test_user_credit_request(self, api_manager, create_credit_user_request):
        account = api_manager.user_steps.create_account(create_credit_user_request)

        credit_request = CreditRequest(amount=5000, termMonths=12, accountId=account.id)
        response = api_manager.user_steps.credit_request(create_credit_user_request, credit_request)

        assert response.amount == credit_request.amount
        assert response.termMonths == credit_request.termMonths
        assert response.balance == 5000
        # BUG: Название поля ID счёта не соответствует документации Swagger.
        # Ожидаемый результат: сервер возвращает поле accountId.
        # Фактический результат: сервер возвращает поле id.
        assert response.id == account.id
        assert get_account_balance(account.id) == 5000

    def test_user_credit_request_invalid(self, api_manager, create_user_request):
        account = api_manager.user_steps.create_account(create_user_request)

        credit_request = CreditRequest(amount=5000, termMonths=12, accountId=account.id)

        balance_before = get_account_balance(account.id)
        response = api_manager.user_steps.credit_request_invalid(create_user_request, credit_request)
        balance_after = get_account_balance(account.id)

        assert balance_before == balance_after


