from data import read_votes, write_votes, read_voters, write_voter


def load_votes():
    votes = {
        "Isabella": 0,
        "Genji": 0,
        "Hannah": 0
    }

    file_votes = read_votes()

    for candidate in votes:
        if candidate in file_votes:
            votes[candidate] = file_votes[candidate]

    return votes

def reset_data():
    """
    Clear all stored votes and voter IDs.
    """
    try:
        # Reset votes
        votes = {
            "Isabella": 0,
            "Genji": 0,
            "Hannah": 0
        }
        save_votes(votes)

        # Clear voter IDs
        with open("voters.csv", "w", newline="") as file:
            pass

    except Exception as e:
        print("Error resetting data:", e)

def save_votes(votes):
    write_votes(votes)


def already_voted(voter_id):
    return voter_id in read_voters()


def record_voter(votes, voter_id, candidate):
    if already_voted(voter_id):
        raise ValueError("User has already voted")

    if candidate not in votes:
        raise ValueError("Invalid candidate")

    votes[candidate] += 1

    save_votes(votes)
    write_voter(voter_id)