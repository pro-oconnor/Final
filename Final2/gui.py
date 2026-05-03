import tkinter as tk
from tkinter import messagebox
from logic import load_votes, already_voted, record_voter, reset_data


class VotingApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Voting System")
        self.window.geometry("300x300")
        self.window.resizable(False, False)

        self.votes = load_votes()

        self.frame_main = tk.Frame(window)

        tk.Label(self.frame_main, text="VOTE MENU", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.frame_main, text="Vote",
                  command=self.vote_menu).pack(pady=5)

        tk.Button(self.frame_main, text="Exit",
                  command=self.show_results).pack(pady=5)

        self.frame_main.pack()

        self.frame_id = tk.Frame(window)

        tk.Label(self.frame_id, text="Enter ID", font=("Arial", 14)).pack(pady=10)

        self.entry_id = tk.Entry(self.frame_id)
        self.entry_id.pack(pady=5)

        tk.Button(self.frame_id, text="Submit",
                  command=self.validate_id).pack(pady=5)

        self.frame_candidates = tk.Frame(window)

        tk.Label(self.frame_candidates, text="CANDIDATE MENU", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.frame_candidates, text="1: Isabella",
                  command=lambda: self.cast_vote("Isabella")).pack()

        tk.Button(self.frame_candidates, text="2: Genji",
                  command=lambda: self.cast_vote("Genji")).pack()

        tk.Button(self.frame_candidates, text="3: Hannah",
                  command=lambda: self.cast_vote("Hannah")).pack()

    def vote_menu(self):
        self.frame_main.pack_forget()
        self.frame_id.pack()

    def candidate_menu(self):
        self.frame_id.pack_forget()
        self.frame_candidates.pack()

    def validate_id(self):
        voter_id = self.entry_id.get().strip()

        if voter_id == "":
            messagebox.showerror("Error", "ID cannot be empty")
            return

        if already_voted(voter_id):
            messagebox.showerror("Error", "You already voted")
            return

        self.current_id = voter_id
        self.entry_id.delete(0, tk.END)

        self.candidate_menu()

    def cast_vote(self, candidate):
        try:
            record_voter(self.votes, self.current_id, candidate)

            messagebox.showinfo("Vote", f"Voted {candidate}")

            self.frame_candidates.pack_forget()
            self.frame_main.pack()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_results(self):
        total = sum(self.votes.values())

        result = (
            f"Isabella – {self.votes['Isabella']}\n"
            f"Genji – {self.votes['Genji']}\n"
            f"Hannah – {self.votes['Hannah']}\n"
            f"Total – {total}"
        )

        messagebox.showinfo("Results", result)

        reset_data()
        self.window.quit()