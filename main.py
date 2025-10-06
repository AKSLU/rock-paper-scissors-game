import customtkinter as ctk
from PIL import Image, ImageTk
import random

class RockPaperScissorsApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Rock Paper Scissors")
        self.geometry("480x420")
        ctk.set_appearance_mode("dark") 
        ctk.set_default_color_theme("blue")

        try:
            self.iconbitmap("rock-paper-scissors.ico")
        except:
            pass

        self.choices = ["rock", "paper", "scissors"]
        self.images = {
            "rock": ctk.CTkImage(light_image=Image.open("rock.png").resize((100, 100)),
                                 dark_image=Image.open("rock.png").resize((100, 100)), size=(100, 100)),
            "paper": ctk.CTkImage(light_image=Image.open("paper.png").resize((100, 100)),
                                  dark_image=Image.open("paper.png").resize((100, 100)), size=(100, 100)),
            "scissors": ctk.CTkImage(light_image=Image.open("scissors.png").resize((100, 100)),
                                     dark_image=Image.open("scissors.png").resize((100, 100)), size=(100, 100))
        }

        self.create_widgets()

    def create_widgets(self):
        self.title_label = ctk.CTkLabel(self, text="Rock Paper Scissors", font=ctk.CTkFont(size=22, weight="bold"))
        self.title_label.pack(pady=20)

        self.choices_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.choices_frame.pack(pady=10)

        self.player_label = ctk.CTkLabel(self.choices_frame, image=self.images["rock"], text="")
        self.player_label.grid(row=0, column=0, padx=20)

        self.vs_label = ctk.CTkLabel(self.choices_frame, text="VS", font=ctk.CTkFont(size=18))
        self.vs_label.grid(row=0, column=1, padx=10)

        self.computer_label = ctk.CTkLabel(self.choices_frame, image=self.images["scissors"], text="")
        self.computer_label.grid(row=0, column=2, padx=20)

        self.result_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=18, weight="bold"))
        self.result_label.pack(pady=20)

        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.pack(pady=10)

        self.rock_button = ctk.CTkButton(self.buttons_frame, text="Rock", command=lambda: self.play("rock"), width=100)
        self.rock_button.grid(row=0, column=0, padx=10)

        self.paper_button = ctk.CTkButton(self.buttons_frame, text="Paper", command=lambda: self.play("paper"), width=100)
        self.paper_button.grid(row=0, column=1, padx=10)

        self.scissors_button = ctk.CTkButton(self.buttons_frame, text="Scissors", command=lambda: self.play("scissors"), width=100)
        self.scissors_button.grid(row=0, column=2, padx=10)

        self.reset_button = ctk.CTkButton(self, text="Reset", command=self.reset_game, fg_color="#8FBCBB")
        self.reset_button.pack(pady=15)

    def play(self, player_move):
        comp_move = random.choice(self.choices)
        self.player_label.configure(image=self.images[player_move])
        self.computer_label.configure(image=self.images[comp_move])

        if player_move == comp_move:
            result = "It's a Tie!"
            color = "#EBCB8B"
        elif (player_move == "rock" and comp_move == "scissors") or \
             (player_move == "paper" and comp_move == "rock") or \
             (player_move == "scissors" and comp_move == "paper"):
            result = "You Win!"
            color = "#A3BE8C"
        else:
            result = "Computer Wins!"
            color = "#BF616A"

        self.result_label.configure(text=result, text_color=color)

    def reset_game(self):
        self.result_label.configure(text="", text_color="white")
        self.player_label.configure(image=self.images["rock"])
        self.computer_label.configure(image=self.images["scissors"])

if __name__ == "__main__":
    app = RockPaperScissorsApp()
    app.mainloop()
