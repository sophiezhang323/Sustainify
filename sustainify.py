# Serves as an application where users can track their environment-related habits including transportation, plants, and purchases, while comparing with other users in order to encourage eco-friendly daily actions.
# Default Windows fonts may need to be downloaded depending on the laptop on which this program is run

# imports tkinter and necessary modules
import tkinter
from tkinter import *
from tkinter import simpledialog, messagebox

# fonts used in app
titleFont = ("Cutes", 40)
subtitleFont = ("Cutes", 30)
textFont = ("Gill Sans MT", 15)
headerFont = ("Gill Sans MT", 11, "bold")
smallFont = ("Gill Sans MT", 13)

# user class for information and behaviour of user
class User(object):
    # attributes of user
    __username = ""
    __password = ""
    __firstName = ""
    __lastName = ""
    __transportationLog = [] # each element will be of the form [date, method, distance, CO₂ used, notes]
    __plantLog = [] # each element will be of the form [name, sunlight needed, water needed, fertilizer needed, location, last watered, last fertilized, recent notes]
    __purchaseLog = [] # each element will be of the form [date, item, source, notes]
    
    # initializes attributes by setting them equal to the given parameters
    def __init__(self, u, p, f, l, transportation, plant, purchase):
        # sets attributes to appropriate values
        self.__username = u
        self.__password = p
        self.__firstName = f
        self.__lastName = l
        self.__transportationLog = transportation
        self.__plantLog = plant
        self.__purchaseLog = purchase
    
    # accessors
    
    # returns the value of the __username attribute
    def getUsername(self):
        return self.__username
    
    # returns the value of the __password attribute
    def getPassword(self):
        return self.__password
    
    # returns the value of the __firstName attribute
    def getFirstName(self):
        return self.__firstName
    
    # returns the value of the __lastName attribute
    def getLastName(self):
        return self.__lastName
    
    # returns the value of the __transportationLog attribute
    def getTransportationLog(self):
        return self.__transportationLog
    
    # returns the value of the __plantLog attribute
    def getPlantLog(self):
        return self.__plantLog
    
    # returns the value of the __purchaseLog attribute
    def getPurchaseLog(self):
        return self.__purchaseLog
    
    # mutators
    
    # sets the __username attribute to a new value
    def setUsername(self, new):
        self.__username = new
        
    # sets the __password attribute to a new value
    def setPassword(self, new):
        self.__password = new
    
    # sets the __firstName attribute to a new value
    def setFirstName(self, new):
        self.__firstName = new
    
    # sets the __lastName attribute to a new value
    def setLastName(self, new):
        self.__lastName = new
    
    # sets the __transportationLog attribute to a new value
    def setTransportationLog(self, new):
        self.__transportationLog = new
    
    # sets the __plantLog attribute to a new value
    def setPlantLog(self, new):
        self.__plantLog = new
    
    # sets the __purchaseLog attribute to a new value
    def setPurchaseLog(self, new):
        self.__purchaseLog = new
    
    # overloaded methods
    
    # returns all the information about the user's attributes as a string
    def __str__(self):
        # creates string displaying transportation logs
        transportations = ""
        for log in self.__transportationLog:
            transportations += "\nDate: {}, Method: {}, Distance (km): {}, CO₂ used (kg): {}, Notes: {}".format(log[0], log[1], log[2], log[3], log[4])
        
        # creates string displaying plant logs
        plants = ""
        for log in self.__plantLog:
            plants += "\nName: {}, Sunlight needed: {}, Water needed: {}, Fertilizer needed: {}, Location: {}, Last watered: {}, Last fertilized: {}, Recent notes: {}".format(log[0], log[1], log[2], log[3], log[4], log[5], log[6], log[7])
        
        # creates string displaying purchase logs
        purchases = ""
        for log in self.__purchaseLog:
            purchases += "\nDate: {}, Item: {}, Source: {}, Notes: {}".format(log[0], log[1], log[2], log[3])
        
        # combines and returns user info and logs together as a string
        return "Username: {}\nPassword: {}\nFirst name: {}\nLast name: {}\n\nTransportation log: {}\n\nPlant log: {}\n\nPurchase log: {}".format(self.__username, self.__password, self.__firstName, self.__lastName, transportations, plants, purchases)
    
    # determines whether one user has saved more CO₂ than another
    def __gt__(self, other):
        if self.findTotalCO2Saved() > other.findTotalCO2Saved(): # self has saved more CO₂ than other
            return True
        return False
    
    # determines whether one user has saved less CO₂ than another
    def __lt__(self, other):
        if self.findTotalCO2Saved() < other.findTotalCO2Saved(): # self has saved less CO₂ than other
            return True
        return False
    
    # determines whether one user has saved the same amount of CO₂ as another
    def __eq__(self, other):
        if self.findTotalCO2Saved() == other.findTotalCO2Saved(): # self and other have the same amount of CO₂ saved
            return True
        return False
    
    # unique methods
    
    # logs all information for a transportation entry by updating __transportationLog attribute
    def logTransportation(self, distance, month, day, year, method, notes):
        # finds amount of CO₂ used by multiplying distance by 0.192 if method of transport uses CO₂
        co2=0
        if method == "Car" or method == "Transit":
            co2 = distance*0.192 # 0.192 kg per km
        
        # creates list representing this log, adds it to 2d list of all logs
        newLog = ["{}/{}/{}".format(month, day, year), method, distance, co2, notes]
        self.__transportationLog.append(newLog)
    
    # calculates total CO₂ emissions based on transportation logs
    def findTotalCO2Emissions(self):
        total = 0
        for log in self.__transportationLog: # iterate through each transportation log
            total += log[3] # index 3 corresponds to CO₂ emissions
        
        return total
    
    # calculates total CO₂ saved based on transportation logs
    def findTotalCO2Saved(self):
        total = 0
        for log in self.__transportationLog: # iterate through transportation logs
            if log[1] != "Car" and log[1] != "Transit": # method of transport does not use CO₂
                total += 0.192*log[2] # saves 0.192 kg per km, index 2 corresponds to distance
                
        return total
    
    # logs an update for a plant by updating __plantLog attribute
    def logPlantUpdate(self, plantName, month, day, year, watered, fertilized, notes):
        for log in self.__plantLog: # iterate through plants
            if log[0] == plantName: # finds desired plant
                date = "{}/{}/{}".format(month, day, year)
                
                # updates last watered date, last fertilized date, and recent notes when applicable
                if watered == 'Yes':
                    log[5] = date
                if fertilized == 'Yes':
                    log[6] = date
                if notes != "":
                    log[7] = notes
    
    # adds the information for a new plant to the __plantLog attribute
    def addNewPlant(self, plantName, sunlight, water, fertilizer, location):
        self.__plantLog.append([plantName, sunlight, water, fertilizer, location, 'N/A', 'N/A', 'N/A'])
    
    # removes a particular plant from the __plantLog attribute
    def removePlant(self, plantName):
        for plant in self.__plantLog:
            if plant[0] == plantName: # finds desired plant
                self.__plantLog.remove(plant)
    
    # logs all information for a purchase by updating __purchaseLog attribute
    def logPurchase(self, month, day, year, item, source, notes):
        self.__purchaseLog.append(["{}/{}/{}".format(month, day, year), item, source, notes])
    
    # determines how many purchases are of a sustainable source
    def findTotalSustainablePurchases(self):
        total = 0
        for purchase in self.__purchaseLog: # iterates through each purchase
            if purchase[2] in ['Secondhand', 'Local', 'Sustainable brand']: # all sources except mainstream brand qualify as sustainable
                total += 1
        
        return total

