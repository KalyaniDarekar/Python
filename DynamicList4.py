def Summation(Values):
    Sum = 0
    
    for X in Values:
        Sum = Sum + X
    print("Summation is :",Sum)
    


def main():
    Data = []
 
    size = int(input("Enter number of elements :"))
    print("Please Enter the elements :")
    for i in range(size):
        No = int(input())
        Data.append(No)
    Summation(Data)
  
    
    
if __name__ == "__main__":
    main()