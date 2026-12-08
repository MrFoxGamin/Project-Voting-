from logic import *

def main() -> None:
    '''
    Main function to run the application.
    :return: None
    '''
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == "__main__":
    main()