#هذا نظام متكامل لادارة المكتبه من اضافه حذف عرض كل الكتب عرض الكتب الموجودة عرض الكتب المستعاره بحث استعاره 
import sqlite3
#create table
library1=sqlite3.connect("library.db")
library=library1.cursor()
book=library.execute("CREATE TABLE IF NOT EXISTS Book (ID_book integer PRIMARY KEY,name text,author text,status text,number_pages integer)")


#to check the input is integer 
def get_number_or_skip(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            return int(user_input)
        except ValueError:
            print("❌ please,enter number not text : ")
#functoin to  add book
def add_book():
    while True:
      ID_book=get_number_or_skip("enter the ID of book: ")

      name_book=input("enter the name of book: ").strip()
      author_book=input("enter the author of book: ").strip()
      number_page=get_number_or_skip("enter the number of pages: ")
      status_book="available"
      try:
       book.execute("insert into book(ID_book ,name,author,status,number_pages) values(?,?,?,?,?)",(ID_book,name_book,author_book,status_book,number_page))
       print("\n***** Book is added successfully *****")
      except sqlite3.IntegrityError:
         print("Error: Book ID is already in use. please enter a unique ID in the next time:")   
      library1.commit() 
      #check to  add another book
      while True:
        ask=input("Do you want another book (yes or no ): ").lower()
        if ask =='yes':
          break
        elif ask=='no':
            return
        else:
           print("unavailable option ")
           print("please,enter yes or no")
# function to delete book
def delete_book():
   while True:
    book.execute("select count(*) from book")
    length_book=book.fetchone()[0]
    if length_book>0:
      print("="*30)
      print("---delete Menu ---")
      print("1:To delete by ID ")  
      print("2:To delete by name of book ")
      choice=get_number_or_skip("enter your choice: ")
     
      if choice==1:
          ID_deletion=get_number_or_skip("enter the ID of book: ")
          book.execute("select * from book where ID_book=?",(ID_deletion,))
          ruselt=book.fetchone()
          if ruselt is not None:
             book.execute("delete from book where ID_book=?",(ID_deletion,))
             print("***** the book is deleted successfully *****")
          else:
           print("ID not found!")
       
      elif choice==2:
        name_deletion=input("enter the name of book: ").strip().lower()
         # serche book
        found=False
        book.execute("select * from book where lower (name)=?",(name_deletion,))
        matches=book.fetchall()

        if not matches:
            print("The name of book not found")
        elif len(matches)==1:
           book.execute("delete from book where lower(name)=?",(name_deletion,))
           print("***** the book is deleted successfully *****")
        else:
           print(f"\n!!! warning found {len(matches)} books with the same name\n ")
           print("Details of matching books: ")
           print("*"*50)
           for row in matches:
        # row[0] هو الـ ID، و row[1] الاسم، و row[2] المؤلف، و row[3] الحالة
              print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]}")
           id_deletion=get_number_or_skip("enter the ID of book that you want delete: ")
           valid_id=[]
           for id in matches:
              valid_id.append(id[0])
           if id_deletion in valid_id:
              book.execute("delete from book where ID_book=? ",(id_deletion,))
              print("***** the book is deleted successfully *****")
           else:
              print("unavailable ID! deletion cancelled.")
      else:
          print("Unavailable option!")

                
    else:
       print("sorry,the database of library is empty")
       return
    library1.commit()
    while True:
        ask = input("\nDo you want to delete another book? (yes/no): ").lower().strip()
        if ask == 'yes':
            break # يرجع لبداية الـ while الكبيرة
        elif ask == 'no':
            return # يخرج من الدالة بالكامل
        else:
            print("Please enter yes or no")
