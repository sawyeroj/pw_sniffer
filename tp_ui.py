from argparse import ArgumentParser
import sys
import csv
from distutils.util import strtobool
import pandas as pd

from user_pw_DB import UserPasswordDB as db
from text_processor import PasswordGuesser, UsernameGuesser

def main(path, n=None, a=False, s=None):
    """
    Creates instance of PasswordGuesser and UsernameGuesser and processes information
    into pandas Dataframe. Displays Dataframe by default.
    Enters the results into a sqlite3 database for optional arguments. 
    Note: UsernameGuesser cannot run independently. It only finds usernames based
    off of the location of passwords in the text file.
    """

    pw = PasswordGuesser(path)
    un = UsernameGuesser(pw.occurrences, pw.text)

    df = pd.DataFrame()
    df["Password"] = pw.occurrences.keys()
    df["Count"] = pw.occurrences.values()
    df["Possible Usernames"] = un.usernames.values()
    df.index = df.index + 1

    df2 = df.sort_values(by=['Count','Password','Possible Usernames'],
                         ascending=[False,True,True])

    print(f"\nUsername/Password Dataframe:\n\n{df2}\n")

    df2.to_csv('unpw.csv', sep='\t')
    passwordDB = db('unpw.csv')

    #Optional command line args.
    if n:
        print(db.nEntries(passwordDB, n))
    if a:
        print(db.aboveAvg(passwordDB))
    if s:
        try:
            print(db.selPassword(passwordDB, s))
        except:
            print("Error in (-s). You may have forgot to add single quotations ''")

def parse_args(arglist):
    """
    Parse command-line arguments.
    
    Required arguments:  
    path -> (str) path to text file

    Optional arguments:
    num_entries -> (int) number entries to return, default=ALL
    above_average -> (strtobool) True: returns entries above the average count, default=False
    select -> (str) string password to select from database, default=None
    dataframe -> (pd) pandas dataframe representation of data, default=False
    """

    parser = ArgumentParser()

    parser.add_argument("path", help="string path to text file")
    parser.add_argument("-n", "--num_entries", type=int, default=None,
                        help="(int) number of returned values from database. entering 0 will return ALL.")
    parser.add_argument("-a", "--above_average", type=strtobool, default=False,
                        help="(strtobool) return all passwords with counts above the total average.")
    parser.add_argument("-s", "--select", type=str, default=None,
                        help="(str) select a password to search from database.")

    args = parser.parse_args(arglist)

    return args

if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.path, n=args.num_entries, a=args.above_average, 
         s=args.select)