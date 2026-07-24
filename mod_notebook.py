
list_contact=[]
def show_menu_items():
    print("1: Add contact")
    print("2: Find by family")
    print("3: Find by number")
    print("4: Show me contacts")
    print("0: Exit")
    print(50*"*")
    option=input("Enter option:")
    return option

def contact_creator():
    name=input("Enter name:").title()
    family=input("Enter family:").title()
    number=input("Enter number:")
    status=input("Enter status:").title()
    contact={"name":name,"family":family,"number":number,"status":status}
    return contact

# def contact_adder(list_contact:list,new_contact:dict):
#     for contact in list_contact:
#         if contact["number"]==new_contact["number"]:
#             print("Duplicate contact!!!")
#             break
#         else:
#             list_contact.append(new_contact)          اشکال این تابع این است که اصلا حلقه اجرا نمی شود که اولین مخاطب را ذخیره کند!!!
#   چرا اجرا نمی شود؟چون لیست خالی است و پس پیمایشی در کار نیست که اجرا کند.در واقع حلقه های for و while حلقه های شرطی اند یعنی حلقه ی for مثلا اینجا اینگونه ترجمه می شود:
#  در صورت وجود contact در list_contact برو همه را چک کن ببین if.......در صورتیکه هنوز contact ی نداریم که بره ببینه و چک کنه
# پس اصلا چک کردن را شروع نمی کند و این یعنی هیچ گاه مخاطب اول اضافه نخواهد شد و به تبع مخاطب های دیگر

def contact_adder(list_contact:list,new_contact:dict)->bool:
    for contact in list_contact:
        if contact["number"]==new_contact["number"]:
            return False
    list_contact.append(new_contact)
    return True


def show_me_contacts(list_contact:list):
    print("list of contact:")
    for contact in list_contact:
        print(f"{contact['name']:10} {contact['family']:10} {contact['number']:12} {contact['status']:10}")

def find_by_family(list_contact:list,family:str)->list:
    """

    :param list_contact: لیست مخاطب ها را بهش بده
    :param family: فامیلی ای که برای سرچ میخوای بش بده
    :return:لیست مخاطبین با این نام خانوادگی خروجی تابع خواهد بود
    """
    result=[]
    for contact in list_contact:
        if contact["family"]==family.title():
            result.append(contact)
    return result

def find_by_number(list_contact:list,number:str):
    """

    :param list_contact: لیست مخاطب ها را بهش بده
    :param number: شماره ای که برای سرچ میخوای بش بده
    :return: اطلاعات مخاطب  با آن شماره در صورت وجود در لیست
    """
    for contact in list_contact:
        if number==contact["number"]:
            return contact
    else:
        return None



