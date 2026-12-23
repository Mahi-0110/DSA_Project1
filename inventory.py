print("================================ SNACKAGEDDON SURVIVAL INVENTORY SYSTEM================================\n"
    "1. Add Item\n"
    "2. Remove Item\n"
    "3. Display Inventory\n"
    "4. Search Item\n"
    "5. Count Item\n"
    "6. Find First Occurrence\n"
    "7. Find All Occurrence\n"
    "8. Find total_all_items\n"
    "9. Find first and last_item\n"
    "10. find_longest_item\n"
    "11. inventory_frequency\n"
    "12. Highest frequency\n"
    "13. Least Frequency\n"
    "0. Exit")
inventory_=  [
        "Pizza",
        "Energy Drink",
        "Water",
        "Pizza",
        "Medicine"
]

def user_choice():
    while True:
        try:
            user = int(input("enter your choice:"))
        
            if user == 1:
                add_new_item()
            elif user == 2:
                remove_existing_item()
            elif user == 3:
                print(inventory_)
            elif user == 4:
                search_item()
            elif user == 5:
                count_item()
            elif user == 6:
                print(find_first_item())
            elif user ==7:
                
                find_all_occurence()
            elif user ==8:
                print(total_all_items())
            elif user ==9:
                print(first_last_item())
            elif user == 10:
                print(find_longest_item())
            elif user == 11:
                print(inventory_frequency())
            elif user == 12:
                print(highest_frequency_())
            elif user == 13:
                print(least_frequency_())

            elif user == 0:
                print("Thank you for Visting")
                break

            else:
                print("Vaild input")
        except ValueError:
            print("Enter Vaild Input In Intger")
            
            

#Add a new item.
def add_new_item():
    admin_input = input("Enter New Item:").split(',')
    for item in admin_input:
        cleaned_items=item.strip()
        if item.strip():
            inventory_.append(cleaned_items)
        
        
#Remove Items
def remove_existing_item():
    admin_remove = input("Enter Item:")
    if admin_remove in inventory_:
        inventory_.remove(admin_remove)
        print("Item removed successfully!")
    else:
        print("Not found")
#Search Items
def search_item():
    admin_search = input("Enter Item:")
    if admin_search in inventory_:
        print(f"{admin_search} is Found")
    else:
        print(f"{admin_search} is not found")
#Count Items
def count_item():
    admin_count = input("Enter Item:")
    count =0
    for i in range(len(inventory_)):
        if inventory_[i] == admin_count:
            count+=1
    print(count)
#Find the First Occurence
def find_first_item():
    target = input("Enter Item here:")
    for i in range(len(inventory_)):
        if inventory_[i] == target:
            return i
    else:
        return "No Item is Found"    
def find_all_occurence():
    target = input("Enter Item:")
    result = []
    for i in range(len(inventory_)):
        if target == inventory_[i]:
            result.append(i)
    print(f"{target}:{result}")
def total_all_items():
    total = len(inventory_)
    return total
def first_last_item():
    if len(inventory_) == 0:
        return "Inventory is Zero"
    return f"First Item:{inventory_[0]},Last Item: {inventory_[len(inventory_)-1]}"

def find_longest_item():
    if len(inventory_)==0:
        return "Inventory is Empty"
    long_est = inventory_[0]
    for i in range(len(inventory_)):
        if len(inventory_[i])>len(long_est):
            long_est=inventory_[i]

    return long_est
def inventory_frequency():
    frequency_={}
    for num in inventory_:
        frequency_[num]=frequency_.get(num,0)+1
    return frequency_
def highest_frequency_():
    frequency = inventory_frequency()
    highest = 0
    if len(inventory_) == 0:
        return 
    res =[]
    for item,count in frequency.items():
        if count>highest:
            highest = count
            res.clear()
            res.append(item)
        elif count == highest:
            res.append(item)
        
    return res
def least_frequency_():
    frequency_=inventory_frequency()
    res = []
    lowest =float('inf')
    for item,count in frequency_.items():
        if count<lowest:
            lowest = count
            res.clear()
            res.append(item)
        elif count == lowest:
            res.append(item)
        else:
            pass
    return res 


    

user_choice()
