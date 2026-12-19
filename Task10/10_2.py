import random
import tkinter as tk


CHOICES = ("Papier", "Kamień", "Nożyce")
WINNING_PAIRS = {
    ("Papier", "Kamień"),
    ("Kamień", "Nożyce"),
    ("Nożyce", "Papier"),
}


class RockPaperScissorsApp(tk.Frame):
    def __init__(self, master=None, title="Papier-Kamień-Nożyce"):
        super().__init__(master)
        self.master = master
        self.master.title(title)
        self.master.resizable(False, False)

        self.user_score = 0
        self.computer_score = 0
        self.draws = 0

        self.grid(padx=15, pady=15)
        self.create_widgets()

    def create_widgets(self):
        self.info_label = tk.Label(
            self,
            text="Wybierz ruch:",
            font=("Arial", 12, "bold"),
        )
        self.info_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))

        for col, choice in enumerate(CHOICES):
            button = tk.Button(
                self,
                text=choice,
                width=12,
                height=2,
                font=("Arial", 10),
                command=lambda c=choice: self.play(c),
            )
            button.grid(row=1, column=col, padx=5, pady=5)

        self.result_label = tk.Label(
            self,
            text="Twój wybór: -\nWybór komputera: -\nWynik: -",
            font=("Arial", 11),
            justify=tk.CENTER,
            width=36,
            height=4,
            relief=tk.GROOVE,
            borderwidth=2,
        )
        self.result_label.grid(row=2, column=0, columnspan=3, pady=10, sticky=tk.EW)

        self.score_label = tk.Label(
            self,
            text=self._format_score(),
            font=("Arial", 10),
        )
        self.score_label.grid(row=3, column=0, columnspan=3, pady=(0, 10))

        self.reset_button = tk.Button(
            self,
            text="Resetuj wynik",
            command=self.reset_game,
        )
        self.reset_button.grid(row=4, column=0, columnspan=3)

    def play(self, user_choice):
        computer_choice = random.choice(CHOICES)

        if user_choice == computer_choice:
            result = "Remis!"
            self.draws += 1
        elif (user_choice, computer_choice) in WINNING_PAIRS:
            result = "Wygrałeś!"
            self.user_score += 1
        else:
            result = "Przegrałeś!"
            self.computer_score += 1

        self.result_label.config(
            text=(
                f"Twój wybór: {user_choice}\n"
                f"Wybór komputera: {computer_choice}\n"
                f"Wynik: {result}"
            )
        )
        self.score_label.config(text=self._format_score())

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.draws = 0
        self.result_label.config(
            text="Twój wybór: -\nWybór komputera: -\nWynik: -"
        )
        self.score_label.config(text=self._format_score())

    def _format_score(self):
        return (
            f"Gracz: {self.user_score}  |  "
            f"Komputer: {self.computer_score}  |  "
            f"Remisy: {self.draws}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)
    root.mainloop()
