from dataclasses import dataclass


@dataclass
class MonthlyRecord:
     month: int
     deposit: float
     interest: float
     balance: float


def get_float_input(prompt: str, default: float) -> float:
     """Read a float from the user, or return the default if they press Enter."""
     while True:
          raw = input(f"{prompt} [default: {default}]: ").strip()
          if raw == "":
               return default
          try:
               value = float(raw)
               if value < 0:
                    print("Please enter a non-negative number.")
                    continue
               return value
          except ValueError:
               print("Invalid number. Please try again.")


def get_int_input(prompt: str, default: int) -> int:
     """Read a positive integer from the user, or return the default if they press Enter."""
     while True:
          raw = input(f"{prompt} [default: {default}]: ").strip()
          if raw == "":
               return default
          try:
               value = int(raw)
               if value < 1:
                    print("Please enter a number of at least 1.")
                    continue
               return value
          except ValueError:
               print("Invalid whole number. Please try again.")


def calculate_monthly_savings(
     monthly_deposit: float = 50.0,
     monthly_rate: float = 0.03,
     months: int = 12,
     starting_balance: float = 0.0,
) -> list[MonthlyRecord]:
     """Calculate month-by-month balance with deposits and monthly compounding interest."""
     schedule: list[MonthlyRecord] = []
     balance = starting_balance

     for month in range(1, months + 1):
          balance += monthly_deposit
          interest = balance * monthly_rate
          balance += interest

          schedule.append(
               MonthlyRecord(
                    month=month,
                    deposit=monthly_deposit,
                    interest=interest,
                    balance=balance,
               )
          )

     return schedule


def print_savings_report(schedule: list[MonthlyRecord], monthly_rate: float) -> None:
     """Print a formatted monthly breakdown and summary."""
     rate_percent = monthly_rate * 100
     print("\n<================[Monthly Saving Money Banking a year]===============>")
     print(f"{'Month':<7} | {'Deposit':<10} | {f'Interest ({rate_percent:g}%)':<14} | {'Balance':<10}")
     print("-" * 50)

     for row in schedule:
          print(
               f"{row.month:<7} | ${row.deposit:<9.2f} | "
               f"${row.interest:<13.2f} | ${row.balance:<9.2f}"
          )

     total_deposited = sum(row.deposit for row in schedule)
     total_interest = sum(row.interest for row in schedule)
     final_balance = schedule[-1].balance if schedule else 0.0

     print("-" * 50)
     print(f"Total Deposited: ${total_deposited:.2f}")
     print(f"Total Interest:  ${total_interest:.2f}")
     print(f"Final Balance:   ${final_balance:.2f}")


def main() -> None:
     print("=== Bank Savings Input ===")
     monthly_deposit = get_float_input("Monthly savings amount ($)", default=50.0)
     rate_percent = get_float_input("Monthly interest rate (%)", default=3.0)
     months = get_int_input("Number of months", default=12)
     starting_balance = get_float_input("Starting balance ($)", default=0.0)

     monthly_rate = rate_percent / 100
     schedule = calculate_monthly_savings(
          monthly_deposit=monthly_deposit,
          monthly_rate=monthly_rate,
          months=months,
          starting_balance=starting_balance,
     )
     print_savings_report(schedule, monthly_rate)


if __name__ == "__main__":
     main()