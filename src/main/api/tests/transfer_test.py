from api.models.deposit_request import DepositRequest
from api.models.transfer_request import TransferRequest
from src.main.db.account_db import get_account_balance


class TestTransfer:
    def test_transfer(self, api_manager, create_user_request):
        sender = api_manager.user_steps.create_account(create_user_request)
        receiver = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(accountId=sender.id, amount=3000)
        deposit_response = api_manager.user_steps.deposit(create_user_request, deposit_request)

        transfer_request = TransferRequest(fromAccountId=sender.id, toAccountId=receiver.id, amount=500)
        transfer_response = api_manager.user_steps.transfer(create_user_request, transfer_request)

        assert transfer_response.fromAccountIdBalance == 2500
        sender_balance = get_account_balance(sender.id)
        assert sender_balance == 2500
        receiver_balance = get_account_balance(receiver.id)
        assert receiver_balance == 500

    def test_transfer_invalid(self, api_manager, create_user_request):
        sender = api_manager.user_steps.create_account(create_user_request)
        receiver = api_manager.user_steps.create_account(create_user_request)

        deposit_request = DepositRequest(accountId=sender.id, amount=3000)
        deposit_response = api_manager.user_steps.deposit(create_user_request, deposit_request)

        transfer_request = TransferRequest(fromAccountId=sender.id, toAccountId=receiver.id, amount=499)

        sender_before = get_account_balance(sender.id)
        receiver_before = get_account_balance(receiver.id)

        response = api_manager.user_steps.transfer_invalid(create_user_request, transfer_request)

        sender_after = get_account_balance(sender.id)
        receiver_after = get_account_balance(receiver.id)

        assert sender_after == sender_before
        assert receiver_after == receiver_before
