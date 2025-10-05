import boa
from moccasin import project

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------
CONTRACT_ADDRESS = "0xYourDeployedContractAddress"
NETWORK = "mainnet"
ACCOUNT_NAME = "rabby"  # whatever you named in moccasin accounts

# ------------------------------------------------------------
# MAIN EXECUTION
# ------------------------------------------------------------
def main():
    # Load your project (compilation info, ABIs, etc.)
    project.load()

    # Set active network
    boa.env.set_network(NETWORK)

    # Unlock your default account (Moccasin will prompt for password)
    acct = boa.env.set_account(ACCOUNT_NAME)

    # Load deployed contract instance
    bet_contract = boa.load_partial(CONTRACT_ADDRESS, name="BetContract")

    # Example: Call payout_winner(winner_index)
    winner_index = 0  # 0 or 1, depending on who won
    print(f"Sending payout to participant {winner_index}...")

    tx = bet_contract.payout_winner(winner_index, sender=acct)
    print("✅ Transaction sent:", tx.tx_hash.hex())

    # Optional: wait for receipt
    receipt = boa.env.get_transaction_receipt(tx.tx_hash)
    print("Receipt:", receipt)


if __name__ == "__main__":
    main()
