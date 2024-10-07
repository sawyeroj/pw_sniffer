import re

class PasswordGuesser:
    """
    Uses regular expressions to find password-like phrases from a text file.
    Creates map of password-like phrases to their respective number of occurences within
    the file. Cleans the resulting dataset to return only significant candidates for
    passwords. Uses pandas for certain statistical tests.

    Attributes:
    phrases -> (set) set of phrases that regex returns as matches.
        Note: python re returns a list of Match objects.
    occurrences -> (dict) ordered map of signficant phrases to their count within the file
    """

    def __init__(self, path):
        
        self.text = self.openFile(path)
        self.occurrences = self.countOccurences()
    
    def openFile(self, path):
        """
        Opens and reads a text file into a string.

        Arguments:
        path -> (str) path to text file

        Returns:
        text -> (str) text file consisting of the entire document in one string
        """

        with open(path, "r") as file:
            text = file.read()
        
        return text

    def findPasswords(self):

        """
        Uses regular expressions to find password-like objects. Must use many regular
        expressions to cover a multitude of password formats. Can be edited in the future
        to include more password formats. Excludes certain characters that are too common.
        (@,.). @ is used for emails, commas and periods are too prevalent when typing.
        Also parentheses due to how common they are in normal use.
        Password Guidelines:
        -Must have a capital letter
        -Must have a lowercase letter
        -Must have a symbol (not @,.())
        -Must have a number
        -Maximum 24 characters, minimum 8 characters. 6-16 letters/numbers with
         numbers/symbols in either the front or back.

        Returns:
        passwordSet -> (set) set of all password-like phrases within the text file
        """

        #optional symbols/numbers - required 6-16 letters/numbers - required symbols/numbers
        p1 = re.findall(r'[!_#$%^&*+<>;:-=+0-9]*[a-zA-z0-9]{6,16}[!_#$%^&*+<>;:-=+0-9]+', self.text)
        
        #required symbols/numbers - required 6-16 letters/numbers - optional symbols/numbers
        p2 = re.findall(r'[!_#$%^&*+<>;:-=+0-9]+[a-zA-z0-9]{6,16}[!_#$%^&*+<>;:-=+0-9]*', self.text)

        passwordSet = set(p1)
        passwordSet.update(p2)

        #because I didn't want to try and use look-aheads/look-behinds
        #checks to make sure that these exist within the pw object, removes otherwise
        cleanedSet = set()
        for pw in passwordSet:
            check1 = bool(re.search('[A-Z]', pw))
            check2 = bool(re.search('[a-z]', pw))
            check3 = bool(re.search('[0-9]', pw))
            check4 = bool(re.search('[!_#$%^&*+<>;:-=+]', pw))
            check5 = (len(pw) >= 8) and (len(pw) <= 24)

            if (check1 and check2 and check3 and check4 and check5):
                cleanedSet.add(pw)

        return cleanedSet

    def countOccurences(self):
        """
        Parses the results of the findPasswords() method to count how many occurrences of
        those passwords are in the given text file. Returns a dictionary with those mappings.

        Returns:
        occurrences -> (dict) sorted map based on count of password-like terms in set of phrases.
        """

        phrases = self.findPasswords()
        text = self.text
        
        counts = dict()
        for phrase in phrases:
            stringCount = text.count(phrase)
            counts[phrase] = stringCount
        
        #map of all password-like terms. lambda expression sorts by values instead of keys in descending order.
        occurrences = dict(sorted(counts.items(), key=lambda x : x[1], reverse=True))

        #remove extraneous passwords
        cleanOccurrences = dict()
        for key, value in occurrences.items():
            if value > 1:
                cleanOccurrences[key] = value

        return cleanOccurrences
    
class UsernameGuesser:
    """
    Takes dictionary of passwords from PasswordGuesser and finds associated Usernames.
    The possible usernames is very general. The end user may have to infer as to what
    may be a username within the tuple of presented usernames. Cannot create an object
    of type UsernameGuesser without a dictionary of passwords and a text file.

    Attributes:
    passwords: (list)
    """

    def __init__(self, passwords, text):
        self.passwords = passwords
        self.text = text
        self.usernames = self.getUsernames()
    
    def getUsernames(self):
        """
        Takes no arguments. Uses current object's passwords and text attributes to
        parse passwords from PasswordGuesser object. Creates a map where the key is
        the password, and the value is a tuple of usernames. Usernames are simply
        the 24 preceding characters. Finds start index of every instance of a given password,
        amends a list of the preceding 24 characters. Does this for every instance of every password.
        Returns a dictionary

        Arguments:
        None

        Returns:
        usernameDict -> (dict) key - password, value - tuple of potential passwords
        """
        usernameDict = dict() 
        indexList = list()
        usernames = list()

        #bad time complexity, probably could have done this better
        for pw in self.passwords:
            indexList.clear()
            usernames.clear()

            #found that re.escape was the only way to make characters like ?,+,$ work
            for phrase in re.finditer(re.escape(pw), self.text):
                indexList.append(phrase.start())
            
            for index in indexList:
                try:
                    usernames.append(self.text[index-24:index])
                except:
                    continue
            
            #For some reason, this was the only way to get it to work...
            #Maybe because tuples immutable?
            usernameDict[pw] = tuple(usernames)
        
        return usernameDict
        