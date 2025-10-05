from src import bet_contract_usdc
from moccasin.boa_tools import VyperContract

def deploy_usdc(token_address) -> VyperContract:
    contract_bet: VyperContract = bet_contract_usdc.deploy(token_address)
    print(contract_bet)
    return contract_bet

def moccasin_main() -> VyperContract:
    return deploy_usdc("0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48")