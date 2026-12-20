def Display(*No):    #variable number of arguments 
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,90.78,"pune",True)
    
if __name__ == "__main__":
    main()