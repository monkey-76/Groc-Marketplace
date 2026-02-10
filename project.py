import buyer
import seller
import sys
import re
import csv
from tabulate import tabulate

def main():
    while True:
        try:
            id=input("\nenter user_id ::")
            if validate(id):
                user=identify_user(int(id))
                if user == None:
                    try:
                        decide=int(input("\n the id you typed doesnt excist do you wanna sign up or try another id \n type 1 for sign up \n enter 2 to try another id :"))
                        if decide ==1:
                            new_id=sign_up()
                            identify_user(int(new_id))
                            continue
                        else:
                             continue

                    except ValueError:
                        print("\nentered character is not integer try again")
                        continue

                if isinstance(user,buyer.Buyer):#
                    user.select()
                else:
                    user.show_stock()


            else:
                print("\ninvalid id pls sign up if you never signed in ")#are you seriouse look here its asking to sign up if id is not correct so do we need to even put a None
                new_id=sign_up()
                identify_user(int(new_id))
                continue# i think no need to give continue here just exit


        except EOFError:
            sys.exit("\nthankyou for using groc")


def identify_user(id,test_csv="identifier.csv"):
    with open(test_csv,"r") as file:
        file=csv.DictReader(file)
        for row in file:
            if int(row["id"])==id:
                if row["type"]=="buyer" or row["type"]=="buy":
                   purchaser=buyer.Buyer(id)
                   return purchaser
                elif row["type"]=="seller" or row["type"]=="sell":
                   merchant=seller.Seller(id)
                   return merchant
                else:
                    return None



def sign_up():
        line=0

        with open("identifier.csv","r") as file:
            reader=csv.DictReader(file)

            for que in reader:
               line=int(que["id"])

            new_id=line+1

        with open("identifier.csv","a",newline="") as file:
            headers=["id","name","type","number"]
            writer=csv.DictWriter(file,fieldnames=headers)
            id=new_id
            name=input("\nenter name").lower()#here is the line of problem line 54
            type=input("\neneter weather you came here to buy or sell").lower()
            number=int(input("\nenter number"))
            row={ "id":id,
              "name":name,
              "type":type,
              "number":number}
            writer.writerow(row)
            return int(row["id"])







def validate(id):
    if re.search(r"^\d+$",id):
        return True
    return False

if __name__ == "__main__":
    main()
