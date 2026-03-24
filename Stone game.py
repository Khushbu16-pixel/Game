#stone=1 paper=-1 scissor=0
comp = 0 or 1 or -1
 
youstr = input("Enter your choice: ").strip().lower()

youDict = {"stone" : 1,
           "paper" : -1,
           "scissor" : 0}
           
reverseDict = { 1 : "stone",
               -1 : "paper",
                0 : "scissor"}
you = youDict[youstr] 

print(f"You choice: {reverseDict[you]}\n Comp choice: {reverseDict[comp]}")
if(comp==you):
    print("It's a draw.")

else:
    if(comp==1 and you==-1):
        print("You win")
    elif(comp==1 and you==0):
        print("You lose")
    elif(comp==-1 and you==1):
        print("You lose")
    elif(comp==-1 and you==0):
        print("You lose")
    elif(comp==0 and you==1):
        print("You win")
    elif(comp==0 and you==-1):
        print("You win")
    else:
        print("Something went wrong")