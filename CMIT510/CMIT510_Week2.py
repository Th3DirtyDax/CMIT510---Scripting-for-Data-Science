############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 13 July 2025
#
# Course: Week 2 Assignment 2 - CMIT-510
#
# Assignment Aim: In this assignment, you will
# write a python script that uses a stack and
# queue and performs various operations.
#
############################
from collections import deque

# getUserInput function is designed as the helper function for the follow two
def getUserInput(numItems):
    # list to store the items
    itemsList = []
    #loop through to create the lists with the appropriate number of elements
    for i in range(numItems):
        # request user input and at 1 to the count each time until loop reaches designated number
        userInput = input(f"Please enter an item: ").title()
        #add the user input to the list
        itemsList.append(userInput)
    return itemsList

#myQueue function
def myQueue(queueList):
    #add a 6th item
    queueList.append("Queue6")
    #get the fourth and last item
    fourthQueueItem = queueList[3]
    lastQueueItem = queueList[-1]
    #return the tuple but ensure output states the added queue item is
    return fourthQueueItem, f"Added queue item is {lastQueueItem}"

# myStack function
def myStack(stackList):

    #print the size of the stack
    print(f"The stack size is {len(stackList)}")
    #Get the bottom of the stack
    bottomItem = stackList[0]
    # return the bottom item
    return f"The bottom item on the stack is {bottomItem}"

#The main function
def main():
    # call getUserInput to loop 5 times for input and store
    myQueueList = getUserInput(5)
    # deque before passing to myQueue function
    myQueueDeque = deque(myQueueList)
    # store tuple result to call the myQueue function
    tupleResult = myQueue(myQueueDeque)
    print(f"The returned tuple is", tupleResult)

    # Call getUserInput to loop 3 times for myStack
    myStackList = getUserInput(3)
    # call myStack function here to store information from the function
    stackSizeBottom = myStack(myStackList)
    #print the information from the myStack function
    print(stackSizeBottom)

#call main function to run the script
main()