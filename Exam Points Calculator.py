import colorama

colorama.init(autoreset=True)

print("")
print(colorama.Back.MAGENTA + "welcome!")
print("")
TotalPoint = int(input(colorama.Fore.YELLOW + "Enter total point: "))
print("")
print(colorama.Fore.RED + "Enter any character to exit.")
print("")

while True:
    x = input(f"Enter points in base of " + colorama.Fore.YELLOW + str(TotalPoint) + colorama.Style.RESET_ALL + " : ")

    try:
        f = float(x) if x != "" else 0
        s = (f*20)/TotalPoint
        print("Points in base of 20 is : " +
              colorama.Fore.GREEN + f"{s:.2f}" + 
              f"{colorama.Fore.RED + ' (number out of range.)' if f > TotalPoint else ''}"
             )
        print("")
    except:
        print("\n" + colorama.Fore.RED + "Exit." + "\n")
        break

