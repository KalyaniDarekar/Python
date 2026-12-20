def main():
    Data = []
 
    size = int(input("Enter number of elements :"))
    print("Please Enter the elements :")
    for i in range(size):
        No = int(input())
        Data.append(No)
    Sum = 0
    for X in Data:
        Sum = Sum + X
    print("Summation is :",Sum)
    
if __name__ == "__main__":
    main()