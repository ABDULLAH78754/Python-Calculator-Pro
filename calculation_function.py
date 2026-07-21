
def add(result ,num):
    result +=num
    return result

def subtract(result ,num):
    result -=num
    return result

def multiply(result ,num):
    result *=num
    return result

def divide(result, num):
    if num == 0:
        print("Cannot divide by zero.")
        return result    # Return the old result unchanged

    return result / num

def modules(result, num):
    if num == 0:
        print("Cannot perform modulus by zero.")
        return result

    return result % num

def undo(history):
    if len(history) > 1:
        history.pop()
        return history[-1]

    return history[0]

def show_history(history):
    print("\nHistory")

    for i, value in enumerate(history, start=1):
        print(f"{i}. {value}")

def history_l(history ,result):
    if len(history) < 2000:
        history.append(result)
    else:
        history.pop(0)
        history.append(result)