#excepton

try:
     result =2/0
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    result=1
print(result)


try:
     raise Exception('an error')
except Exception as error:
    print(error)