
transcripts = [
     -3, 5, 10, -6, 30, 50, -10
]

deposits = [balance for balance in transcripts if balance > 0]
withdrawals = [withdrawal for withdrawal in transcripts if withdrawal < 0]

balance = sum(deposits) + sum(withdrawals)

print(f"Deposits: {deposits}")
print(f"Withdrawals: {withdrawals}")
print(f"Balance: {balance}")
