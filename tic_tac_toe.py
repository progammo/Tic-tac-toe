import random
row_1 = ["","",""]
row_2 = ["","",""]
row_3 = ["","",""]

merged = [row_1,row_2,row_3]

def comp_selection(xoro):
    while True:
        chosen_list = random.choice(merged)
        if "" not in chosen_list:
            if "" not in row_1 and "" not in row_2 and "" not in row_3:
                break
            continue
        else:
            break

    i = True
    while i == True:
        index = random.randrange(len(chosen_list))  
        if chosen_list[index] == "":
            if xoro == "X":
                chosen_list[index] = "O"
            elif xoro == "O":
                chosen_list[index] = "X"
            i = False 
        elif chosen_list[index] in ("X","O") :
            continue
    
    show()


def show():
    print(f"{row_1[0]}  |  {row_1[1]}  |  {row_1[2]}")
    print("----------")
    print(f"{row_2[0]}  |  {row_2[1]}  |  {row_2[2]}")
    print("----------")
    print(f"{row_3[0]}  |  {row_3[1]}  |  {row_3[2]}")

def selection(xoro):
    if xoro == "X":
        while True:
            try:
                column = int(input("Select the column (1-3): "))
                row = int(input("Select the row (1-3): "))
                if column < 4 and row < 4:
                    break
                else:
                    print("Not a valid option")
            except:
                print("Not a valid option")

        if row == 1:
            row_1[column - 1] = "X"
        elif row == 2:
            row_2[column - 1] = "X"
        elif row == 3:
            row_3[column - 1] = "X"

        show()
        print("\n")
        comp_selection(xoro)
        print("\n")

    elif xoro == "O":
        while True:
            try:
                column = int(input("Select the column (1-3): "))
                row = int(input("Select the row (1-3): "))
                if column < 4 and row < 4:
                    break
                else:
                    print("Not a valid option")
            except:
                print("Not a valid option")

        if row == 1:
            row_1[column - 1] = "O"
        elif row == 2:
            row_2[column - 1] = "O"
        elif row == 3:
            row_3[column - 1] = "O"

        show()
        print("\n")
        comp_selection(xoro)
        print("\n")

def winning():
    if row_1[0] == row_1[1] == row_1[2] == ("X" or "O"):
        print(f"{row_1[0]} wins")
        return True
    elif row_2[0] == row_2[1] == row_2[2] == ("X" or "O"):
        print(f"{row_2[0]} wins")
        return True
    elif row_3[0] == row_3[1] == row_3[2] == ("X" or "O"):
        print(f"{row_3[0]} wins")
        return True
    elif row_1[0] == row_2[0] == row_3[0] == ("X" or "O") :
        print(f"{row_1[0]} wins")
        return True
    elif row_1[1] == row_2[1] == row_3[1] == ("X" or "O"):
        print(f"{row_1[1]} wins")
        return True
    elif row_1[2] == row_2[2] == row_3[2] == ("X" or "O"):
        print(f"{row_1[2]} wins")
        return True
    elif row_1[0] == row_2[1] == row_3[2] == ("X" or "O"):
        print(f"{row_1[0]} wins")
        return True
    elif row_1[2] == row_2[1] == row_3[0] == ("X" or "O"):
        print(f"{row_1[2]} wins")
        return True
    else:
        return False
       

print("Lets play tic tac toe")
xoro = input("Do you want to be X or O: ")

while True:
    selection(xoro)
    if winning():
        break
    elif "" not in row_1 and "" not in row_2 and "" not in row_3:
        break
    else:
        continue

if winning() == False:
    print("Its a draw")

print("Ended") 



