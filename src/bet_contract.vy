# pragma version 0.4.3
# @license MIT

# ------------------------------------------------------------------
#                              STATE
# ------------------------------------------------------------------
participants_list: public(DynArray[address, 2])
fully_entered: public(bool)
owner: immutable(address)

# ------------------------------------------------------------------
#                             EXTERNAL
# ------------------------------------------------------------------
@deploy
def __init__():
    owner = msg.sender

@external
@payable
def redirect_fund_contract():
    self.fund_contract()

@external
@payable
def __default__():
    self.fund_contract()

@external
@nonreentrant
def payout_winner(winner: uint256):
    assert self.fully_entered == True
    assert msg.sender == owner, "not owner"
    assert winner == 0 or winner == 1

    send(self.participants_list[winner], self.balance)
    self.participants_list = empty(DynArray[address, 2])
    self.fully_entered = False

@external
@view
def check_participants_list() -> uint256:
    return len(self.participants_list)
# ------------------------------------------------------------------
#                             INTERNAL
# ------------------------------------------------------------------
@internal
@payable
def fund_contract():
    assert self.fully_entered == False, "session full"
    if len(self.participants_list) == 1:
        assert msg.sender != self.participants_list[0], "user already entered"
    self.participants_list.append(msg.sender)
    if len(self.participants_list) == 2:
        self.fully_entered = True
