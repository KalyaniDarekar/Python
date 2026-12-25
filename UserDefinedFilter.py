def CheckEven(no):
    return (no %2 == 0)
def FilterX(Task,Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)
        if (Ret == True):
            Result.append(no)
    return Result        
            
def main():
    data = [1,2,3,4,5,6,]
    
    print("Input Data :",data)
    
    FData = list(FilterX(CheckEven,data))
    print("Data After filter :",FData)
    


if __name__ == "__main__":
    main()
