# In-memory ledger

Contract: inputs have valid sender, positive integer amount and sufficient funds. Transfers to an unknown recipient must raise KeyError while preserving all balances. Transfers between known accounts conserve the total. Do not invent persistence or external payment integrations.
