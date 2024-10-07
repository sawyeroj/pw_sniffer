from text_processor import PasswordGuesser, UsernameGuesser
from user_pw_DB import UserPasswordDB as db
import pandas as pd

def testOpenFile():
    """
    Test openFile()
    """
    pw = PasswordGuesser("sample.txt")
    assert(pw.openFile("sample.txt") == "hi, this is a test")
    assert(pw.openFile("log.txt") != "hi, this is a test")

def testFindPasswords():
    """
    Test findPasswords()
    Specifically testing the regular expressions and whether or not the right
    password formats get caught or not.
    """
    passwords = set(["!SampleText312#", "ThisWillThough123%", "!SamplePassword09*&"])
    pw = PasswordGuesser("passwords.txt")
    assert(pw.findPasswords() == passwords)

def testCountOccurrences():
    """
    Testing if the correct number of occurrences is counted in countOccurrences().
    """
    pw = PasswordGuesser("passwords2.txt")
    passwords = {"*%^Shortstop123!":4, "!SamplePassword09*":3, "OLONGOFAPASsWoRD12!":2}
    assert(pw.countOccurences() == passwords)

def testGetUsernames():
    """
    Test getUsernames() in UsernameGuesser().
    """
    pw = PasswordGuesser("unpws.txt")
    un = UsernameGuesser(pw.occurrences,pw.text)

    usernames1 = tuple(["testingemail101@gmail.com"])
    usernames2 = tuple(["sawyerojones10@gmail.com","sawyerLjones50@gmail.com"])

    #usernames1 gets ignored because less than 2 instances gets scrapped
    test = {"!$#2Pa33c0de123":usernames2}
    assert(un.getUsernames() == test)

#Can't test tp_ui.py since it's only a main method, not a class

def testDB():
    """
    Test UserPasswordDB class. Contingent on a csv containing columns: Password, Count, Usernames
    """
    pw = PasswordGuesser("passwords2.txt")
    un = UsernameGuesser(pw.occurrences, pw.text)

    df = pd.DataFrame()
    df["Password"] = pw.occurrences.keys()
    df["Count"] = pw.occurrences.values()
    df["Possible Usernames"] = un.usernames.values()
    df.index = df.index + 1
    df.to_csv('passwords2.csv', sep='\t')

    un_pw_db = db('passwords2.csv')
    
    compare1 = "Passwords with a count above the net average:|id| password: count - usernames |1| '*%^Shortstop123!': 4 - ('rd09*steve55@gmail.com', 'p123!steve55@gmail.com', 'p123!steve55@gmail.com', 'p123!steve55@gmail.com')"
    compare1 = compare1.replace(" ", "")

    #Had to remove \n (literal) and \n (newline)
    answer1 = (un_pw_db.aboveAvg())
    answer1 = answer1.replace(" ", "")
    answer1 = answer1.replace(r"\n", "")
    answer1 = answer1.replace("\n", "")
    assert(answer1 == compare1)

    answer2 = (un_pw_db.nEntries(1))
    answer2 = answer2.replace(" ", "")
    answer2 = answer2.replace(r"\n", "")
    answer2 = answer2.replace("\n", "")

    compare2 = "Top 1 most used passwords and their possible usernames:|id| password: count - usernames|1| '*%^Shortstop123!': 4 - ('rd09*\n\nsteve55@gmail.com', 'p123!\n\nsteve55@gmail.com', 'p123!\n\nsteve55@gmail.com', 'p123!\n\nsteve55@gmail.com')"
    compare2 = compare2.replace(" ", "")
    compare2 = compare2.replace(r"\n", "")
    compare2 = compare2.replace("\n", "")
    assert(compare2 == answer2)

    answer3 = (un_pw_db.selPassword("'*%^Shortstop123!'"))
    answer3 = answer3.replace("\n","")
    compare3 = "Number of occurrences for '*%^Shortstop123!': 4"
    assert(answer3 == compare3)

def main():
    testOpenFile()
    testFindPasswords()
    testCountOccurrences()
    testGetUsernames()
    testDB()

main()
