# pragma version 0.4.3
# @license MIT

# Minimal mintable ERC20 mock for tests only
name: public(String[32])
symbol: public(String[8])
decimals: public(uint256)
total_supply: public(uint256)

balances: HashMap[address, uint256]
allowances: HashMap[address, HashMap[address, uint256]]

@deploy
def __init__():
    self.name = "MockUSDC"
    self.symbol = "mUSDC"
    self.decimals = 6
    self.total_supply = 0

@external
def balanceOf(_owner: address) -> uint256:
    return self.balances[_owner]

@external
def allowance(_owner: address, _spender: address) -> uint256:
    return self.allowances[_owner][_spender]

@external
def transfer(_to: address, _value: uint256) -> bool:
    assert self.balances[msg.sender] >= _value, "insuff bal"
    self.balances[msg.sender] -= _value
    self.balances[_to] += _value
    return True

@external
def approve(_spender: address, _value: uint256) -> bool:
    self.allowances[msg.sender][_spender] = _value
    return True

@external
def transferFrom(_from: address, _to: address, _value: uint256) -> bool:
    assert self.balances[_from] >= _value, "insuff bal"
    allowed: uint256 = self.allowances[_from][msg.sender]
    assert allowed >= _value, "insuff allowance"
    self.allowances[_from][msg.sender] = allowed - _value
    self.balances[_from] -= _value
    self.balances[_to] += _value
    return True

# test helper: mint anyone with tokens (unsafe for prod; fine in tests)
@external
def mint(_to: address, _value: uint256):
    self.balances[_to] += _value
    self.total_supply += _value
