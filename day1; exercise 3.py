#asking the user for  a float representing temperature in degrees Celsius. print temperature in fahrenheit
import sys
def main():
    c=float(input("Temperature:")) #tested with value 50
    print(f"Temperature in C:{c}degrees")
    f=c * 9/5 + 32
    print(f"Temperature in F:{f}degrees")
    return 0
if __name__ == '__main__':
    sys.exit(main())