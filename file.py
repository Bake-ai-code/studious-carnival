number = int(input())

if 0 <= number < 1000000:
    print(sum(int(d) for d in str(number)))
else:
    print("Sorry I can't do it! Please < 1000000")
