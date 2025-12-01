from datetime import datetime
import uuid
import json


class Contact:
    def __init__(self,name,phone,email="",tags=None,notes=""):
       self.id=str(uuid.uuid4())
       self.name=name
       self.phone=phone
       self.email=email 
      


       if tags is None:
        self.tags=[]
       else:
        self.tags=tags



       self.notes=notes
       self.created_at=datetime.now().isoformat()

    def to_dict(self):
       return{
          "id":self.id,
          "name":self.name,
          "phone":self.phone,
          "email":self.email,
          "tags":self.tags,
          "notes":self.notes,
          "created_at":self.created_at
         
       }


    @classmethod
    def from_dict(cls,data):
       obj= cls(
          name=data.get("name",""),
          phone=data.get("phone",""),
          email=data.get("email",""),
          tags=data.get("tags",[]),
          notes=data.get("notes",""),
       )    
                
                
       
       obj.id = data.get("id")
       obj.created_at=data.get("created_at")
       return obj

class AddressBook:
   def __init__(self):
    self.contacts={}
   def add_contact(self,contact):
      self.contacts[contact.id]=contact
      print("contact added with id")


   def list_contacts(self):
      if not self.contacts:
         print("no contacts found")
         return

      for contact in self.contacts.values():
         print(f"{contact.id}:{contact.name}({contact.phone})")


   def get_contact(self,contact_id):
      """return the contact object with given id,or none if not found.""" 

      return self.contacts.get(contact_id)

   def delete_contact(self,contact_id):
      if contact_id in self.contacts:
         del self.contacts[contact_id] 
         print("contact deleted")
      else:
         print("conatct not found.")
         
         
   def save_to_file(self,filename):
     data=[contact.to_dict()for contact in self.contacts.values()]   
     with open(filename,"w")as f:
       json.dump(data,f,indent=4)
     print("contacts saved")






   def load_from_file(self,filename):
           try:
             with open(filename,"r")as f:
               data=json.load(f)

             
             for item in data:
               contact=Contact.from_dict(item)
               self.contacts[contact.id]=contact
             print("contacts loaded")
           except FileNotFoundError:
             print("nosaved file found,starting with empty pjone book")
             


def main():
   book=AddressBook()
   book.load_from_file("contacts.json")
   
   
   while True:
      print("\n---PhoneBook Menu---")
      print("1.Add Contact")
      print("2.list contacts")
      print("3.view contacts by id")
      print("4.delete contacts")
      print("5.save contacts")
      print("6.exit")
   
      choice = input("enter your choice")
      if choice=="1":
        name=input("your name")
        phone=input("phone")
        email=input("email(optional)")
        notes=input("enter notes(optional)")

        tags_input=input("enter tags seperated  by comas(optonal):")
        if tags_input.strip()=="":
          tags=[]
        else:
          tags=[tag.strip()for tag in tags_input.split(",")]

        contact=Contact(name,phone,email,tags,notes)
        book.add_contact(contact)
      
        
      elif choice=="2":
         book.list_contacts()
      
      
      elif choice=="3":
        cid=input("enter contact id:")
        contact = book.get_contact(cid)
        if contact is None:
           print("contact not found")
        else:
           print(f"\nname:{contact.name}")
           print(f"phone{contact.phone}")
           print(f"email{contact.email}")
           print(f"tags{contact.tags}") 
           print(f"notes{contact.notes}")
           print(f"created at{contact.created_at}")

      elif choice=="4":
         cid=input("enter contact id to delete")
         book.delete_contact(cid)
     
      elif choice=="5":
         book.save_to_file("contacts.json")

     
      elif choice=="6":
         print("good bye")
         break
      else:
         print("invalid choice,try again")

if __name__ == "__main__":
   main()   






           
                
                
                
     