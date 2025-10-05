from src import bet_contract
from moccasin.boa_tools import VyperContract

def deploy() -> VyperContract:
    contract_bet: VyperContract = bet_contract.deploy()
    print(contract_bet)
    return contract_bet

def moccasin_main() -> VyperContract:
    return deploy()
