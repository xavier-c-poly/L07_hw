from menu import Menu

def main() -> None:
    mainMenu: Menu = Menu()
    choice: str = ""
    print('-' * 80, '\n')

    while choice != "4":
        mainMenu.addOption("Check available memory")
        mainMenu.addOption("View network connections")
        mainMenu.addOption("Display free ram and swap")
        mainMenu.addOption("Quit")

        choice: int = mainMenu.getInput()
        mainMenu.run_bash_cmd(choice)

main()