# screen parent class for creating app screens
class Screen():
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):
        self.win = wn
        self.mode = m
        
        # sets window title, location, and dimensions
        self.win.title(titleGiven)
        location = "{}x{}+{}+{}".format(sw, sh, xPos,yPos)
        self.win.geometry(location)
        
        # initializes user-related attributes
        self.users = u
        self.currentUser = current
        
        # creates menu bar
        self.menuBar = Menu(self.win)
        self.win.configure(menu=self.menuBar)
        
        # creates navigation menu with exit command
        self.navigateMenu = Menu(self.menuBar)
        self.navigateMenu.add_command(label = "Exit", command=lambda:self.navigateToScreen("Exit"))
        self.menuBar.add_cascade(label="Navigate", menu=self.navigateMenu)
        
        # creates edit menu with light mode and dark mode commands
        self.editMenu = Menu(self.menuBar)
        self.editMenu.add_command(label="Light mode", command=self.lightMode)
        self.editMenu.add_command(label="Dark mode", command=self.darkMode)
        self.menuBar.add_cascade(label="Edit", menu=self.editMenu)
        
        # initializes lists storing widgets, to be configured when changing to light/dark mode
        self.titleFrames = []
        self.titleLabels = []
        self.frames = []
        self.labels = []
        self.buttons = []
        self.entries = []
        self.radiobuttons = []
    
    # closes current screen and opens the desired new screen
    def navigateToScreen(self, newScreen):
        if newScreen == "Exit":
            # final checkpoint to ensure files are updated, and exits application
            self.saveData()
            exit()
        
        elif newScreen == "Login":
            # causes user to log out
            self.currentUser = None
            
            # closes current screen and opens login screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = LoginScreen(self.newScreen, "Login", 650, 400, 400, 150, self.users, self.currentUser, self.mode)
        
        elif newScreen == "Overview":
            # closes current screen and opens overview screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = OverviewScreen(self.newScreen, "Overview", 600, 400, 400, 150, self.users, self.currentUser, self.mode)
        
        elif newScreen == "Transportation":
            # closes current screen and opens transportation screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = TransportationScreen(self.newScreen, "Transportation", 800, 500, 400, 150, self.users, self.currentUser, self.mode)
        
        elif newScreen == "Plants":
            # closes current screen and opens plant screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = PlantScreen(self.newScreen, "Plants", 600, 400, 400, 150, self.users, self.currentUser, self.mode)
        
        elif newScreen == "Purchases":
            # closes current screen and opens purchases screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = PurchaseScreen(self.newScreen, "Purchases", 830, 500, 400, 150, self.users, self.currentUser, self.mode)
            
    # configures widgets on screen to light mode aesthetic
    def lightMode(self):
        self.win.configure(bg='white')
        self.mode = 'light'
        
        # for each list of various widgets, configures elements to the correct colour
        for i in self.titleFrames:
            i.configure(bg='honeydew')
        
        for i in self.titleLabels:
            i.configure(bg='honeydew', fg='green')
        
        for i in self.frames:
            i.configure(bg='white')
        
        for i in self.labels:
            i.configure(bg='white', fg='sea green')
        
        for i in self.buttons:
            i.configure(bg='#deece9', fg='sea green', activebackground='#deece9', activeforeground='sea green')
        
        for i in self.entries:
            i.configure(bg='white', fg='sea green')
        
        for i in self.radiobuttons:
            i.configure(bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
    
    # configures widgets on screen to dark mode aesthetic
    def darkMode(self):
        self.win.configure(bg='dark slate gray')
        self.mode = 'dark'
        
        # for each list of various widgets, configures elements to the correct colour
        for i in self.titleFrames:
            i.configure(bg='green')
        
        for i in self.titleLabels:
            i.configure(bg='green', fg='honeydew')
        
        for i in self.frames:
            i.configure(bg='dark slate gray')
        
        for i in self.labels:
            i.configure(bg='dark slate gray', fg='white')
        
        for i in self.buttons:
            i.configure(bg='dark green', fg='white', activebackground='dark green', activeforeground='#deece9')
        
        for i in self.entries:
            i.configure(bg='dark slate gray', fg='white')
        
        for i in self.radiobuttons:
            i.configure(bg='dark slate gray', fg='white', activebackground='dark slate gray', activeforeground='white')
    
    # saves data about users to files so information is not lost when closing the application
    def saveData(self):
        # opens each data file in writing mode
        userInfoWriter = open('user_info.txt', 'w')
        transportationLogWriter = open('transportation_logs.txt', 'w')
        plantLogWriter = open('plant_logs.txt', 'w')
        purchaseLogWriter = open('purchase_logs.txt', 'w')
        
        for user in self.users: # iterates through users
            # update user info (tabs separate user info, each line represents a user)
            userInfoWriter.write(user.getUsername() + '\t' + user.getPassword() + '\t' + user.getFirstName() + '\t' + user.getLastName())
            userInfoWriter.write('\n')
            
            # update transportation logs (tabs separate transportation entry details, each line represents a transportation entry)
            for log in user.getTransportationLog():
                transportationLogWriter.write(user.getUsername() + '\t' + log[0] + '\t' + log[1] + '\t' + str(log[2]) + '\t' + str(log[3]) + '\t' + log[4])
                transportationLogWriter.write('\n')
            
            # update plant logs (tabs separate plant details, each line represents a plant)
            for log in user.getPlantLog():
                plantLogWriter.write(user.getUsername() + '\t' + log[0] + '\t' + log[1] + '\t' + log[2] + '\t' + log[3] + '\t' + log[4] + '\t' + log[5] + '\t' + log[6] + '\t' + log[7])
                plantLogWriter.write('\n')
            
            # update purchase logs (tabs separate purchase details, each line represents a purchase)
            for log in user.getPurchaseLog():
                purchaseLogWriter.write(user.getUsername() + '\t' + log[0] + '\t' + log[1] + '\t' + log[2] + '\t' + log[3])
                purchaseLogWriter.write('\n')
        
        # closes each data file
        userInfoWriter.close()
        transportationLogWriter.close()
        plantLogWriter.close()
        purchaseLogWriter.close()

# login screen child class for logging in to app
class LoginScreen(Screen):
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for login screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m) # calls constructor for Screen parent class
        
        # frame with title label
        self.frame1 = Frame(self.win, bg='honeydew', width=650, height=60)
        self.frame1.pack(fill=BOTH, expand=1)
        self.frame1.pack_propagate(0)
        
        self.titleLabel = Label(self.frame1, text='Welcome to Sustainify!', bg='honeydew', fg='green', font=titleFont, pady=15)
        self.titleLabel.pack()
        
        # frame with left side of screen
        self.frameL = Frame(self.win, width=300, height=340)
        self.frameL.pack(side=LEFT, fill=BOTH, expand=1)
        self.frameL.pack_propagate(0)
        
        # frame with subtitle label
        self.frame2 = Frame(self.frameL, bg='white', width=300, height=60)
        self.frame2.pack(side=TOP, fill=BOTH, expand=1)
        self.frame2.pack_propagate(0)
        
        self.subtitleLabel = Label(self.frame2, text='Login', bg='white', fg='sea green', font=subtitleFont, pady=10)
        self.subtitleLabel.pack()
        
        # frame with login entries
        self.frame3 = Frame(self.frameL, bg='white', width=300, height=80)
        self.frame3.pack(side=TOP, fill=BOTH, expand=1)
        self.frame3.pack_propagate(0)
        
        # creates username label and entry
        self.usernameLabel = Label(self.frame3, text='Username:', bg='white', fg='sea green', font=textFont, padx=15)
        self.usernameLabel.grid(row=0, column=0)
        self.usernameEntry = Entry(self.frame3, bg='white', fg='sea green', font=textFont, width=15)
        self.usernameEntry.grid(row=0, column=1)
        
        # creates password label and entry
        self.passwordLabel = Label(self.frame3, text='Password:', bg='white', fg='sea green', font=textFont, padx=15)
        self.passwordLabel.grid(row=1, column=0)
        self.passwordEntry = Entry(self.frame3, bg='white', fg='sea green', font=textFont, width=15, show="*")
        self.passwordEntry.grid(row=1, column=1)
        
        # frame with login buttons
        self.frame4 = Frame(self.frameL, bg='white', width=300, height=200)
        self.frame4.pack(side=TOP, fill=BOTH, expand=1)
        self.frame4.pack_propagate(0)
        
        # creates buttons for login, create account, and clear
        self.loginButton = Button(self.frame4, text='Login', bg='#deece9', fg='sea green', font=textFont, command=self.login, padx=15, activebackground='#deece9', activeforeground='sea green')
        self.loginButton.pack(pady=2)
        
        self.createButton = Button(self.frame4, text='Create Account', bg='#deece9', fg='sea green', font=textFont, command=self.createAccount, padx=15, activebackground='#deece9', activeforeground='sea green')
        self.createButton.pack(pady=2)
        
        self.clearButton = Button(self.frame4, text='Clear', bg='#deece9', fg='sea green', font=textFont, command=self.clear, padx=15, activebackground='#deece9', activeforeground='sea green')
        self.clearButton.pack(pady=2)
        
        # creates label displaying result of login
        self.loginResult = Label(self.frame4, text='Fill out your credentials to login!', bg='white', fg='sea green', font=textFont, padx=15)
        self.loginResult.pack()
        
        # frame with right side of screen
        self.frameR = Frame(self.win, bg='mint cream', width=350, height=340)
        self.frameR.pack(side=RIGHT, fill=BOTH, expand=1)
        self.frameR.pack_propagate(0)
        
        # creates image of tree
        self.treeImage = PhotoImage(file="tree.gif")
        self.treeImageLabel = Label(self.frameR, image=self.treeImage, bg='white')
        self.treeImageLabel.pack()
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.titleFrames = [self.frame1]
        self.titleLabels = [self.titleLabel]
        self.frames = [self.frame2, self.frame3, self.frame4, self.frameR]
        self.labels = [self.subtitleLabel, self.usernameLabel, self.passwordLabel, self.loginResult, self.treeImageLabel]
        self.buttons = [self.loginButton, self.clearButton, self.createButton]
        self.entries = [self.usernameEntry, self.passwordEntry]
    
    # checks if username and password in entries are valid; displays error messages, updates currentUser attribute, opens overview screen when applicable
    def login(self):
        usernameGuess = self.usernameEntry.get()
        passwordGuess = self.passwordEntry.get()
        
        if usernameGuess == "" or passwordGuess == "": # user guesses blank strings
            self.loginResult.configure(text="Entries can't be empty!")
            
        else: # user's guesses aren't blank
            found = False
            for user in self.users: # iterates through users
                if user.getUsername() == usernameGuess and user.getPassword() == passwordGuess: # identifies match
                    # updates attributes, switches to overview screen
                    self.currentUser = user
                    self.navigateToScreen('Overview')
                    
                    found = True
                    
            if found == False: # a match was not found
                self.loginResult.configure(text="Username/password incorrect.")
    
    # adds a new User object to users attribute based on the username and password entries, results in dialogue boxes asking for first and last name
    def createAccount(self):
        newUsername = self.usernameEntry.get()
        newPassword = self.passwordEntry.get()
        
        if newUsername == "" or newPassword == "": # user tries to make empty username or password
            self.loginResult.configure(text="Entries can't be empty!")
        
        else: # user's entries are not empty
            # ensures username is not used already
            works = True
            for user in self.users:
                if user.getUsername() == newUsername:
                    self.loginResult.configure(text='This user already exists!')
                    works = False
            
            if works == True: # username is free
                # asks for first name
                firstNameInput = simpledialog.askstring("Input", "What is your first name?", parent = self.win)
                while firstNameInput == "":
                    firstNameInput = simpledialog.askstring("Input", "What is your first name?", parent = self.win)
                
                if firstNameInput != None: # ensures user did not cancel or close the dialogue box
                    # asks for last name
                    lastNameInput = simpledialog.askstring("Input", "What is your last name?", parent = self.win)
                    while lastNameInput == "":
                        lastNameInput = simpledialog.askstring("Input", "What is your last name?", parent = self.win)
                    
                    if lastNameInput != None: # ensures user did not cancel or close the dialogue box
                        # adds user to list of users
                        newUser = User(newUsername, newPassword, firstNameInput, lastNameInput, [], [], [])
                        self.users.append(newUser)
                        
                        # updates screen to indicate success
                        self.loginResult.configure(text='New account created!')
                        
                        self.saveData() # ensures user_info.txt file is updated
    
    # clears the text in the username and password entries
    def clear(self):
        # deletes everything in username and password entries
        self.usernameEntry.delete(0, END)
        self.passwordEntry.delete(0, END)

