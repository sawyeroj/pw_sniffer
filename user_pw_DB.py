from argparse import ArgumentParser
import sqlite3

class UserPasswordDB:
    """
    Creates database with passwords and their counts. 

    Attributes:
    conn -> (sqlite3 connection) connect to in-memory database
    read -> (str) path to file. Calls function's read()
    """

    def __init__(self, path):
        self.conn = sqlite3.connect(":memory:")
        self.read(path)
    
    def __del__(self):
        """
        Closes the database. Overrides the built-in del method
        """

        try:
            self.conn.close()
        except:
            print("fail")
            pass
    
    def read(self, path):

        cur = self.conn.cursor()

        try:
            cur.execute('''CREATE TABLE user_passwords 
                        (id integer,password text,count integer,usernames text)''')
        except:
            pass
    
        with open(path, 'r') as file:
            file.readline()
            lines = file.readlines()
            

        for i in range(len(lines)):
            lines[i] = lines[i].split('\t')
        
        ins = (
            '''
            INSERT INTO user_passwords 
            VALUES (?,?,?,?)
            '''
        )

        cur.executemany(ins, lines)

        self.conn.commit()

    def nEntries(self, n):
        """
        Selects top n most used passwords.

        Arguments:
        n -> (int) number of entries to return

        Returns:
        returnStr -> (str) string representation of top username/passwords combinations
        """
        cur = self.conn.cursor()

        select = (
            f'''
            SELECT *
            FROM user_passwords
            WHERE id <= {n}
            '''
        )

        result = cur.execute(select).fetchall()

        returnStr = ""
        if (n > len(result)):
            returnStr += ("\nError in (-n). Inputted request for number of rows exceeds length of the result set.")
        
        elif (n < 1):
            returnStr += ("\nError in (-n). Inputted value must be a positive integer.")
        
        else:    
            returnStr += (f"\nTop {n} most used passwords and their possible usernames:\n")
            returnStr += ("|id| password: count - usernames\n")
            
            for id, password, count, usernames in result:
                returnStr += (f"\n|{id}| '{password}': {count} - {usernames}\n")
    
        return returnStr

    def aboveAvg(self):
        """
        Selects all from passwords with counts above the average number of counts.

        Arguments:
        None

        Returns:
        returnStr -> (str) string representation of all username/password combinations
        with counts above the net average count
        """
        cur = self.conn.cursor()

        returnStr = ""
        returnStr += ("\nPasswords with a count above the net average:\n")
        returnStr += ("\n|id| password: count - usernames\n")

        select = (
            '''
            SELECT *
            FROM user_passwords
            WHERE count > 
                (
                SELECT AVG(count)
                FROM user_passwords
                )
            '''
        )

        result = cur.execute(select).fetchall()
        for id, password, count, usernames in result:
            returnStr += (f"\n|{id}| '{password}': {count} - {usernames}")
    
        return returnStr

    def selPassword(self, phrase):
        """
        Returns the count of a specific inputted password in the database.

        Arguments:
        phrase -> (str) string surrounded by ''.

        Returns:
        (str) username/password combination for selected password
        """
        cur = self.conn.cursor()

        select = (
            f'''
            SELECT count
            FROM user_passwords
            WHERE password = {phrase}
            '''
        )

        result = cur.execute(select).fetchall()
        
        if (len(result) > 0):
            return(f"\nNumber of occurrences for {phrase}: {result[0][0]}")
        else:
            return(f"\nError in (-s). Inputted password {phrase} does not exist.\n")