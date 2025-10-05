import boa
from eth_utils import to_wei

AMOUNT = to_wei(1, "ether")

# ------------------------------------------------------------------
#                           ETH CONTRACT
# ------------------------------------------------------------------

def test_fund(bet_contract, test_user):
    with boa.env.prank(test_user):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    contract_balance = boa.env.get_balance(bet_contract.address)

    assert contract_balance == AMOUNT
    assert bet_contract.participants_list(0) == test_user

def test_defualt(bet_contract, test_user):
    with boa.env.prank(test_user):
        boa.env.raw_call(bet_contract.address, data=b"", value=AMOUNT)

    contract_balance = boa.env.get_balance(bet_contract.address)

    assert contract_balance == AMOUNT
    assert bet_contract.participants_list(0) == test_user

def test_cannot_enter_twice(bet_contract, test_user):
    with boa.env.prank(test_user):
        bet_contract.redirect_fund_contract(value=AMOUNT)
        with boa.reverts("user already entered"):
            bet_contract.redirect_fund_contract(value=AMOUNT)

def test_cannot_enter_when_full(bet_contract, test_user, test_user_two, test_user_three):
    with boa.env.prank(test_user):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(test_user_two):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(test_user):
        with boa.reverts("session full"):
            bet_contract.redirect_fund_contract(value=AMOUNT)

def test_owner_can_payout(bet_contract, test_user, test_user_two, owner):
    with boa.env.prank(test_user):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(test_user_two):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(owner):
        bet_contract.payout_winner(1)

    contract_balance = boa.env.get_balance(bet_contract.address)
    winner_balance = boa.env.get_balance(test_user_two)
    loser_balance = boa.env.get_balance(test_user)

    assert contract_balance == 0
    assert bet_contract.check_participants_list() == 0
    assert not bet_contract.fully_entered()
    assert winner_balance == to_wei(3, "ether")
    assert loser_balance == to_wei(1, "ether")

def test_non_owner_cannot_payout(bet_contract, test_user, test_user_two, test_user_three):
    with boa.env.prank(test_user):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(test_user_two):
        bet_contract.redirect_fund_contract(value=AMOUNT)

    with boa.env.prank(test_user_three):
        with boa.reverts("not owner"):
            bet_contract.payout_winner(1)

# ------------------------------------------------------------------
#                          USDC CONTRACT
# ------------------------------------------------------------------

def test_usdc_deposit_works(bet_contract_usdc, test_user, owner, deploy_test_token):
    with boa.env.prank(owner):
        deploy_test_token.mint(test_user, 100)

    with boa.env.prank(test_user):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    assert deploy_test_token.balanceOf(bet_contract_usdc.address) == 10
    assert deploy_test_token.balanceOf(test_user) == 90

def test_usdc_cannot_enter_when_full(bet_contract_usdc, owner, test_user, test_user_two, test_user_three, deploy_test_token):
    with boa.env.prank(owner):
        deploy_test_token.mint(test_user, 100)
        deploy_test_token.mint(test_user_two, 100)
        deploy_test_token.mint(test_user_three, 100)

    with boa.env.prank(test_user):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    with boa.env.prank(test_user_two):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)

    with boa.env.prank(test_user_three):
        with boa.reverts("session full"):
            deploy_test_token.approve(bet_contract_usdc, 10)
            bet_contract_usdc.fund_contract(10)

    assert deploy_test_token.balanceOf(bet_contract_usdc.address) == 20
        
def test_usdc_cannot_double_enter(bet_contract_usdc, owner, test_user, deploy_test_token):
    with boa.env.prank(owner):
        deploy_test_token.mint(test_user, 100)
    
    with boa.env.prank(test_user):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
        with boa.reverts("user already entered"):
            deploy_test_token.approve(bet_contract_usdc, 10)
            bet_contract_usdc.fund_contract(10)

def test_usdc_owner_can_payout(bet_contract_usdc, owner, test_user, test_user_two, deploy_test_token):
    with boa.env.prank(owner):
        deploy_test_token.mint(test_user, 100)
        deploy_test_token.mint(test_user_two, 100)

    with boa.env.prank(test_user):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    with boa.env.prank(test_user_two):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    with boa.env.prank(owner):
        bet_contract_usdc.payout_winner(0)

    assert deploy_test_token.balanceOf(test_user) == 110
    assert deploy_test_token.balanceOf(test_user_two) == 90
    assert deploy_test_token.balanceOf(bet_contract_usdc.address) == 0
    assert bet_contract_usdc.tokens_deposited() == 0
    assert not bet_contract_usdc.fully_entered()
    assert bet_contract_usdc.deposit_log(test_user) == 0
    assert bet_contract_usdc.deposit_log(test_user_two) == 0

def test_usdc_non_owner_cannot_payout(bet_contract_usdc, owner, test_user, test_user_two, test_user_three, deploy_test_token):
    with boa.env.prank(owner):
        deploy_test_token.mint(test_user, 100)
        deploy_test_token.mint(test_user_two, 100)

    with boa.env.prank(test_user):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    with boa.env.prank(test_user_two):
        deploy_test_token.approve(bet_contract_usdc, 10)
        bet_contract_usdc.fund_contract(10)
    
    with boa.env.prank(test_user_three):
        with boa.reverts("not owner"):
            bet_contract_usdc.payout_winner(0)