# overview screen child class for seeing overview of account and leaderboard
class OverviewScreen(Screen):
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for overview screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):        
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m)  # calls constructor for Screen parent class
        
        # frame with title label
        self.frame1 = Frame(self.win, bg='honeydew', width=600, height=60)
        self.frame1.pack(fill=BOTH, expand=1)
        self.frame1.pack_propagate(0)
        
        self.titleLabel = Label(self.frame1, text='Overview', bg='honeydew', fg='green', font=titleFont, pady=15)
        self.titleLabel.pack()
        
        # frame with left side of screen
        self.frameL = Frame(self.win, width=320, height=340)
        self.frameL.pack(side=LEFT, fill=BOTH, expand=1)
        self.frameL.pack_propagate(0)
        
        # frame with name and username labels
        self.frame2 = Frame(self.frameL, bg='white', width=320, height=120)
        self.frame2.pack(side=TOP, fill=BOTH, expand=1)
        self.frame2.pack_propagate(0)
        
        self.nameLabel = Label(self.frame2, bg='white', text='Name: {} {}'.format(self.currentUser.getFirstName(), self.currentUser.getLastName()), fg='sea green', font=textFont)
        self.nameLabel.pack()
        
        self.usernameLabel = Label(self.frame2, bg='white', text='Username: {}'.format(self.currentUser.getUsername()), fg='sea green', font=textFont)
        self.usernameLabel.pack()
        
        # frame with new username and password entries
        self.frame3 = Frame(self.frameL, bg='white', width=320, height=100)
        self.frame3.pack(side=TOP, fill=BOTH, expand=1)
        self.frame3.pack_propagate(0)
        
        self.newUsernameLabel = Label(self.frame3, text='New username:', bg='white', fg='sea green', font=textFont, padx=15)
        self.newUsernameLabel.grid(row=0, column=0)
        self.newUsernameEntry = Entry(self.frame3, bg='white', fg='sea green', font=textFont, width=12)
        self.newUsernameEntry.grid(row=0, column=1)
        
        self.newPasswordLabel= Label(self.frame3, text='New password:', bg='white', fg='sea green', font=textFont, padx=15)
        self.newPasswordLabel.grid(row=1, column=0)
        self.newPasswordEntry= Entry(self.frame3, bg='white', fg='sea green', font=textFont, width=12, show="*")
        self.newPasswordEntry.grid(row=1, column=1)
        
        # frame with update button and result
        self.frame4 = Frame(self.frameL, bg='white', width=320, height=120)
        self.frame4.pack(side=TOP, fill=BOTH, expand=1)
        self.frame4.pack_propagate(0)
        
        self.updateUserPassButton = Button(self.frame4, text='Update username/password', bg='#deece9', fg='sea green', font=textFont, command=self.updateUserPass, padx=15, height=1)
        self.updateUserPassButton.pack()
        
        self.updateResult = Label(self.frame4, text='Fill in entries to update!', bg='white', fg='sea green', font=textFont, padx=15)
        self.updateResult.pack()
        
        # frame with right side of screen
        self.frameR = Frame(self.win, width=280, height=340)
        self.frameR.pack(side=RIGHT, fill=BOTH, expand=1)
        self.frameR.pack_propagate(0)
        
        # frame with leaderboard title
        self.frame5 = Frame(self.frameR, bg='white', width=280, height=40)
        self.frame5.pack(side=TOP, fill=BOTH, expand=1)
        self.frame5.pack_propagate(0)
        
        self.leaderboardLabel = Label(self.frame5, bg='white', fg='sea green', text='Leaderboard:', font=subtitleFont)
        self.leaderboardLabel.pack()
        
        # frame with leaderboard
        self.frame6 = Frame(self.frameR, bg='white', width=280, height=300)
        self.frame6.pack(side=TOP, fill=BOTH, expand=1)
        self.frame6.pack_propagate(0)
        
        # creates headers for person and CO₂ saved
        self.personHeader = Label(self.frame6, bg='white', fg='sea green', text='  Person', font=headerFont, padx=10)
        self.personHeader.grid(row=0, column=0)
        
        self.co2SavedHeader = Label(self.frame6, bg='white', fg='sea green', text='CO₂ Saved', font=headerFont, padx=10)
        self.co2SavedHeader.grid(row=0, column=1)
        
        self.leaderboardResults = []
        self.determineLeaderboard() # updates leaderboardResults list
        
        self.resultsLabels = []
        for i in range(8): # at most 8 rows shown
            if i < len(self.leaderboardResults): # enough users in leaderboard results to have index i
                self.resultsLabels.append(Label(self.frame6, text=self.leaderboardResults[i][0], font=smallFont, bg='white', fg='sea green', padx=10)) # label with their rank and name
            
                self.resultsLabels.append(Label(self.frame6, text=self.leaderboardResults[i][1], font=smallFont, bg='white', fg='sea green', padx=10)) # label with their amount of CO₂ saved
            
            else: # no more users to display
                self.resultsLabels.append(Label(self.frame6, text="", font=smallFont, bg='white', fg='sea green', padx=10)) # blank label in place of rank and name
            
                self.resultsLabels.append(Label(self.frame6, text="", font=smallFont, bg='white', fg='sea green', padx=10)) # blank label in place of amount of CO₂ saved
            
            # grids results in appropriate row and column
            self.resultsLabels[2*i].grid(row=i+1, column=0)
            self.resultsLabels[2*i+1].grid(row=i+1, column=1)
        
        # adds login, transportation, plants, and purchases as options in navigation menu
        self.navigateMenu.add_command(label="Log out", command=lambda:self.navigateToScreen("Login"))
        self.navigateMenu.add_command(label="Transportation", command=lambda:self.navigateToScreen("Transportation"))
        self.navigateMenu.add_command(label = "Plants", command=lambda:self.navigateToScreen("Plants"))
        self.navigateMenu.add_command(label = "Purchases", command=lambda:self.navigateToScreen("Purchases"))
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.titleFrames = [self.frame1]
        self.titleLabels = [self.titleLabel]
        self.frames = [self.frame2, self.frame3, self.frame4, self.frame5, self.frame6]
        self.labels = [self.nameLabel, self.usernameLabel, self.newUsernameLabel, self.newPasswordLabel, self.updateResult, self.leaderboardLabel, self.personHeader, self.co2SavedHeader]
        self.labels += self.resultsLabels
        self.buttons = [self.updateUserPassButton]
        self.entries = [self.newUsernameEntry, self.newPasswordEntry]
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
    
    # updates username and password based on entries
    def updateUserPass(self):
        newUsername = self.newUsernameEntry.get()
        newPassword = self.newPasswordEntry.get()
        
        if newUsername != "": # must check that username entry is valid
            for user in self.users: # iterates through users
                if user.getUsername() == newUsername and user != self.currentUser: # another user already has this username
                    self.updateResult.configure(text="This username is taken!")
                    return # exit out of function
                
                elif user.getUsername() == newUsername: # current user already has this username
                    self.updateResult.configure(text="This is your current username!")
                    return
                                
        if newUsername != "" and newPassword != "": # both entries are not blank
            # updates username, clears new username entry, displays new username
            self.currentUser.setUsername(newUsername)
            self.newUsernameEntry.delete(0, END)
            self.usernameLabel.configure(text="Username: {}".format(self.currentUser.getUsername()))
        
            # updates password, clears new password entry
            self.currentUser.setPassword(newPassword)
            self.newPasswordEntry.delete(0, END)
            
            self.updateResult.configure(text="Username and password updated!") # updates screen to indicate success
            
            self.saveData() # ensures user_info.txt file is updated
        
        elif newUsername != "" and newPassword == "": # password entry is empty
            # updates username, clears new username entry, displays new username
            self.currentUser.setUsername(newUsername)
            self.newUsernameEntry.delete(0, END)
            self.usernameLabel.configure(text="Username: {}".format(self.currentUser.getUsername()))
            
            self.updateResult.configure(text="Username updated!") # updates screen to indicate success
            
            self.saveData() # ensures user_info.txt file is updated
        
        elif newUsername == "" and newPassword != "": # username entry is empty
            # updates password, clears new password entry
            self.currentUser.setPassword(newPassword)
            self.newPasswordEntry.delete(0, END)
            
            self.updateResult.configure(text="Password updated!") # updates screen to indicate success
            
            self.saveData() # ensures user_info.txt file is updated
        
        else: # both entries are empty
            self.updateResult.configure(text="Entries cannot be empty!")
    
    # updates leaderboardResults with rank of users based on CO₂ saved
    def determineLeaderboard(self):
        # creates list of users with their CO₂ saved and name
        usersList = []
        for user in self.users:
            usersList.append([user.findTotalCO2Saved(), user.getFirstName() + " " + user.getLastName()])
        
        usersList.sort(key=lambda element:element[0], reverse=True) # sorts users based on CO₂ saved in descending order
        
        # updates leaderboardResults list with ranked users and correct formatting
        for i in range(len(usersList)):
            self.leaderboardResults.append(["{}. {}".format(i+1, usersList[i][1]), "{} kg".format(format(usersList[i][0], ".2f"))])

