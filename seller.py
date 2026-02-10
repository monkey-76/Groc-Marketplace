from tabulate import tabulate
import re
import csv
from datetime import datetime

class Seller:
    def __init__(self,id):
        self.id=id

    def show_stock(self):
        s_row=[]
        with open("inventory.csv","r") as f:
            file=csv.DictReader(f)
            full_info=list(file)
            if not full_info:
                print("empty inventory")
                self.add(self.id)

            for line in full_info:# thers a problem here the if thrs two diffrent product with same s_id it will find the post(previouse one) product not both(solved thise problem 27/1/2026)
                if int(self.id)==int(line["s_id"].strip()):
                    s_row.append(line)

            if s_row:
                print (f"youre stocks \n {tabulate(s_row,headers="keys",tablefmt="grid")}")

                sold_out=[]

                for row in s_row:
                    if int(row["qty"])==0:
                        sold_out.append(row)

                if not sold_out:
                    while True:#move this eout of the loop
                         ch2=int(input(f"enter \n1)restoke \n 2)unlist \n3)unlichst thise item and list new item\n4)dequantify\n5)list new item\n        or      \nenter anything to exit or notify except 1,2,3,4,5 ::"))
                         match ch2:# any problem here for match
                            case 1:
                                self.restoke(s_row,full_info)
                                print("\nrestoked\n")
                                continue
                            case 2:
                                self.unlist(sold_out,full_info)
                                print("\nunlisted\n")
                                continue
                            case 3:
                                self.unlist(sold_out,full_info)
                                self.add(id)
                                print("\nadded\n")
                                continue
                            case 4:
                                self.dequantify(s_row,full_info)
                                print("\nDONE\n")
                                continue
                            case 5:
                                self.add(id)
                                print("\nadded\n")
                                continue

                            case _:
                                break
                else:
                    pass



                if sold_out:
                    print (f"youre out stocks items\n {tabulate(sold_out,headers="keys",tablefmt="grid")}\n")
                    while True:
                        ch1=int(input(f"enter \n1)restoke \n 2)unlist \n3)unlichst thise item and list new item\n        or      \nenter anything to excist except 1,2,3 ::"))
                        match ch1:
                            case 1:
                                self.restoke(sold_out,full_info)
                                print("\nrestoked\n")

                                continue
                            case 2:
                                self.unlist(sold_out,full_info)
                                print("\nunlisted\n")
                                continue
                            case 3:
                                self.unlist(sold_out,full_info)
                                self.add(id)
                                print("\nadded\n")
                                continue
                            case _:
                                raise EOFError


            else:
                while True:
                    decider=int(input("\nyoure stock not list if you want add product enter 1 or to exit enter 0"))
                    if decider ==1:
                        self.add(id)
                        break
                    elif decider==0:
                        raise EOFError
                    else:
                        continue

    def add(self,id):
            try:
                time=datetime.now()
                time=time.time()
                while True:
                    try:

                        item_name=input("\n enter product name:")
                        qty=int(input("\nenter qty of product:"))
                        unit_price=int(input("\nenter unit price of product:"))
                        break
                    except ValueError:
                        continue

                with open("inventory.csv","r") as f:
                    file=csv.DictReader(f)
                    item=list(file)

                if len(item)==0:
                         with open ("inventory.csv","w",newline="") as file:
                            headers=["time","i_id","item_name","qty","unit_price","s_id"]
                            writer = csv.DictWriter(file,fieldnames=headers)
                            writer.writeheader()
                            writer.writerow({"time":time,
                                              "i_id":1,#attribute error happening here
                                              "item_name":item_name,
                                              "qty":qty,
                                              "unit_price":unit_price,
                                              "s_id":self.id
                                              })
                            self.show_stock()
                else:
                     with open("inventory.csv","r") as f:
                        file=csv.DictReader(f)

                        for rows in file:
                            i=int(rows["i_id"])+1

                     with open("inventory.csv","a") as doc:
                        headers=["time","i_id","item_name","qty","unit_price","s_id"]
                        writer=csv.DictWriter(doc,fieldnames=headers)
                        writer.writerow({
                            "time":time ,
                            "i_id": i,
                            "item_name":item_name ,
                            "qty":qty ,
                            "unit_price":unit_price ,
                            "s_id":self.id

                            })
                        self.show_stock()

            except EOFError:
                raise EOFError

    def restoke(self,r_items,og_info):#r_itms=restoke required items og_info=original information
            time=datetime.now()
            time=time.time()
            for row in r_items:
                qty=int(input(f"\nenter quantity for {row["item_name"]}"))
                for lines in og_info:
                    if int(lines["s_id"])==int(row["s_id"]):
                        if int(lines["i_id"])==int(row["i_id"]):
                            lines["qty"]=qty
                            lines["time"]=time

            with open ("inventory.csv","w",newline="") as file:
                headers=["time","i_id","item_name","qty","unit_price","s_id"]
                writer = csv.DictWriter(file,fieldnames=headers)
                writer.writeheader()
                writer.writerows(og_info)
                print (f"youre stocks \n {tabulate(r_items,headers="keys",tablefmt="grid")}")




    def unlist(self, r_items, og_info):
        time_now = datetime.now().strftime("%H:%M:%S")


        try:
            p_id = int(input("\nEnter the i_id of the item you want to unlist: "))
        except ValueError:
            print("Invalid ID")
            return


        found = False
        for lines in og_info:

            if int(lines["i_id"]) == p_id and int(lines["s_id"]) == int(self.id):
                og_info.remove(lines)
                print(f"\nItem {p_id} has been unlisted.")
                found = True
                break

        if not found:
            print("Item not found in your inventory.")
            return


        with open("inventory.csv", "w", newline="") as file:
            headers = ["time", "i_id", "item_name", "qty", "unit_price", "s_id"]
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(og_info)


        self.show_stock()

    def dequantify(self,r_items,og_info):#r_itms=restoke required items og_info=original information
                qty_take=0
                time=datetime.now()
                time=time.time()
                print (f"youre stocks \n {tabulate(r_items,headers="keys",tablefmt="grid")}")

                i_id=int(input(f"\nenter item id to select from above tableof youre stocks"))
                qty_take=int(input(f"\nenter quantity to remove"))
                for lines in og_info:
                    if int(lines["i_id"]) == i_id and int(lines["s_id"]) == int(self.id):
                        lines["qty"] = int(lines["qty"]) - qty_take
                        lines["time"] = time
                        break



                with open ("inventory.csv","w",newline="") as file:
                    headers=["time","i_id","item_name","qty","unit_price","s_id"]
                    writer = csv.DictWriter(file,fieldnames=headers)
                    writer.writeheader()
                    writer.writerows(og_info)
                    print (f"youre modified stocks \n {tabulate(r_items,headers="keys",tablefmt="grid")}")























