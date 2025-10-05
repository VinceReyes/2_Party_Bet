# pragma version 0.4.3
# @license MIT

# ------------------------------------------------------------------
#                            INTERFACES
# ------------------------------------------------------------------
interface ERC20:
    def balanceOf(_owner: address) -> uint256: view
    def allowance(_owner: address, _spender: address) -> uint256: view
    def transfer(_to: address, _value: uint256) -> bool: nonpayable
    def transferFrom(_from: address, _to: address, _value: uint256) -> bool: nonpayable

# ------------------------------------------------------------------
#                              STATE
# ------------------------------------------------------------------
participants_list: public(DynArray[address, 2])
deposit_log: public(HashMap[address, uint256])
fully_entered: public(bool)
token_address: immutable(address)
tokens_deposited: public(uint256)
owner: immutable(address)

# ------------------------------------------------------------------
#                             EXTERNAL
# ------------------------------------------------------------------
@deploy
def __init__(_token_address: address):
    owner = msg.sender
    token_address = _token_address
    self.tokens_deposited = 0

@external
def fund_contract(amount: uint256):
    assert not self.fully_entered, "session full"
    if len(self.participants_list) == 1:
        assert msg.sender != self.participants_list[0], "user already entered"

    allowed: uint256 = staticcall ERC20(token_address).allowance(msg.sender, self)
    assert allowed >= amount, "did not give permission"

    bal: uint256 = staticcall ERC20(token_address).balanceOf(msg.sender)
    assert bal >= amount, "insufficient token balance"
    
    success: bool = extcall ERC20(token_address).transferFrom(msg.sender, self, amount)
    assert success, "transfer failed"
    
    self.participants_list.append(msg.sender)
    self.deposit_log[msg.sender] = amount
    self.tokens_deposited += amount
    if len(self.participants_list) == 2:
        self.fully_entered = True

@external
@nonreentrant
def payout_winner(winner: uint256):
    assert self.fully_entered == True
    assert msg.sender == owner, "not owner"
    assert winner == 0 or winner == 1

    success: bool = extcall ERC20(token_address).transfer(self.participants_list[winner], self.tokens_deposited)
    assert success, "payout failed"

    for participant:address in self.participants_list:
        self.deposit_log[participant] = 0
    self.participants_list = empty(DynArray[address, 2])
    self.fully_entered = False
    self.tokens_deposited = 0

@external
@view
def check_participants_list() -> uint256:
    return len(self.participants_list)