# transportation screen child class for displaying transportation logs
class TransportationScreen(Screen):
        # initializes attributes by setting them equal to the given parameters, and sets up widgets for transportation screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):        
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m) # calls constructor from Screen parent class
        
        # frame with title label
        self.frame1 = Frame(self.win, bg='honeydew', width=800, height=60)
        self.frame1.pack(fill=BOTH, expand=1)
        self.frame1.pack_propagate(0)
        
        self.titleLabel = Label(self.frame1, text='Transportation Tracker', bg='honeydew', fg='green', font=titleFont, pady=15)
        self.titleLabel.pack()
        
        # frame with left side of screen
        self.frameL = Frame(self.win, width=300, height=440)
        self.frameL.pack(side=LEFT, fill=BOTH, expand=1)
        self.frameL.pack_propagate(0)
        
        # frame with transportation entries
        self.frame2 = Frame(self.frameL, bg='white', width=300, height=140)
        self.frame2.pack(side=TOP, fill=BOTH, expand=1)
        self.frame2.pack_propagate(0)
        
        # creates month label and entry
        self.monthLabel = Label(self.frame2, bg='white', fg='sea green', text='Month (1-12):', font=smallFont, padx=3, pady=10)
        self.monthLabel.grid(row=0, column=0)
        self.monthEntry = Entry(self.frame2, bg='white', fg='sea green', font=smallFont, width=4)
        self.monthEntry.grid(row=0, column=1)
        
        # creates day label and entry
        self.dayLabel = Label(self.frame2, bg='white', fg='sea green', text='Day (1-31):', font=smallFont, padx=3, pady=10)
        self.dayLabel.grid(row=0, column=2)
        self.dayEntry = Entry(self.frame2, bg='white', fg='sea green', font=smallFont, width=3)
        self.dayEntry.grid(row=0, column=3)
        
        # creates year label and entry
        self.yearLabel= Label(self.frame2, bg='white', fg='sea green', text='Year:', font=smallFont, padx=3, pady=10)
        self.yearLabel.grid(row=1, column=0)
        self.yearEntry = Entry(self.frame2, bg='white', fg='sea green', font=smallFont, width=4)
        self.yearEntry.grid(row=1, column=1)
        
        # creates distance label and entry
        self.distanceLabel = Label(self.frame2, bg='white', fg='sea green', text='Distance (km):', font=smallFont, padx=3, pady=10)
        self.distanceLabel.grid(row=1, column=2)
        self.distanceEntry = Entry(self.frame2, bg='white', fg='sea green', font=smallFont, width=3)
        self.distanceEntry.grid(row=1, column=3)
        
        # frame with methods of transportation
        self.frame3 = Frame(self.frameL, bg='white', width=300, height=200)
        self.frame3.pack(side=TOP, fill=BOTH, expand=1)
        self.frame3.pack_propagate(0)
        
        # creates label for method of transportation
        self.methodLabel = Label(self.frame3, bg='white', fg='sea green', text='Method of transportation:', font=smallFont, pady=5)
        self.methodLabel.pack()
        
        # creates radio buttons for methods of transportation
        self.r1 = IntVar()
        self.walk = Radiobutton(self.frame3, text="Walk 🚶", variable=self.r1, value=0, font=smallFont, fg='sea green', bg='white', pady=5, activebackground='white', activeforeground='sea green')
        self.walk.pack()
        self.bike = Radiobutton(self.frame3, text="Bike 🚲", variable=self.r1, value=1, font=smallFont, fg='sea green', bg='white', pady=5, activebackground='white', activeforeground='sea green')
        self.bike.pack()
        self.car = Radiobutton(self.frame3, text='Car 🚗', variable=self.r1, value=2, font=smallFont, bg='white', fg='sea green', pady=5, activebackground='white', activeforeground='sea green')
        self.car.pack()
        self.publicTransport = Radiobutton(self.frame3, text='Transit 🚌', variable=self.r1, value=3, font=smallFont, bg='white', fg='sea green', pady=5, activebackground='white', activeforeground='sea green')
        self.publicTransport.pack()
        
        # frame with notes label and entry
        self.frame4 = Frame(self.frameL, bg='white', width=300, height=50)
        self.frame4.pack(side=TOP, fill=BOTH, expand=1)
        self.frame4.pack_propagate(0)
        
        self.notesLabel = Label(self.frame4, text='Notes (optional):', font=smallFont, bg='white', fg='sea green', padx=5, pady=5)
        self.notesLabel.grid(row=0, column=0)
        self.notesEntry = Entry(self.frame4, font=smallFont, bg='white', fg='sea green', width=15)
        self.notesEntry.grid(row=0, column=1)
        
        # frame with submit button
        self.frame5 = Frame(self.frameL, bg='white', width=300, height=50)
        self.frame5.pack(side=TOP, fill=BOTH, expand=1)
        self.frame5.pack_propagate(0)
        
        self.submitButton = Button(self.frame5, text='Submit', font=smallFont, bg='#deece9', fg='sea green', command=self.submit, activebackground='#deece9', activeforeground='sea green')
        self.submitButton.pack()
        
        # frame with right side of screen
        self.frameR = Frame(self.win, width=500, height=440)
        self.frameR.pack(side=RIGHT, fill=BOTH, expand=1)
        self.frameR.pack_propagate(0)

        # frame with transportation statistics
        self.frame6 = Frame(self.frameR, bg='white', width=500, height=60)
        self.frame6.pack(side=TOP, fill=BOTH, expand=1)
        self.frame6.pack_propagate(0)
        
        # creates labels showing user's total CO₂ emissions and total CO₂ saved
        emissions = format(self.currentUser.findTotalCO2Emissions(), ".2f")
        self.totalEmissions = Label(self.frame6, text="Total CO₂ Emissions: {} kg".format(emissions), font=smallFont, bg='white', fg='sea green')
        self.totalEmissions.pack()
        
        saved = format(self.currentUser.findTotalCO2Saved(), ".2f")
        self.totalSaved = Label(self.frame6, text='Total CO₂ Saved: {} kg'.format(saved), font=smallFont, bg='white', fg='sea green')
        self.totalSaved.pack()
        
        # frame with transportation logs
        self.frame7 = Frame(self.frameR, bg='white', width=500, height=380)
        self.frame7.pack(side=TOP, fill=BOTH, expand=1)
        self.frame7.pack_propagate(0)
        
        # creates date, method, distance, CO₂ used, and notes headers
        self.dateHeader = Label(self.frame7, text='Date\t   ', bg='white', fg='sea green', font=headerFont, padx=10)
        self.methodHeader = Label(self.frame7, text='Method   ', bg='white', fg='sea green', font=headerFont)
        self.distanceHeader = Label(self.frame7, text='Distance (km)  ', bg='white', fg='sea green', font=headerFont)
        self.co2Header = Label(self.frame7, text='CO₂ used (kg)   ', bg='white', fg='sea green', font=headerFont)
        self.notesHeader = Label(self.frame7, text='Notes\t', bg='white', fg='sea green', font=headerFont)
        self.dateHeader.grid(row=0, column=0)
        self.methodHeader.grid(row=0, column=1)
        self.distanceHeader.grid(row=0, column=2)
        self.co2Header.grid(row=0, column=3)
        self.notesHeader.grid(row=0, column=4)
        
        self.transportationHistory = []
        for i in range(11): # at most 11 rows of transportation logs shown
            rowTransportation = []
            for j in range(5): # 5 columns of information
                rowTransportation.append(Label(self.frame7, text='', font=smallFont, bg='white', fg='sea green'))
                rowTransportation[j].grid(row=i+1, column=j)
            self.transportationHistory.append(rowTransportation)
        
        self.updateTransportationLogs() # calls function to update transportation history
        
        # adds login, overview, plants, and purchases as options in navigation menu
        self.navigateMenu.add_command(label="Log out", command=lambda:self.navigateToScreen("Login"))
        self.navigateMenu.add_command(label="Overview", command=lambda:self.navigateToScreen("Overview"))
        self.navigateMenu.add_command(label = "Plants", command=lambda:self.navigateToScreen("Plants"))
        self.navigateMenu.add_command(label = "Purchases", command=lambda:self.navigateToScreen("Purchases"))
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.titleFrames = [self.frame1]
        self.titleLabels = [self.titleLabel]
        self.frames = [self.frame2, self.frame3, self.frame4, self.frame5, self.frame6, self.frame7]
        self.labels = [self.monthLabel, self.dayLabel, self.yearLabel, self.distanceLabel, self.methodLabel, self.notesLabel, self.totalEmissions, self.totalSaved, self.dateHeader, self.methodHeader, self.distanceHeader, self.co2Header, self.notesHeader]
        for row in self.transportationHistory:
            self.labels += row
        self.buttons = [self.submitButton]
        self.entries = [self.monthEntry, self.dayEntry, self.yearEntry, self.distanceEntry, self.notesEntry]
        self.radiobuttons = [self.walk, self.bike, self.car, self.publicTransport]
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
        
    # uses information in entries and radio buttons to update the User object and update the transportation history displayed on the screen, or indicate error with entries
    def submit(self):
        # gets info from entries and radio buttons
        month = self.monthEntry.get()
        day = self.dayEntry.get()
        year = self.yearEntry.get()
        distance = self.distanceEntry.get()
        method = ['Walk', 'Bike', 'Car', 'Transit'][self.r1.get()]
        notes = self.notesEntry.get()
        
        # check if entries are all possible
        valid = False
        if month.isdigit() == True and day.isdigit() == True and year.isdigit() == True: # date entries must all be integers
            if int(month)>=1 and int(month)<=12 and int(day)>=1 and int(day)<=31: # date entries must all be in the right range
                try: # distance entry must be a nonnegative float
                    if float(distance) >= 0:
                        valid = True
                except ValueError:
                    pass
        
        if valid == True: # all entries are valid
            self.currentUser.logTransportation(float(distance), month, day, year, method, notes) # updates current user with this log
            
            # clears entries
            self.monthEntry.delete(0, END)
            self.dayEntry.delete(0, END)
            self.yearEntry.delete(0, END)
            self.distanceEntry.delete(0, END)
            self.notesEntry.delete(0, END)
            
            self.updateTransportationLogs() # updates screen to show most current logs
            
            self.saveData() # ensures transportation_logs.txt file is updated
        
        else: # entries are not all valid
            messagebox.showerror('Error', 'Your entries are empty or invalid!')
    
    # updates transportation history on screen to show user's transportation logs
    def updateTransportationLogs(self):
        newList = [] # stores transportation information in right display format
        for log in self.currentUser.getTransportationLog(): # iterates through transportation logs
            newList.append(log)
        
        for row in range(len(newList)-1, -1, -1): # goes from most recently logged to least recent
            if row > len(newList)-12: # can only display most recent 11
                for column in range(len(newList[row])):
                    if column == 3: # CO₂ used at index 3 must be formatted
                        self.transportationHistory[len(newList)-1-row][column].configure(text=format(newList[row][column], ".2f")) # displays each info in the right row and column
                    else:
                        self.transportationHistory[len(newList)-1-row][column].configure(text=newList[row][column])
                        
        emissions = format(self.currentUser.findTotalCO2Emissions(), ".2f")
        self.totalEmissions.configure(text="Total CO₂ Emissions: {} kg".format(emissions))
        saved = format(self.currentUser.findTotalCO2Saved(), ".2f")
        self.totalSaved.configure(text='Total CO₂ Saved: {} kg'.format(saved))
        
