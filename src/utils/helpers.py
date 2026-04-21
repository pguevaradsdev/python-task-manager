# Helpers.py

import time
import json

def load_data():
    "This function load the json file with the stored information if there is one and if not "
    "will return an empty file to be fulled"
    try:
        with open("tasks.json", "r") as f: # The function opens the file in read mode and returns the data stored in the file as a list of tasks, if there is an error while opening the file, it will return an empty list
            return json.load(f)
    except FileNotFoundError: # If the file does not exist, it will return an empty list
        return []
    except json.JSONDecodeError: # If the file is empty or has an invalid format, it will return an empty list
        return []

def save_file(list):
    "This function saves the data in a Json file to be used again when the program starts"
    try:
        with open("tasks.json", "w") as file: # The function opens the file in write mode and saves the list of tasks in a Json format with an indentation of 4 spaces to make it more readable, if there is an error while saving the file, it will show an error message
            return json.dump(list, file, indent=4)
    except Exception as e: # If there is an error while saving the file, it will show an error message with the error that occurred
        print(f"An Error has occurred: {e}")

def options_menu():
    "This function shows a list of options to the users and allows the user to choose one"
    time.sleep(1)
    print("_____________________________________________________________________________")
    print("Select one option:")
    try:
        option = int(input("Press:  \n1. To add a new task. \n2. To mark a task as complete. \
        \n3. To show the tasks list. \n4. To delete the list. \n5. To leave the program. \n"))
        # The function shows a menu with the options to the user and allows the user to choose one by entering the number of the option, if the user enters an invalid option, it will show an error message and return 0 to the main function to show the menu again
    except ValueError: # If the user enters a non-integer value, it will show an error message and return 0 to the main function to show the menu again
        print("Invalid option, please try again")
        return 0

    return option

def add_task(list_of_tasks):
    "This function allows the user to add one or more new tasks"
    exit_add = False
    while exit_add == False:
        name = input("Enter the name of the task: ")
        description = input("Enter a small description of the task: ")
        task = {"Name":name, "Description":description, "Status":"Pending"} # Save the input into a dictionary
        list_of_tasks.append(task) # Add the task as a dictionary to the list of tasks
        save_file(list_of_tasks) # Calls the function to save the upgraded list in a Json file
        new_task = input("Do you want to add a new task? y/n ").lower()
        if new_task == "n":
            exit_add = True # After asking the user if wants to add another task if the answer is: n(no), the function ends
    return list_of_tasks

def completed_task(list_of_tasks):
    "This function allows the user to mark a task as complete by changing the status of the task to done"
    done = input("Enter the name of the task thats you want to mark as complete: ")
    for task in list_of_tasks: # The function iterates through the list of tasks and if the name of the task is the same as the one that the user wants to mark as complete, it changes the status of that task to done and saves the file with the new information
        if task["Name"] == done:
            task["Status"] = "Done"
            save_file(list_of_tasks)
    return list_of_tasks

def print_list(list_of_tasks):
    "This function prints the list of tasks with all the information of each one"
    task_number = 0
    time.sleep(1)
    print("Tasks List:")
    for task in list_of_tasks:
        task_number += 1 # The function iterates through the list of tasks and prints the name, description and status of each one with a number to identify it
        print(f"Task number {task_number}:")# The number of the task is printed before the information of the task to make it easier for the user to identify it
        print(task) # The information of the task is printed as a dictionary with the name, description and status of the task

def delete(list_of_task):
    "This function deletes the list"
    list_of_task.clear() # The function clears the list of tasks and saves the file with the new information, which is an empty list
    save_file(list_of_task) # Calls the function to save the upgraded list in a Json file
    print("The list is empty.")