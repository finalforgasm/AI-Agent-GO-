import subprocess
from concurrent.futures import ProcessPoolExecutor, as_completed

def run_match(_):
    proc = subprocess.run(["python", "match.py"], capture_output=True, text=True)
    output = proc.stdout.lower() + proc.stderr.lower()
    if "black wins" in output or "agent1 wins" in output or "group1 wins" in output:
        return 1
    elif "white wins" in output or "agent2 wins" in output or "group2 wins" in output:
        return 2
    else:
        print("Warning: Winner not detected. Output was:")
        print(output)
        return 0  # undetected

def main(num_matches=50, max_workers=10):
    agent1_wins = agent2_wins = undetected = 0
    results = []

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(run_match, i) for i in range(num_matches)]
        for i, future in enumerate(as_completed(futures)):
            winner = future.result()
            if winner == 1:
                agent1_wins += 1
                print(f"Match {i + 1}: Agent1 (Black) wins!")
            elif winner == 2:
                agent2_wins += 1
                print(f"Match {i + 1}: Agent2 (White) wins!")
            else:
                undetected += 1
                print(f"Match {i + 1}: Winner undetected.")

    print("\nSummary after", num_matches, "matches:")
    print(f"Agent1 (Black) wins: {agent1_wins}")
    print(f"Agent2 (White) wins: {agent2_wins}")
    print(f"Undetected results: {undetected}")
    print("--------------------------")
    print(f"Agent1 win rate: {agent1_wins/num_matches:.2f}")
    print(f"Agent2 win rate: {agent2_wins/num_matches:.2f}")
    print(f"Detection failure rate: {undetected/num_matches:.2f}")

if __name__ == "__main__":
    main(10, max_workers=10)  # You can set max_workers to 8 for your 8-core CPU
