import csv
import os

VOTE_FILE = "votes.csv"
VOTER_FILE = "voters.csv"


def read_votes():
    votes = {}

    if not os.path.exists(VOTE_FILE):
        return votes

    try:
        with open(VOTE_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) == 2:
                    name, count = row
                    votes[name] = int(count)
    except Exception:
        pass

    return votes


def write_votes(votes):
    try:
        with open(VOTE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            for name, count in votes.items():
                writer.writerow([name, count])
    except Exception as e:
        print("Error writing votes:", e)


def read_voters():
    voters = set()

    if not os.path.exists(VOTER_FILE):
        return voters

    try:
        with open(VOTER_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    voters.add(row[0])
    except Exception:
        pass

    return voters


def write_voter(voter_id):
    try:
        with open(VOTER_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([voter_id])
    except Exception as e:
        print("Error writing voter:", e)