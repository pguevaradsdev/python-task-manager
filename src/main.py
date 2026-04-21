"""Python task manager
-----------------------------------------
This module allows to add new tasks to a list of tasks, 
delete the performed tasks and showing the status of all ones.

usage: 
Python 3.11.14
"""

__author__ = "Pablo Guevara Da Silva"
__Version__ = "1.1.0"
__manteiner__ = "Pablo Guevara Da Silva"
__status__ = "development"

#imports
import sys

#importing local modules from the utils package
from utils import helpers as hlpr
list_of_tasks = hlpr.load_data() #stores the tasks
exit = False
while exit == False:
    option = hlpr.options_menu() #call the menu function

    if option == 1: #the program calls the fuction to add one new task or more
        hlpr.add_task(list_of_tasks)
    elif option == 2: # The program calls the function to mark a task as performed
        hlpr.completed_task(list_of_tasks)
    elif option == 3: # The program calls the function to print the list of tasks
        hlpr.print_list(list_of_tasks)
    elif option == 4: # Deletes the task list
        hlpr.delete(list_of_tasks)
    elif option == 5: # Close the program
        exit = True

sys.exit()



