#shows the elements of the list
def show_list(list):
    if  0 != len(list):
        for i in list:
            print(i)
    else:
        print("The list is empty.\n")

#adds the tasks to the lsit
def add_to_list(item):
    if item in list:
        print("Item already present")
    else:
        item = '[] '+ item
        list.append(item)
    return list

#marks the list as done
def mark_done(number):
    
    list[number-1] = '*' + list[number-1].strip('[]')
    
    return list

#delete items one by one
def del_item(item):
    for i in list:
        if item == i.strip('[] ') or item == i.strip('* '):
            list.remove(i)
    return list
#adds the sequence of tasks all at once
def seq_of_list(listed):
    for i in listed.split('-'):
        add_to_list(i)
    return list

#real fun begins here
list = []
while True:
    print('Welcome to the To-Do List creator'.center(20,'*'))
    print("1. Check your task")
    print("2. Add to the list")
    print("3. Mark the task as done")
    print("4. Delete the task")
    print("5. Add sequence of list")
    print("6. Exit the program")
    try:
        option = int(input())
    except Exception as e:
        print("Please enter the above mentioned number.")
        continue
    if option <= 0 or option >= 7:
        print("Number should be within the limit")
        continue
    if option == 1:
        show_list(list)
    if option == 2:
        task = input("Enter your task: ")
        add_to_list(task)
    if option == 3:
        show_list(list)
        option = int(input("Which of the task you have completed? Provide us with the number: "))
        mark_done(option)
    if option == 4:
        option = input("Which of the task you want to delete")
        del_item(option)
    if option == 5:
        option =  input("Enter the tasks you want to add at once.\nNote: hit enter - you finish writing your task.")
        seq_of_list(option)
    if option == 6:
        break

print("Thank you for using our To-do list.")  