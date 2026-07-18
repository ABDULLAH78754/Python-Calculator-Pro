import calculation_function as calculation_function

def calculator():
    result = float(input("Enter your number: "))
    history =[result]
    while True:
        print(f"\n Result ={result} \n")
        operator=input("Enter operation (+, -, *, /, %, undo, history, =): ").lower()
        if operator not in ["+", "-", "*", "/", "%", "undo", "history", "="]:
            print("Invalid operation")
            continue
        elif operator == "undo":
            result = calculation_function.undo(history)
            continue

        elif operator == "history":
            calculation_function.show_history(history)
            continue
        else:
            num = float(input("Enter your number: "))
            if operator == "+":
                result = calculation_function.add(result, num)
                history.append(result)
            elif operator == "-":
                result = calculation_function.subtract(result, num)
                history.append(result)
            elif operator == "*":
                result = calculation_function.multiply(result, num)
                history.append(result)
            elif operator == "/":
                result = calculation_function.divide(result, num)
                history.append(result)
            elif operator == "%":
                result = calculation_function.modules(result, num)
                history.append(result)
            elif operator == "=":
                print(f"\nFinal Result = {result}")
                break

            else:
                num = float(input("Enter your number: "))
            
                
            
        


def main():
    while True:
        print("******************* Welcome in python calculator *******************")
        print("1. Continue calculation ")
        print("2. Exit ")
        Z=int(input("Choose option: "))
        if Z== 2:
            print("Calculator closing")
            break
        elif Z ==1:
            calculator()
        else:
            print("Invalid ! Choose correct option")


if __name__ == "__main__":
    main()