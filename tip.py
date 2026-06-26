from importlib.metadata import pass_none
def main():
    while True:
        try:
            dollars = dollars_to_float(input("How much was your bill: "))
            percent = percent_to_float(input("How much would you like to tip: "))
        except ValueError:
           continue
        tip = dollars * percent
        print(f"Leave ${tip:.2f}")
        iscontinue = input("Have you paid your bill? ")
        if iscontinue.lower() != "paid":
            return


def dollars_to_float(d):
    return float(d)

def percent_to_float(p):
    if float(p) >= 1:
        return float(p) / 100.0
    else:
        return float(p)

1main()