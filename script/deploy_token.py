from src import Mock_ERC20
from moccasin.boa_tools import VyperContract

def deploy_token() -> VyperContract:
    token: VyperContract = Mock_ERC20.deploy()
    print(token)
    return token

def moccasin_main() -> VyperContract:
    return deploy_token()
