import tkinter as tk
import random

#creates the main window
root = tk.Tk()
root.title('Random')
root.configure(background='white') #sets the bg to white

#setting up the images
d1 = tk.PhotoImage(file = "d1.png") 
d2 = tk.PhotoImage(file = "d2.png") 
d3 = tk.PhotoImage(file = "d3.png") 
d4 = tk.PhotoImage(file = "d4.png") 
d5 = tk.PhotoImage(file = "d5.png") 
d6 = tk.PhotoImage(file = "d6.png") 

numberlist = [1, 2, 3, 4, 5, 6] #the list it will pick randomly from when it rolls the dice

dicelist = [d1, d2, d3, d4, d5, d6] #it matches the index of the random number to the image in this list

#sets the diceimg variables to start out as 1 so they start out showing the side with 1 
dice1img = d1
dice2img = d1

def roll():
    #sets the variables to a random number from the list (1-6)
    dice1number = random.choice(numberlist)
    dice2number = random.choice(numberlist)

    total = dice1number + dice2number #adds them together for the total

    dice1img = dicelist[dice1number-1] #sets dice1img to the item in the dice list that's index matches the dice1number (it does -1 to offset it starting at 0). so 2 from the number list corresponds with d2 in the dice list for example 
    dice1.config(image=dice1img) #changes the image to the one it just selected

    dice2img = dicelist[dice2number-1]#sets dice2img to the item in the dice list that's index matches the dice2number (it does -1 to offset it starting at 0)
    dice2.config(image=dice2img)#changes the image to the one it just selected

    totallabel.config(text='Total: ' + str(total)) #changes the text of the label to say the total


#the title text
titlelabel = tk.Label(root, text='Roll The Dice', font=('Arial', 16, 'bold'), background='white')
titlelabel.grid(row=0, column=0, padx=5, pady=5, columnspan=5)

#the first dice image
dice1 = tk.Label(root, text=" ", image=dice1img, background="white") 
dice1.grid(row=3, column=0, padx=(20, 3))

#the second dice image
dice2 = tk.Label(root, text=" ", image=dice2img, background="white") 
dice2.grid(row=3, column=1, padx=(3, 20))

#displays the total
totallabel = tk.Label(root, text = 'Total: ', bg = 'white') 
totallabel.grid(row=4, column=0, columnspan=5, padx=0, pady=5)

#the button to roll the dice
confirmbutton = tk.Button(root, text='Roll', command=roll)
confirmbutton.grid(row=5, column=0, columnspan=5, pady=(5, 8))

#runs it
root.mainloop()