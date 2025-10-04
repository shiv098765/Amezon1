

user=[]
product=[{'name':'apple','price':100,'Quetity':4},{'name':'appley','price':30,'Quetity':6}]

cus=[]
addtocart=[]

while True:
    
    print("1.Admin")
    print("2.Customer")
    print("3.Exit")
    a=int(input("enter the number:"))


    if(a==1):
        while True:
            print("1.resgiter page")
            print("2.Login page")
            print("3.Exit")
            num = int(input("enter the your choice"))
            if(num==1):
                print("welcome resgiter")
                username=input("enter the username:")
                password=input("enter the password:")
                
                b={"username":username ,"password":password}
                user.append(b)
                print(user)
            elif(num==2):
                print("Login page")
                username=input("enter the username:")
                password=input("enter the password:")
            
                for i in user:
                    if i["username"]==username and i["password"]==password:
                        print("fount")
                        while True:
                            print("1.Add product")
                            print("2 remove product")
                            print("3  update product")
                            print("4 display product")
                            print("5 Exit")
                        
                            num = int(input("enter the your choice"))
                    
                            if(num==1):
                                name = input("enter the your product: ")
                                price = int(input("eneter the your price: "))
                                if price<0:
                                    print("it is nagative value is not sopot")
                                else:
                                    Quetity = int(input("enter the your quetity"))
                                    if Quetity<0:
                                        print("it is nagative value is not sopot")
                                    else:
                                        p1={"name" :name , "price":price ,"Quetity":Quetity}
                                        product.append(p1)
                                        print(p1)
                            
                            elif(num==2):
                                print("remove product")
                                n = input("enter the your product: ")
                                c=0
                                for  i in product: 
                                    if i["name"]==n:
                                        product.pop(c)
                                        print("remove the product")          # 
                                        break
                                    c=c+1 
                                        
                                
                                    
                            elif(num == 3):
                                print("update product")
                                old=input("update your product name:")
                                c=0
                                for i in product:
                                    if i["name"]==old:
                                        name=input("Enter the your new product")
                                        
                                        price = int(input("eneter the your price: "))
                                        if price<0:
                                            print("it is nagative value is not sopot")
                                        else:
                                            Quetity = int(input("enter the your quetity"))
                                            if Quetity<0:
                                                print("it is nagative value is not sopot")
                                            else:
                                                dir={"name" :name , "price":price ,"Quetity":Quetity}
                                                product[c]=dir
                                                print(product)
                                        
                                    c=c+1                        
                                          
                                else:
                                    print("not fount")    
                                         
                                
                            elif(num == 4):
                                print("Display product")
                                print(product)
                            elif(num == 5):
                                print("Exit page ")
                                break
                           
                                
                            else:
                                print("it is not fount number")

            elif(num==3):
                print("Exit page")
                break
            else:
                print("it is not fount")      
      
                             
                       
            
    elif(a==2):
            while True:
                    print("1.resgiter page")
                    print("2.Login page")
                    print("3.Exit")
                    num = int(input("enter the your choice"))
                    if(num==1):
                        print("welcome resgiter")
                        cusname=input("enter the username:")
                        cuspassword=input("enter the password:")
                        
                        b={"cusname":cusname ,"cuspassword":cuspassword}
                        cus.append(b)
                        print(cus)
                    elif(num==2):
                        print("login page")
                        cusname=input("enter the username:")
                        cuspassword=input("enter the password:")
                        
                        for i in cus:
                            if i["cusname"]==cusname and i["cuspassword"]==cuspassword:
                                print("fount")
                                while True:
                                    print("1.show product")
                                    print("2 lower product")
                                    print("3  higth product")
                                    print("4  Add to card")
                                    print("5 Exit")
                                
                                    num = int(input("enter the your choice"))
                                    
                                    if(num == 1):
                                        print("show product")
                                        print(product)
                                        name = input("enter the your product name:")
                                        for i in product:
                                            if i["name"] ==name:
                                                Q = int(input("Enter the Quntity"))
                                                if Q > i["Quetity"]:
                                                    print("sorry..!right now product is out of stock")
                                                else:
                                                    value = input("do you want to add to cart?[y/n]")
                                                    if value=="y":
                                                        d ={"name":i["name"],"price":i["price"],"Quntity":Q,"total":Q*i["price"]}
                                                        
                                                        addtocart.append(d)
                                                        break
                                                    else:
                                                        break
                                        else:
                                            print("not found")

                                            
                                    elif(num == 2):
                                        print("Lower price in 50")
                                        x=[]
                                        for i in product:
                                            x.append(i["price"])
                                        x.sort()
                                        
                                        for i in x:
                                            for j in product:
                                                if(j["price"] == i):
                                                    print(j)
                                                            
                             
                                    elif(num == 3):
                                        print("higth price in 100")
                                        z=[]
                                        for i in product:
                                            z.append(i["price"])
                                        z.sort()
                                        z.reverse()
                                        
                                            
                                        for i in z:
                                            for j in product:
                                                if(j["price"] == i):
                                                    print(j)
                                                            

                                    elif(num==4):
                                        
                                        print("Add to card")
                                        print(addtocart)
                                                    
                                                 
                                       
                                    elif(num == 5):
                                        break
                                    
                                    else:
                                        print("it is not fount number")

                                
     
    elif(a==3):
          print("your Exit")
          break
        
        
              
        
        
    else:
         print("it not fount number:")
        
