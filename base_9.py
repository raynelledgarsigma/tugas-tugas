# math game
import random

x = random.randint(1,10)
y = random.randint(1,10)
z = random.randint(1,10)

while True:
  print("1. Main")
  print("2. Quit")
  cois = int(input("= "))
  if cois == 1:
    print("--Level--")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Extreme")
    play = int(input("= "))
    if play == 1:
      print(x,"+",y)
      ans = int(input("= "))
      if ans == x+y:
        print("the answer is", x+y)
        print("yes u got it")
      else:
        print("try again!")
    if play == 2:
        print(x,"+",y,"-",z)
        ans = int(input("= "))
        if ans == x+y-z:
          print("the answer is", x+y-z)
          print("yes u got it")
        else:
            print("try again!")
    if play == 3:
        print(x, "x", y)
        ans = int(input("= "))
        if ans == x * y:
            print("the answer is", x * y)
            print("yes u got it") 
        else:
            print("try again!")
    if play == 4:
        print(x, "x", y, ":", z)
        ans = int(input("= "))
        if ans == x * y / z:
            print("the answer is", x * y)
            print("yes u got it")
            
        else:
            print("try again!")
    else:
        print("thx for playing")
  