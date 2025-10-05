import pytest
import boa
from eth_utils import to_wei
from script.deploy import deploy
from script.deploy_usdc import deploy_usdc
from script.deploy_token import deploy_token

@pytest.fixture
def owner():
    addr = boa.env.generate_address()
    boa.env.set_balance(addr, to_wei(1, "ether"))
    return addr

@pytest.fixture
def bet_contract(owner):
    with boa.env.prank(owner):
        c = deploy()
    return c

@pytest.fixture
def bet_contract_usdc(owner, deploy_test_token):
    with boa.env.prank(owner):
        c = deploy_usdc(deploy_test_token.address)
    return c

@pytest.fixture
def deploy_test_token(owner):
    with boa.env.prank(owner):
        c = deploy_token()
    return c

@pytest.fixture
def test_user():
    user_for = boa.env.generate_address()
    boa.env.set_balance(user_for, to_wei(2, "ether"))
    return user_for

@pytest.fixture
def test_user_two():
    user_for = boa.env.generate_address()
    boa.env.set_balance(user_for, to_wei(2, "ether"))
    return user_for

@pytest.fixture
def test_user_three():
    user_for = boa.env.generate_address()
    boa.env.set_balance(user_for, to_wei(2, "ether"))
    return user_for