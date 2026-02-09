import os

"""
A menu that is displayed in the terminal window
"""
class Menu:
    """
    Constructs a menu with no options.
    """
    def __init__(self) -> None:
        self._options: list = []

    """
    Adds an option to the end of this menu.
    @param option the option to add
    """
    def addOption(self, option: str) -> None:
        self._options.append(option)

    """
    Displays the menu, with options numbered starting with 1, and prompts
    the user for input. Repeats until a valid input is supplied.
    @return the number that the user supplied
    """
    def getInput(self) -> str:
        for i in range(self._options):
            print(f"{i + 1} {self._options[i]}")

        choice = ""

        while choice not in [1, 2, 3, 4]:
            choice = input()
            if choice.lower() == "q": choice = 4
            else: choice = int(choice)

            if choice > 0 and choice <= len(self._options):
                return choice
            else:
                print(f"Your Input: {choice}")
                print(f"Please enter a valid choice from the menu.\n")

    def run_bash_cmd(some_choice: int):
        print('-' * 80, '\n')  # Prints a 80 length horizontal line separator
        print('You entered #', some_choice)  # Shows user what they entered
        
        # Goes through each possible case that the user should have entered
        match some_choice:
            case 1:
                print('The available memory is ')
                os.system('free -tmh')
            case 2:
                print('The current network connections include: ')
                os.system('netstat -an | grep -i Estab | cut -d \':\' -f 2,3 | gawk \'{print $2}\' | grep [0-9] | uniq')
            case 3:
                print('Available file space is: ')
                os.system('df -h | grep \"Filesystem\|root\"')
