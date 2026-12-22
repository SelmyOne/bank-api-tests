from api.models.credit_request import CreditRequest
from api.models.credit_repay_request import CreditRepayRequest
from db.account_db import get_account_balance


class TestCreditRepay:
    def test_credit_repay(self, api_manager, create_credit_user_request):
        account = api_manager.user_steps.create_account(create_credit_user_request)

        credit_request = CreditRequest(amount=5000, termMonths=12, accountId=account.id)
        credit_response = api_manager.user_steps.credit_request(create_credit_user_request, credit_request)

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account.id,
            amount=credit_response.amount
        )

        credit_repay_response = api_manager.user_steps.credit_repay(create_credit_user_request, credit_repay_request)

        assert credit_repay_response.creditId == credit_response.creditId
        assert credit_repay_response.amountDeposited == credit_repay_request.amount
        assert get_account_balance(account.id) == 0

    def test_credit_repay_invalid(self, api_manager, create_credit_user_request):
        account = api_manager.user_steps.create_account(create_credit_user_request)

        credit_request = CreditRequest(amount=5000, termMonths=12, accountId=account.id)
        credit_response = api_manager.user_steps.credit_request(create_credit_user_request, credit_request)

        balance_before = get_account_balance(account.id)
        repayment_amount = credit_response.amount - 1

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account.id,
            amount=repayment_amount
        )

        response = api_manager.user_steps.credit_repay_invalid(create_credit_user_request, credit_repay_request)
        balance_after = get_account_balance(account.id)
        assert balance_before == balance_after