# function to serche book
def search_book():
    while True:
        book.execute("select count(*) from book")
        length_book=book.fetchone()[0]
        if length_book >0:
            print("\n" + "="*30)
            print("--- Search Menu ---")
            print("1. Search by ID")
            print("2. Search by Name")
            print("3. Search by Author")
            choice = get_number_or_skip("Please, enter your choice: ")

            # 1. البحث بالـ ID (مباشر)
            if choice == 1:
               ID_serche=get_number_or_skip("enter the ID of book: ")
               book.execute("select * from book where ID_book=?",(ID_serche,))
               row=book.fetchone()
               if row is not None:
                 print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                  
               else:
                  print("❌ No book with this ID found!")

            # 2 & 3. البحث بالاسم أو المؤلف (نظام القائمة)
            elif choice == 2 or choice == 3:
                label = "name" if choice == 2 else "author"
                matches=[]
                query = input(f"Enter the {label} to search: ").strip().lower()
                if label=="name":
                 book.execute("select * from book where lower (name)=? ",(query,))
                elif label=="author":
                 book.execute("select * from book where lower (author)=? ",(query,)) 
                matches = book.fetchall()
                
                # فحص النتائج
                if len(matches)==1:
                    print("-" * 60)
                    for row in matches:
                      print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                    print("-" * 60)
                elif not matches:
                    print(f"❌ No books found with this {label}.")
                else:
                    print(f"\n🔔 Found {len(matches)} books matching your search:")
                    print("-" * 60)
                    for row in matches:
                      print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                    print("-" * 60)

            else:
                print("Unavailable option!")

        else:
            print("Sorry, the database is empty.")
            return
        library1.commit()               
        # سؤال الاستمرارية اللي بيخليك جوه الـ While
        while True:
            ask = input("\nDo you want to search again? (yes/no): ").lower().strip()
            if ask == 'yes':
                break
            elif ask == 'no':
                return
            else:
                print("Please enter yes or no.")

               
#function to borrow a book
def borrow_book():
   while True:
        book.execute("select count(*) from book")
        length_book=book.fetchone()[0]
        if length_book >0:
            print("\n" + "="*30)
            print("--- Borrow Menu ---")
            print("1. Borrow by ID")
            print("2. Borrow by Name")
            print("3. Borrow by Author")
            choice=get_number_or_skip("enter your choice: ")
            if choice==1:
              ID_borrow=get_number_or_skip("enter the ID of book to borrow :")
              book.execute("select * from book where ID_book=?",(ID_borrow,))
              ruselt=book.fetchone()
              if ruselt is not None:
                 if ruselt[3]=="available":
                   book.execute("update book set status='Borrow' where ID_book=?",(ID_borrow,))
                   print("The book is borrowed successfully")
                 else:
                     print("sorry,the book is already borrowed")
              
              else:
                  print("❌ No Book with this ID found!")
            elif choice==2 or choice==3:
               label = "name" if choice == 2 else "author"          
               query = input(f"Enter the {label} to Borrow : ").strip().lower ()   
               if label=="name":
                 book.execute("select * from book where lower(name)=? ",(query,))
               elif label=="author":
                 book.execute("select * from book where lower(author)=? ",(query,)) 
               matches = book.fetchall()
               if  len(matches)==0:
                 print(f"❌ No books found with this {label}.")
               elif len(matches)==1 :
                    if matches[0][3]=="available":
                     book.execute("update book set status='Borrow' where ID_book=?",(matches[0][0],))
                     print("The book is borrowed successfully")
                    else:
                     print("sorry,the book is already borrowed")
               else:
                  print(f"\n🔔 Found {len(matches)} books matching your Borrow:")
                  print("-" * 60)
                  for row in matches:
                      print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                  print("-" * 60)
                  id_borrow=get_number_or_skip("enter the ID of book that you want Borrow:")
                  book.execute("select * from book where ID_book=?",(id_borrow,))
                  ruselt=book.fetchone()
                  if ruselt is not None:
                    if ruselt[3]=="available":
                      book.execute("update book set status='Borrow' where ID_book=?",(id_borrow,))
                      print("The book is borrowed successfully")
                    else:
                      print("sorry,the book is already borrowed")
              
                  else:
                    print("❌ No Book with this ID found!")
            else:
             print("Unavailable option!")
        else:
            print("Sorry, the database is empty.")
            return
        library1.commit()              
        
        # سؤال الاستمرارية اللي بيخليك جوه الـ While
        while True:
            ask = input("\nDo you want to Borrow again? (yes/no): ").lower().strip()
            if ask == 'yes':
                break
            elif ask == 'no':
                return
            else:
                print("Please enter yes or no.") 
        
