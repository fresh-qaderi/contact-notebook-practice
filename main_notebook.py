from mod_notebook import *
while True:
    option=show_menu_items()
    if option=="1":
        new_contact = contact_creator()
        contact_adder(list_contact, new_contact)
        print(50 * "*")
    elif option=="2":
        result=find_by_family(list_contact,input("Enter family:").title())
        if result:
            print(result)
        else:
            print('Not Found!!!')
        print(50 * "*")

    elif option == "3":
        contact=find_by_number(list_contact,input("Enter number:"))
        if contact:
            print(f"Contact:\n{contact['name']:10} {contact['family']:10} {contact['number']:12} {contact['status']:10}")
        else:
            print("Not Found!!!!")
        print(50 * "*")

    elif option == "4":
        show_me_contacts(list_contact)
        print(50*"*")

    elif option == "0":
        print("Good Bye")
        break
    else:
        print("Invalid option!")