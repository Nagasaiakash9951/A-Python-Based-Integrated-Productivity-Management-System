# calculator.py
def calculator():
    print("---- Calculator ----")
    while True:
        expr = input("Enter expression (or 'q' to quit): ")
        if expr.lower() == 'q':
            break
        try:
            print("Result:", eval(expr))
        except Exception as e:
            print("Error:", e)
