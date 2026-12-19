def Area(PI=3.14,Radious):    # issue -can't give default argument at the first 
    Result = None
    Result = PI *Radious*Radious
    return Result


def main():
    Ans = Area(10.5)
    print(Ans)
    
    Ans = Area(10.5,7.5)
    print(Ans)
    
    Ans = Area(PI = 7.5,Radious=10.5)
    print(Ans)
  
if __name__ == "__main__":
    main()
    