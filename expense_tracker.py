import csv
from datetime import date
transaction=[]
try:
     with open("/users/tulsipundir/desktop/ttrackes.csv","r",newline="") as file:
             
         reader= csv.reader(file)
         print("Type\tAmount\tCategory\tDate")
         print("------------------------------")
         for row in reader :
             if len(row)==4:
                 if row[1]=="amount":
                    continue
                 transaction.append({
                    "type":row[0],
                    "amount":float(row[1]),
                    "category":row[2],
                    "date":row[3]
                })
except FileNotFoundError:   
     pass                          

while True:
 
    print("\n====EXPENSE TRACKER====")
    print("1.Add income")
    print("2.add expense")
    print("3.view transaction")
    print("4.total income")
    print("5.total expense")
    print("6.check balance")
    print("7.exit")
    print("8. search transaction")
    print("9. delete transaction")

    choice=input("enter your choice:")


    if choice=="1":
        try:
         amount=float(input("enter amount:"))
         if amount<=0:
               print("amount must be greater than zero!")
               continue
        except ValueError:
              print("please enter a valid number!")
              continue
              
        

        with open("/users/tulsipundir/desktop/ttrackes.csv","a",newline="") as file:
        
              writer= csv.writer(file)
        
              writer.writerow(["income", amount,"Income",str(date.today())])
        transaction.append({
            "type": "income",
             "amount":amount,
             "date":str(date.today())
        })
        print("income added successfully!")
        print("--------------------")

    elif choice=="2":

         
        today=date.today()
        try:
                 amount=float(input("enter amount:"))
                 if amount<=0:
                       print("amount must be greater than zero!")
                       continue
        except ValueError:
                      print("please enter a valid number!")
                      continue


        category=input("enter expense category:")
        with open("/users/tulsipundir/desktop/ttrackes.csv","a",newline="") as file:
                
                      writer= csv.writer(file)
                
                      writer.writerow(["expense", amount,category,str(today)])
        today= date.today()

        transaction.append({
             
            "type":"expense",
            "amount":amount,
            "category":category,
            "date": str(today)
        })
        print("expense added successfully!")
        print("--------------------")
    elif choice=="3":
        for item in transaction:
         print("type:",item["type"])
        print("amount:",item["amount"])
        print("category:",item["category"])
        print("date:",item["date"])
        print("--------------------")
        with open("/users/tulsipundir/desktop/ttrackes.csv","r",newline="") as file:
                        
                              reader= csv.reader(file)
                              
                              for row in reader:
                                 print (row)
                              
        today=date.today()
        if len(transaction)==0:
            print("no trasactions!")
        for item in transaction:
            print(item)
            print("--------------------")

    elif choice=="4":
        total_income=0
        
        for item in transaction:
            if item["type"]=="income":
             total_income+=item["amount"]
        print("total income:",total_income)
        print("----------------------------")

    elif choice=="5":
        total_expense=0
        
        for item in transaction:
            if item["type"]=="expense":
             total_expense+=item["amount"]
        print("total expense:",total_expense)
        print("----------------------------")
        

    elif choice=="6":
        income=0
        expense=0
        
        for item in transaction:
            
            if item["type"]=="income":
                income+=item["amount"]
            else:
                expense+=item["amount"]
        balance=income-expense
        print("remaining balance:",balance)
        print("----------------------------")
    elif choice=="7":
        print("thanku for using expense tracker!")
        print("----------------------------")
        break
        

    elif choice=="8":
      
      
      found=False
      print("1. search by category")
      print("2. search by type")
      search_choice=input("enter your choice:")
      if search_choice=="1":
       search_category=input("enter the category:")
       for transactions in transaction:
        if transactions.get("category","").lower()==search_category.lower():
                        print("transaction found")
                        print("type:",transactions["type"])
                        print("amount:",transactions["amount"])
                        print("category:",transactions["category"])
                        print("date:",transactions["date"])
                        found=True

      elif search_choice=="2":
         search_type=input("enter type (income/expense):")

         for item in transaction:
          if item.get("type","").lower()==search_type.lower():
                    print("transaction found")
                    print("type:",item["type"])
                    print("amount:",item["amount"])
                    print("category:",item.get("category","N/A"))
                    print("date:",item["date"])
                    found=True

      if found==False:
        
       print("transaction not found!")
        #    print("----------------------------")
    elif choice=="9":

     delete_category= input("enter category to delete:")
     found=False
        
     for item in transaction:
      
        if str(item.get("category","")).lower()==delete_category.lower():
                      transaction.remove(item)
                      found=True
                      print("transaction deleted successfully!")
                      break
    if found:
             
         with open("/users/tulsipundir/desktop/ttrackes.csv","w",newline="") as file:
                                         
                                               writer= csv.writer(file)
                                               writer.writerow(["type","amount","category","date"])
                                            #    print("CSV file updated successfully")
                                               for t in transaction:
                                                     writer.writerow([t.get("type",""),t.get("amount",""),t.get("category",""),t.get("date","")])
                

    else:
      print("Invalid Choice!Please select 1 to 9.")    
                 
        