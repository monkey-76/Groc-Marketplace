from tabulate import tabulate
import sys
import csv
class Buyer():
    def __init__(self,id):
        self.id=id

    def select(self):#you can add here i_id as attribute
        try:
            while True:
                info=[]
                self.show_stock()#thise looping over and over again why even i enter the input statement why

                self.item_id=int(input("enter the item id in the list to buy the item "))#thise is were loop happening
                with open("inventory.csv","r") as f:
                 file=csv.DictReader(f)
                 for lines in file:
                     info.append(lines)

                 if info:#i thing thise is not executing
                    for rows in info:
                        if int(rows["i_id"])==self.item_id:
                            print(f"row {tabulate([rows], headers="keys", tablefmt="grid")}")
                            self.buy(rows)
                            break

                        else:
                            print("item doesnt excist")
                            continue
                 else:
                     print("sorry currently no items excist")
                     raise EOFError





        except EOFError:
            sys.exit("thanks for using groc")





    def buy(self,rows):# the rows is all details of that specific product
        nvntry=[]
        while True:
            self.buy_qty=int(input(f"enter the qty of the product out of {rows["qty"]}"))
            if int(self.buy_qty) <= int(rows["qty"]):
                rest_qty=int(rows["qty"])-int(self.buy_qty)
                with open("inventory.csv","r") as f:#reading and appending to invntry
                    file=csv.DictReader(f)
                    for line in file:
                        nvntry.append(line)
                    for each in nvntry:# updating invntry to save to the inventory.csv
                        if each["i_id"]== rows["i_id"]:
                            each["qty"]=rest_qty
                            break
                        else:
                            continue
                with open ("inventory.csv","w") as f:#now updating inventory.csv
                    writer=csv.DictWriter(f,fieldnames=["time","i_id","item_name","qty","unit_price","s_id"])
                    writer.writeheader()
                    writer.writerows(nvntry)
                    print(f"thanks for buying {self.buy_qty} {rows["item_name"]} ")
                    break

            else:
                print("not enouph products to buy\n")
                try:
                        decide=int(input("enter 1) to buy another product \n enter 2) to exit "))
                        if decide ==1:
                            self.select()
                        else:
                             raise EOFError

                except ValueError:
                        print("\nentered character is not integer try again")
                        continue


    def show_stock(self):#thise prints effectively every time  it loops
        with open("inventory.csv","r") as f:
            file=csv.DictReader(f)
            invntry=list(file)
            if invntry:
                print(tabulate(invntry, headers="keys",tablefmt="grid"))
            else:
                print("\nsorry currently items are empty")
                raise EOFError
