# plant screen child class for displaying plants
class PlantScreen(Screen):
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for plant screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m) # calls constructor from screen parent class
        
        # frame with title label
        self.frame1 = Frame(self.win, bg='honeydew', width=600, height=60)
        self.frame1.pack(fill=BOTH, expand=1)
        self.frame1.pack_propagate(0)
        
        self.titleLabel = Label(self.frame1, text='Plant Tracker', bg='honeydew', fg='green', font=titleFont, pady=15)
        self.titleLabel.pack()
        
        # frame with left side of screen
        self.frameL = Frame(self.win, bg='white', width=250, height=340)
        self.frameL.pack(side=LEFT, fill=BOTH, expand=1)
        self.frameL.pack_propagate(0)
        
        # creates subtitle label
        self.subtitleLabel = Label(self.frameL, text="Plants", font=subtitleFont, bg='white', fg='sea green', padx=5)
        self.subtitleLabel.pack()
        
        # creates add plant button
        self.addPlantButton = Button(self.frameL, text='Add new!', font=smallFont, bg='#deece9', fg='sea green', command=self.addPlant, activebackground='#deece9', activeforeground='sea green')
        self.addPlantButton.pack()
        
        if len(self.currentUser.getPlantLog()) > 0: # user has nonzero amount of plants
            self.clickPlantLabel = Label(self.frameL, text='Click the plant to view!', font=textFont, bg='white', fg='sea green', padx=5)
            
        else: # user has no plants
            self.clickPlantLabel = Label(self.frameL, text='You have no plants!', font=textFont, bg='#deece9', fg='sea green', padx=5)
            
        self.clickPlantLabel.pack()
        
        self.plantButtons = []
        
        for i in range(4): # at most 4 buttons shown
            if i < len(self.currentUser.getPlantLog()): # user has enough plants for index i
                plant = self.currentUser.getPlantLog()[i]
                name = plant[0]
                
                # creates button for viewing particular plant
                self.plantButtons.append(Button(self.frameL, text="🍀" + name, font=smallFont, bg='#deece9', fg='sea green', command=lambda n=name:self.openPlant(n), activebackground='#deece9', activeforeground='sea green'))
                self.plantButtons[i].pack(pady=2)
        
        # frame with right side of screen
        self.frameR = Frame(self.win, width=350, height=340)
        self.frameR.pack(side=RIGHT, fill=BOTH, expand=1)
        self.frameR.pack_propagate(0)
        
        # frame with entries and radio buttons
        self.frame2 = Frame(self.frameR, width=350, height=200, bg='white')
        self.frame2.pack(side=TOP, fill=BOTH, expand=1)
        self.frame2.pack_propagate(0)
        
        # creates add log label
        self.addLogLabel = Label(self.frame2, text='Add log:', font=subtitleFont, bg='white', fg='sea green', padx=5)
        self.addLogLabel.grid(row=0, column=0)
        
        # creates month label and entry
        self.monthLabel = Label(self.frame2, text='Month (1-12):', font=textFont, bg='white', fg='sea green')
        self.monthLabel.grid(row=1, column=0)
        self.monthEntry = Entry(self.frame2, font=textFont, bg='white', fg='sea green', width=4)
        self.monthEntry.grid(row=1, column=1)
        
        # creates day label and entry
        self.dayLabel = Label(self.frame2, text='Day (1-31):', font=textFont, bg='white', fg='sea green', padx=10)
        self.dayLabel.grid(row=1, column=2)
        self.dayEntry = Entry(self.frame2, font=textFont, bg='white', fg='sea green', width=2)
        self.dayEntry.grid(row=1, column=3)
        
        # creates year label and entry
        self.yearLabel = Label(self.frame2, text='Year:', font=textFont, bg='white', fg='sea green')
        self.yearLabel.grid(row=2, column=0)
        self.yearEntry = Entry(self.frame2, font=textFont, bg='white', fg='sea green', width=4)
        self.yearEntry.grid(row=2, column=1)
        
        # creates watered label
        self.wateredLabel = Label(self.frame2, text='Watered:', font=textFont, bg='white', fg='sea green')
        self.wateredLabel.grid(row=3, column=0)
        
        # creates radio buttons for indicating if plant was watered
        self.r1 = IntVar()
        self.waterYes = Radiobutton(self.frame2, text="Yes", variable=self.r1, value=0, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.waterYes.grid(row=3, column=1)
        self.waterNo = Radiobutton(self.frame2, text="No", variable=self.r1, value=1, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.waterNo.grid(row=3, column=2)
        
        # creates fertilized label
        self.fertilizedLabel = Label(self.frame2, text='Fertilized:', font=textFont, bg='white', fg='sea green')
        self.fertilizedLabel.grid(row=4, column=0)
        
        # creates radio buttons for indicating if plant was fertilized
        self.r2 = IntVar()
        self.fertilizedYes = Radiobutton(self.frame2, text="Yes", variable=self.r2, value=0, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.fertilizedYes.grid(row=4, column=1)
        self.fertilizedNo = Radiobutton(self.frame2, text="No", variable=self.r2, value=1, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.fertilizedNo.grid(row=4, column=2)
        
        # frame with notes and plant name entries
        self.frame3 = Frame(self.frameR, width=300, height=70, bg='white')
        self.frame3.pack(side=TOP, fill=BOTH, expand=1)
        self.frame3.pack_propagate(0)
        
        self.notesLabel = Label(self.frame3, text='Notes (optional):', font=textFont, bg='white', fg='sea green', padx=5)
        self.notesLabel.grid(row=0, column=0)
        self.notesEntry = Entry(self.frame3, font=textFont, bg='white', fg='sea green', width=18)
        self.notesEntry.grid(row=0, column=1)
        
        self.plantNameLabel = Label(self.frame3, text='Plant name:', font=textFont, bg='white', fg='sea green', padx=5)
        self.plantNameLabel.grid(row=1, column=0)
        self.plantNameEntry = Entry(self.frame3, font=textFont, bg='white', fg='sea green', width=18)
        self.plantNameEntry.grid(row=1, column=1)
        
        # frame with submit button
        self.frame4 = Frame(self.frameR, width=300, height=70, bg='white')
        self.frame4.pack(side=TOP, fill=BOTH, expand=1)
        self.frame4.pack_propagate(0)
        
        self.submitButton = Button(self.frame4, text='Submit', bg='#deece9', fg='sea green', font=textFont, command=self.submit, activebackground='#deece9', activeforeground='sea green')
        self.submitButton.pack()
        
        # adds login, overview, transportation, and purchases as options in navigation menu
        self.navigateMenu.add_command(label="Log out", command=lambda:self.navigateToScreen("Login"))
        self.navigateMenu.add_command(label="Overview", command=lambda:self.navigateToScreen("Overview"))
        self.navigateMenu.add_command(label="Transportation", command=lambda:self.navigateToScreen("Transportation"))
        self.navigateMenu.add_command(label="Purchases", command=lambda:self.navigateToScreen("Purchases"))
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.titleFrames = [self.frame1]
        self.titleLabels = [self.titleLabel]
        self.frames = [self.frameL, self.frame2, self.frame3, self.frame4]
        self.labels = [self.subtitleLabel, self.clickPlantLabel, self.addLogLabel, self.monthLabel, self.dayLabel, self.yearLabel, self.wateredLabel, self.fertilizedLabel, self.notesLabel, self.plantNameLabel]
        self.buttons = [self.addPlantButton, self.submitButton] + self.plantButtons
        self.entries = [self.monthEntry, self.dayEntry, self.yearEntry, self.notesEntry, self.plantNameEntry]
        self.radiobuttons = [self.waterYes, self.waterNo, self.fertilizedYes, self.fertilizedNo]
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
        
    # opens screen displaying specific plant's details
    def openPlant(self, name):
        # closes current screen and opens new one for the desired plant
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = PlantViewerScreen(self.newScreen, "Plant Viewer", 350, 350, 400, 150, self.users, self.currentUser, self.mode, name)
    
    # uses information in entries and radio buttons to update the User object, or indicate error with entries
    def submit(self):
        # gets info from entries and radio buttons
        month = self.monthEntry.get()
        day = self.dayEntry.get()
        year = self.yearEntry.get()
        watered = ['Yes', 'No'][self.r1.get()]
        fertilized = ['Yes', 'No'][self.r2.get()]
        notes = self.notesEntry.get()
        name = self.plantNameEntry.get()
        
        # check if entries are all possible
        valid = False
        if month.isdigit() == True and day.isdigit() == True and year.isdigit() == True and name != '': # date entries must all be integers, name can't be empty
            if int(month) >= 1 and int(month) <= 12 and int(day) >= 1 and int(day) <= 31: # date entries must all be in the right range
                valid = True
        
        if valid == True: # all entries are valid
            # determines if user has such a plant
            foundPlant = False
            for plant in self.currentUser.getPlantLog():
                if plant[0] == name:
                    foundPlant = True
            
            if foundPlant == True: # plant is found in user's plant logs
                self.currentUser.logPlantUpdate(name, month, day, year, watered, fertilized, notes) # updates current user's plant logs
                
                # clears entries
                self.monthEntry.delete(0, END)
                self.dayEntry.delete(0, END)
                self.yearEntry.delete(0, END)
                self.notesEntry.delete(0, END)
                self.plantNameEntry.delete(0, END)
                
                messagebox.showinfo('Success', 'Plant has been successfully updated!')
                
                self.saveData() # ensures plant_logs.txt file is updated
            
            else: # user has no plant with this name
                messagebox.showerror('Error', 'Plant was not found!')
        
        else: # not all entries are valid
            messagebox.showerror('Error', 'Your entries are empty or invalid!')
    
    # asks user for information about their new plant, updates User object with this information
    def addPlant(self):
        if len(self.currentUser.getPlantLog()) > 3: # not enough room for another plant
            messagebox.showwarning('Warning', 'Too many plants to display!')
            return
            
        plantNameInput = simpledialog.askstring("Input", "What is your plant's name?", parent = self.win) # asks user for plant name
        
        # ensures name is not already taken
        validName = False
        while validName == False:
            # checks if user already has a plant with this name
            found = False
            for plant in self.currentUser.getPlantLog():
                if plant[0] == plantNameInput: # name is already taken
                    messagebox.showerror('Error', 'You already have this plant!')
                    found = True
            
            if found == True or plantNameInput == '': # name is taken or empty
                plantNameInput = simpledialog.askstring("Input", "What is your plant's name?", parent = self.win)
            
            elif plantNameInput == None: # user cancelled or closed dialogue box
                return
            
            else: # no issues with name
                validName = True
        
        sunInput = simpledialog.askstring("Input", "How much sun does it need?", parent=self.win) # asks user for sun requirements
        
        # ensures input is not empty
        while sunInput == '':
            sunInput = simpledialog.askstring("Input", "How much sun does it need?", parent=self.win)
                
        if sunInput == None: # user cancelled or closed dialogue box
            return
        
        waterInput = simpledialog.askstring("Input", "How much water does it need?", parent=self.win) # asks user for water requirements
            
        # ensures input is not empty
        while waterInput == '':
            waterInput = simpledialog.askstring("Input", "How much water does it need?", parent=self.win)
                
        if waterInput == None: # user cancelled or closed dialogue box
            return
        
        fertilizerInput = simpledialog.askstring("Input", "How much fertilizer does it need?", parent=self.win) # asks user for fertilizer requirements
            
        # ensures input is not empty
        while fertilizerInput == '':
            fertilizerInput = simpledialog.askstring("Input", "How much fertilizer does it need?", parent=self.win)
                
        if fertilizerInput == None: # user cancelled or closed dialogue box
            return
        
        locationInput = simpledialog.askstring("Input", "Where is it located?", parent=self.win) # asks user for plant location
            
        # ensures input is not empty
        while locationInput == '':
            locationInput = simpledialog.askstring("Input", "Where is it located?", parent=self.win)
                
        if locationInput == None: # user cancelled or closed dialogue box
            return
        
        self.currentUser.addNewPlant(plantNameInput, sunInput, waterInput, fertilizerInput, locationInput) # adds new plant to user's plant logs
        
        # creates button to view new plant
        self.plantButtons.append(Button(self.frameL, text="🍀" + plantNameInput, font=smallFont, bg='#deece9', fg='sea green', command=lambda n=plantNameInput:self.openPlant(n), activebackground='#deece9', activeforeground='sea green'))
        self.plantButtons[-1].pack(pady=2)
        
        self.buttons = [self.addPlantButton, self.submitButton] + self.plantButtons
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
        
        if len(self.currentUser.getPlantLog()) == 1: # screen previously had no plants
            self.clickPlantLabel.configure(text='Click the plant to view!')
        
        self.saveData() # ensures plant_logs.txt file is updated

# plant viewer screen child class for displaying info for particular plants
class PlantViewerScreen(Screen):
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for plant viewer screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m, name):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m) # calls constructor from screen parent class
        
        self.name = name # name of plant
        
        self.win.configure(bg='white') # background is white
        
        # creates title label
        self.titleLabel = Label(self.win, text=name, font=subtitleFont, bg='white', fg='sea green')
        self.titleLabel.pack()
        
        for plant in self.currentUser.getPlantLog(): # iterates through plants
            if plant[0] == name: # identifies desired plant
                # creates sunlight, water, fertilizer, location, last watered, last fertilized, and recent notes labels
                self.sunlightLabel = Label(self.win, text='Sunlight needed: {}'.format(plant[1]), font=textFont, bg='white', fg='sea green')
                self.sunlightLabel.pack()
                
                self.waterLabel = Label(self.win, text='Water needed: {}'.format(plant[2]), font=textFont, bg='white', fg='sea green')
                self.waterLabel.pack()
                
                self.fertilizerLabel = Label(self.win, text='Fertilizer needed: {}'.format(plant[3]), font=textFont, bg='white', fg='sea green')
                self.fertilizerLabel.pack()
                
                self.locationLabel = Label(self.win, text='Location: {}'.format(plant[4]), font=textFont, bg='white', fg='sea green')
                self.locationLabel.pack()
                
                self.lastWateredLabel = Label(self.win, text='Last watered: {}'.format(plant[5]), font=textFont, bg='white', fg='sea green')
                self.lastWateredLabel.pack()
                
                self.lastFertilizedLabel = Label(self.win, text='Last fertilized: {}'.format(plant[6]), font=textFont, bg='white', fg='sea green')
                self.lastFertilizedLabel.pack()
                
                self.recentNotesLabel = Label(self.win, text='Recent notes: {}'.format(plant[7]), font=textFont, bg='white', fg='sea green')
                self.recentNotesLabel.pack()
        
        # creates delete plant button
        self.deletePlantButton = Button(self.win, text='Delete plant', font=textFont, bg='#deece9', fg='sea green', command=self.deletePlant, activebackground='#deece9', activeforeground='sea green')
        self.deletePlantButton.pack()
        
        # adds login, overview, transportation, plants, and purchases as options in navigation menu
        self.navigateMenu.add_command(label = "Log out", command=lambda:self.navigateToScreen("Login"))
        self.navigateMenu.add_command(label = "Overview", command=lambda:self.navigateToScreen("Overview"))
        self.navigateMenu.add_command(label = "Transportation", command=lambda:self.navigateToScreen("Transportation"))
        self.navigateMenu.add_command(label = "Plants", command=lambda:self.navigateToScreen("Plants"))
        self.navigateMenu.add_command(label = "Purchases", command=lambda:self.navigateToScreen("Purchases"))
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.labels = [self.titleLabel, self.sunlightLabel, self.waterLabel, self.fertilizerLabel, self.locationLabel, self.lastWateredLabel, self.lastFertilizedLabel, self.recentNotesLabel]
        self.buttons = [self.deletePlantButton]
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
    
    # asks user to confirm, removes plant from plants log and returns to plant screen
    def deletePlant(self):
        yesNo = messagebox.askyesno('Confirmation', 'Are you sure you want to delete your plant?') # checks if user is certain about deleting plant
        
        if yesNo == True: # user wants to delete plant
            self.currentUser.removePlant(self.name) # removes plant from plant logs
            
            # closes plant viewer screen and returns to plant screen
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = PlantScreen(self.newScreen, "Plants", 600, 400, 400, 150, self.users, self.currentUser, self.mode)
            
            self.saveData() # ensures plant_logs.txt file is updated

# purchase screen child class for displaying purchase logs
class PurchaseScreen(Screen):
    # initializes attributes by setting them equal to the given parameters, and sets up widgets for purchase screen
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m):        
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos, u, current, m) # calls constructor from screen parent class
        
        # frame with title label
        self.frame1 = Frame(self.win, bg='honeydew', width=830, height=60)
        self.frame1.pack(fill=BOTH, expand=1)
        self.frame1.pack_propagate(0)
        
        self.titleLabel = Label(self.frame1, text='Purchase Tracker', bg='honeydew', fg='green', font=titleFont, pady=15)
        self.titleLabel.pack()
        
        # frame with left side of screen
        self.frameL = Frame(self.win, width=330, height=440)
        self.frameL.pack(side=LEFT, fill=BOTH, expand=1)
        self.frameL.pack_propagate(0)
        
        # frame with item label and entry
        self.frame2 = Frame(self.frameL, bg='white', width=330, height=40)
        self.frame2.pack(side=TOP, fill=BOTH, expand=1)
        self.frame2.pack_propagate(0)
        
        self.itemLabel = Label(self.frame2, text='Item:', font=textFont, bg='white', fg='sea green', padx=15)
        self.itemLabel.pack(side=LEFT)
        self.itemEntry = Entry(self.frame2, font=textFont, bg='white', fg='sea green')
        self.itemEntry.pack(side=LEFT)
        
        # frame with date entries
        self.frame3 = Frame(self.frameL, bg='white', width=330, height=100)
        self.frame3.pack(side=TOP, fill=BOTH, expand=1)
        self.frame3.pack_propagate(0)
        
        # creates month label and entry
        self.monthLabel = Label(self.frame3, text='Month (1-12):', font=textFont, bg='white', fg='sea green', padx=5)
        self.monthLabel.grid(row=0, column=0)
        self.monthEntry = Entry(self.frame3, font=textFont, bg='white', fg='sea green', width=4)
        self.monthEntry.grid(row=0, column=1)
        
        # creates day label and entry
        self.dayLabel = Label(self.frame3, text='Day (1-31):', font=textFont, bg='white', fg='sea green', padx=5)
        self.dayLabel.grid(row=0, column=2)
        self.dayEntry = Entry(self.frame3, font=textFont, bg='white', fg='sea green', width=2)
        self.dayEntry.grid(row=0, column=3)
        
        # creates year label and entry
        self.yearLabel = Label(self.frame3, text='Year:', font=textFont, bg='white', fg='sea green')
        self.yearLabel.grid(row=1, column=0)
        self.yearEntry = Entry(self.frame3, font=textFont, bg='white', fg='sea green', width=4)
        self.yearEntry.grid(row=1, column=1)
        
        # frame with source buttons
        self.frame4 = Frame(self.frameL, bg='white', width=330, height=200)
        self.frame4.pack(side=TOP, fill=BOTH, expand=1)
        self.frame4.pack_propagate(0)
        
        # creates source label
        self.sourceLabel = Label(self.frame4, text="Source:", bg='white', fg='sea green', font=textFont, padx=5)
        self.sourceLabel.pack()
        
        # creates radio buttons for source of purchase
        self.r1 = IntVar()
        self.secondhand = Radiobutton(self.frame4, text="Secondhand ♻️", variable=self.r1, value=0, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.local = Radiobutton(self.frame4, text="Local 🛒", variable=self.r1, value=1, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.sustainableBrand = Radiobutton(self.frame4, text='Sustainable brand 🌿', variable=self.r1, value=2, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.mainstreamBrand = Radiobutton(self.frame4, text='Mainstream brand 💰', variable=self.r1, value=3, font=textFont, bg='white', fg='sea green', activebackground='white', activeforeground='sea green')
        self.secondhand.pack()
        self.local.pack()
        self.sustainableBrand.pack()
        self.mainstreamBrand.pack()
        
        # frame with notes label/entry
        self.frame5 = Frame(self.frameL, bg='white', width=330, height=50)
        self.frame5.pack(side=TOP, fill=BOTH, expand=1)
        self.frame5.pack_propagate(0)
        
        self.notesLabel = Label(self.frame5, text='Notes (optional):', bg='white', fg='sea green', font=textFont, padx=15, pady=15)
        self.notesLabel.pack(side=LEFT)
        
        self.notesEntry = Entry(self.frame5, bg='white', fg='sea green', font=textFont, width=15)
        self.notesEntry.pack(side=LEFT)
        
        # frame with submit button
        self.frame6 = Frame(self.frameL, bg='white', width=330, height=50)
        self.frame6.pack(side=TOP, fill=BOTH, expand=1)
        self.frame6.pack_propagate(0)
        
        self.submitButton = Button(self.frame6, text='Submit', bg='#deece9', fg='sea green', font=textFont, padx=5, command=self.submit, activebackground='#deece9', activeforeground='sea green')
        self.submitButton.pack()
        
        # frame with right side of screen
        self.frameR = Frame(self.win, width=500, height=440)
        self.frameR.pack(side=RIGHT, fill=BOTH, expand=1)
        self.frameR.pack_propagate(0)
        
        # frame with sustainable purchases label
        self.frame7 = Frame(self.frameR, bg='white', width=500, height=30)
        self.frame7.pack(side=TOP, fill=BOTH, expand=1)
        self.frame7.pack_propagate(0)
        
        self.sustainablePurchasesLabel = Label(self.frame7, text='Sustainable purchases: {}'.format(self.currentUser.findTotalSustainablePurchases()), bg='white', fg='sea green', font=textFont)
        self.sustainablePurchasesLabel.pack()
        
        # frame with purchase history
        self.frame8 = Frame(self.frameR, bg='white', width=500, height=410)
        self.frame8.pack(side=TOP, fill=BOTH, expand=1)
        self.frame8.pack_propagate(0)
        
        # creates date, item, source, and notes headers
        self.dateHeader = Label(self.frame8, bg='white', fg='sea green', text='  Date\t   ', font=headerFont)
        self.dateHeader.grid(row=0, column=0)
        self.itemHeader = Label(self.frame8, bg='white', fg='sea green', text='Item\t  ', font=headerFont)
        self.itemHeader.grid(row=0, column=1)
        self.sourceHeader = Label(self.frame8, bg='white', fg='sea green', text='Source\t\t  ', font=headerFont)
        self.sourceHeader.grid(row=0, column=2)
        self.notesHeader = Label(self.frame8, bg='white', fg='sea green', text='Notes', font=headerFont)
        self.notesHeader.grid(row=0, column=3)
        
        self.purchaseHistory = []
        for i in range(12): # at most 12 rows of purchases shown
            rowPurchase = []
            for j in range(4): # 4 columns of information
                rowPurchase.append(Label(self.frame8, text='', font=smallFont, bg='white', fg='sea green'))
                rowPurchase[j].grid(row=i+1, column=j)
            self.purchaseHistory.append(rowPurchase)
        
        self.updatePurchaseLogs() # calls function to update purchase history
        
        # adds login, overview, transportation, and plants as options in navigation menu
        self.navigateMenu.add_command(label="Log out", command=lambda:self.navigateToScreen("Login"))
        self.navigateMenu.add_command(label="Overview", command=lambda:self.navigateToScreen("Overview"))
        self.navigateMenu.add_command(label="Transportation", command=lambda:self.navigateToScreen("Transportation"))
        self.navigateMenu.add_command(label="Plants", command=lambda:self.navigateToScreen("Plants"))
        
        # creates lists of different widget types, to be configured when changing to dark/light mode
        self.titleFrames = [self.frame1]
        self.titleLabels = [self.titleLabel]
        self.frames = [self.frame2, self.frame3, self.frame4, self.frame5, self.frame6, self.frame7, self.frame8]
        self.labels = [self.itemLabel, self.monthLabel, self.dayLabel, self.yearLabel, self.sourceLabel, self.notesLabel, self.sustainablePurchasesLabel, self.dateHeader, self.itemHeader, self.sourceHeader, self.notesHeader]
        for row in self.purchaseHistory:
            self.labels += row
        self.buttons = [self.submitButton]
        self.entries = [self.itemEntry, self.monthEntry, self.dayEntry, self.yearEntry, self.notesEntry]
        self.radiobuttons = [self.secondhand, self.local, self.sustainableBrand, self.mainstreamBrand]
        
        # ensures the theme (light vs. dark mode) is correct
        if self.mode  == 'light':
            self.lightMode()
        else:
            self.darkMode()
    
    # uses information in entry boxes and radio buttons to update the User object, and updates the purchase history displayed on the screen
    def submit(self):
        # gets info from entries and radio buttons
        item = self.itemEntry.get()
        month = self.monthEntry.get()
        day = self.dayEntry.get()
        year = self.yearEntry.get()
        source = ['Secondhand', 'Local', 'Sustainable brand', 'Mainstream brand'][self.r1.get()]
        notes=self.notesEntry.get()
        
        # purchase is valid
        valid = False
        if item != "" and month.isdigit() == True and day.isdigit() == True and year.isdigit() == True: # date entries must all be integers
            if int(month) >= 1 and int(month) <= 12 and int(day) >= 1 and int(day) <= 31: # date entries must all be in the right range
                valid = True
                
                self.currentUser.logPurchase(month, day, year, item, source, notes) # updates purchase logs with newest purchase
                self.updatePurchaseLogs() # updates screen to display purchase logs
                
                # clears entries
                self.itemEntry.delete(0, END)
                self.monthEntry.delete(0, END)
                self.dayEntry.delete(0, END)
                self.yearEntry.delete(0, END)
                self.notesEntry.delete(0, END)
                
                self.saveData() # ensures purchase_logs.txt file is updated
        
        if valid == False: # entries are not all valid
            messagebox.showerror('Error', 'Your entries are empty or invalid!')
    
    # updates purchase history on screen to show user's purchase logs
    def updatePurchaseLogs(self):
        newList = [] # stores purchase information in right display format
        for log in self.currentUser.getPurchaseLog(): # iterates through purchase logs
            newList.append(log)
        
        for row in range(len(newList)-1, -1, -1): # goes from most recently logged to least recent
            if row > len(newList)-13: # can only display most recent 12
                for column in range(len(newList[row])):
                    self.purchaseHistory[len(newList)-1-row][column].configure(text=newList[row][column]) # displays each info in the right row and column
        
        self.sustainablePurchasesLabel.configure(text='Sustainable purchases: {}'.format(self.currentUser.findTotalSustainablePurchases())) # updates screen to display new number of sustainable purchases

# reads files with user info, transportation logs, plant logs, and purchase logs to create list of User objects
def readFileData(): # update the User objects based on the files
    # opens, reads, and closes user info file
    userInfoReader = open('user_info.txt')
    userInfo = userInfoReader.readlines()
    userInfoReader.close()
    
    # opens, reads, and closes transportation logs file 
    transportationLogReader = open('transportation_logs.txt')
    transportationLogs = transportationLogReader.readlines()
    transportationLogReader.close()
    
    # opens, reads, and closes plant logs file
    plantLogReader = open('plant_logs.txt')
    plantLogs = plantLogReader.readlines()
    plantLogReader.close()
    
    # opens, reads, and closes purchase logs  file
    purchaseLogReader = open('purchase_logs.txt')
    purchaseLogs = purchaseLogReader.readlines()
    purchaseLogReader.close()    
    
    lists = [userInfo, transportationLogs, plantLogs, purchaseLogs]
    
    # removes '\n' from the end of each line in each list
    for data in lists:
        for i in range(0, len(data)): # iterates through each line of information from this file
            if '\n' in data[i]:
                # removes '\n' from end of line
                check = data[i]
                data[i] = check[0:len(data[i])-1]
    
    # splits each line in each list using tabs
    for i in range(4):
        temp = []
        for j in range(0, len(lists[i])):
            temp.append(lists[i][j].split('\t'))
            
        lists[i] = temp # replaces line with list of individual items
    [userInfo, transportationLogs, plantLogs, purchaseLogs] = lists # updates original lists
    
    users = []
    for user in userInfo: # iterates through users
        # lists of user's transportation, plants, and purchases logs
        tempTransportation = []
        tempPlants = []
        tempPurchases = []
        
        for log in transportationLogs:
            if user[0] == log[0]: # identifies log belonging to this user
                tempTransportation.append([log[1], log[2], float(log[3]), float(log[4]), log[5]])
        
        for log in plantLogs:
            if user[0] == log[0]: # identifies log belonging to this user
                tempPlants.append(log[1:])
        
        for log in purchaseLogs:
            if user[0] == log[0]: # identifies log belonging to this user
                tempPurchases.append(log[1:])
        
        # adds User object for this user to list of users
        tempUser = User(user[0], user[1], user[2], user[3], tempTransportation, tempPlants, tempPurchases)
        users.append(tempUser)
        
    return users

# creates window, list of users and login screen
window = Tk()
users = readFileData()
screen = LoginScreen(window, "Login", 650, 400, 400, 150, users, None, 'light')
window.mainloop()