#function to return book 
def return_book():
   while True:
       book.execute("select count(*) from book")
       length_book = book.fetchone()[0]
       if length_book >0:
            print("\n" + "="*30)
            print("---Return  Menu ---")
            print("1. Return by ID")
            print("2. Return by Name")
            print("3. Return by Author")
            choice=get_number_or_skip("enter your choice: ")
            if choice==1:
               re_id=get_number_or_skip("enter the ID of book that you want return: ")
               book.execute("select * from book where ID_book=?",(re_id,))
               ruselt=book.fetchone()
               if ruselt is not None:
                 if ruselt[3]=="Borrow":
                   book.execute("update book set status='available' where ID_book=?",(re_id,))
                   print("The book is return successfully")
                 else:
                     print("sorry,the book is already available")
              
               else:
                  print("❌ No Book with this ID found!")
            elif choice==2 or choice==3:
               label = "name" if choice == 2 else "author"          
               query = input(f"Enter the {label} to Return : ").strip().lower ()   
               if label=="name":
                 book.execute("select * from book where lower(name)=? ",(query,))
               elif label=="author":
                 book.execute("select * from book where lower(author)=? ",(query,)) 
               matches = book.fetchall()
               if  len(matches)==0:
                 print(f"❌ No books found with this {label}.")
               elif len(matches)==1 :
                    if matches[0][3]=="Borrow":
                     book.execute("update book set status='available' where ID_book=?",(matches[0][0],))
                     print("The book is return successfully")
                    else:
                     print("sorry,the book is already available")
               else:
                  print(f"\n🔔 Found {len(matches)} books matching your return:")
                  print("-" * 60)
                  for row in matches:
                      print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                  print("-" * 60)
                  id_return=get_number_or_skip("enter the ID of book that you want return:")
                  book.execute("select * from book where ID_book=?",(id_return,))
                  ruselt=book.fetchone()
                  if ruselt is not None:
                    if ruselt[3]=="Borrow":
                      book.execute("update book set status='available' where ID_book=?",(id_return,))
                      print("The book is return successfully")
                    else:
                      print("sorry,the book is already available")
              
                  else:
                    print("❌ No Book with this ID found!")

            else:
             print("Unavailable option!")
       else:
            print("Sorry, the database is empty.")
            return
       library1.commit()
       while True:       # سؤال الاستمرارية اللي بيخليك جوه الـ While
            ask = input("\nDo you want to Return again? (yes/no): ").lower().strip()
            if ask == 'yes':
                break
            elif ask == 'no':
                return
            else:
                print("Please enter yes or no.")               
#function to display book           
def display_book():
   while True:
        book.execute("select count(*) from book")
        length_book = book.fetchone()[0]
        if length_book >0:
            print("\n" + "="*30)
            print("---display Menu ---")
            print("1. display all book")
            print("2. display borrow book")
            print("3. display available book")
            choice=get_number_or_skip("enter your choice: ")
            found=False
            if choice==1:
              book.execute("select * from book ")
              result=book.fetchall()
              print(f"\n🔔 Found {len(result)} books :")
              print("-" * 90)
              for row in result:
                print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                print("-" * 90)
            elif choice==2:
              book.execute("select * from book where status='Borrow' ")
              result=book.fetchall()
              print(f"\n🔔 Found {len(result)} books :")
              print("-" * 90)
              for row in result:
                print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                print("-" * 90)
              if len(result)==0:
                      print("NO Borrowed Books")
            elif choice==3:
                book.execute("select * from book where status='available' ")
                result=book.fetchall()
                print(f"\n🔔 Found {len(result)} books :")
                print("-" * 90)
                for row in result:
                    print(f"ID: {row[0]} | Name: {row[1]} | Author: {row[2]} | Status: {row[3]} | number_pages: {row[4]}")
                    print("-" * 90)
                if len(result)==0:
                      print("NO Available Books")
            else:
               print("Unavailable option!")
        else:
            print("Sorry, the database is empty.")
            return
        while True:       # سؤال الاستمرارية اللي بيخليك جوه الـ While
            ask = input("\nDo you want to dispaly again? (yes/no): ").lower().strip()
            if ask == 'yes':
                break
            elif ask == 'no':
                return
            else:
                print("Please enter yes or no.")            
#the main function
def main_function():
    while True:
        print("Welcome to Library System ")
        print("1: add a book")
        print("2: delete a book")
        print("3: serche a book")
        print("4: borrow a book")
        print("5: return a book")
        print("6: display books")
        print("7: exit from system")
        choice=get_number_or_skip("Hello, enter your choice please: ")
        if choice==1:
           add_book()
        elif choice==2:
           delete_book()
        elif choice==3:
           search_book()
        elif choice==4:
           borrow_book()
        elif choice==5:
           return_book()
        elif choice==6:
           display_book()
        elif choice==7:
           print("💕💕 Thank you for using my system 💕💕")
           break
        else:
           print("Unavailable option!")
    library1.close()
main_function()
