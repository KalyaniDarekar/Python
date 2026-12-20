def Summation(Values):
    Sum = 0
    
    for X in Values:
        Sum = Sum + X
    return Sum
    

def main():
    Data = []
    
 
    size = int(input("Enter number of elements :"))
    print("Please Enter the elements :")
    for i in range(size):
        No = int(input())
        Data.append(No)
    Answer =Summation(Data)
    print("Summation is :",Answer)
  
    
    
if __name__ == "__main__":
    main()