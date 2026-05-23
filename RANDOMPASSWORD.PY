import random
import string

print("Choose according Dfficulty level: \n"
"1. Alphabates, Number ,Symbol\n"
"2. Alphabates, Number \n"
"3. Alphabates,Symbol \n"
"4. Number ,Symbol \n")

fond_val=None

def pass_gen(le_num:int):
      try:
          match le_num:
            case 1:
              posible_val = string.ascii_letters+string.digits+string.punctuation
            case 2:
              posible_val = string.ascii_letters+string.digits
            case 3:
              posible_val = string.ascii_letters+string.punctuation 
            case 4:
              posible_val = string.digits+string.punctuation
            case _:
                print("Please enter valid input ,must check input:") 
          fond_val=posible_val
          # according user require length
          cap_num=int(input("Enter length (How much long):  "))
          password=""
          for i in range(cap_num):
            password+=random.choice(posible_val)

          print("your password is:",password)
          
      except ValueError:
         print("please Enter valid input may be level and length")
      

level_pass=int(input("Enter  choice: "))
pass_gen(level_pass)
