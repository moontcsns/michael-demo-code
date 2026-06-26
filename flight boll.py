def main():
    while True:
        try:
            dollars = dollars_to_float(input("How much was your flight: "))
            percent =(input("what class did you fly in: "))
        except ValueError:
           continue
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

main()