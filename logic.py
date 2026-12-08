from PyQt6.QtWidgets import *
from gui import Ui_MainWindow
import csv


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        '''
        Logic class to handle the voting application logic. Sets up the UI and connects the save button to the save_vote method.
        :return: None
        '''
        super().__init__()
        self.setupUi(self)
        self.SaveButton.clicked.connect(self.save_vote)

    def save_vote(self) -> None:
        '''
        Method to save the vote. Validates the voter ID, checks if the voter has already voted, and saves the vote to a CSV file.
        :return: None
        '''
        voter_id = self.IDInput.text().strip()
        try:
            int(voter_id)
            if len(voter_id) != 5:
                self.TextLabel.setText("ID must be 5 digits.")
                self.TextLabel.setStyleSheet("color: red;")
                return
        except:
            self.TextLabel.setText("Enter a valid 5 digit ID.")
            self.TextLabel.setStyleSheet("color: red;")
            return
        found = False
        with open ("saved_votes.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == voter_id:
                    found = True
                    break

        if found:
            self.TextLabel.setText("You have already voted.")
            self.TextLabel.setStyleSheet("color: red;")
            return
        if self.JaneButton.isChecked():
            vote = "Jane"
        elif self.JohnButton.isChecked():
            vote = "John"
        else:
            self.TextLabel.setText("Please select a candidate.")
            self.TextLabel.setStyleSheet("color: red;")
            return

        with open("saved_votes.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([voter_id, vote])

        self.TextLabel.setText("Vote saved successfully.")
        self.TextLabel.setStyleSheet("color: green;")
        self.IDInput.clear()
        self.JaneButton.setAutoExclusive(False)
        self.JohnButton.setAutoExclusive(False)
        self.JaneButton.setChecked(False)
        self.JohnButton.setChecked(False)
        self.JaneButton.setAutoExclusive(True)
        self.JohnButton.setAutoExclusive(True)
                