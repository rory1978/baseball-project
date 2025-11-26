import csv
from pathlib import Path
from fileIO import write_csv


def calculate_batting_average(hits, at_bats):

    if at_bats == 0: 
        return 0.0
    return hits / at_bats


def display_players(players):

    print("\nPlayer Statistics:")
    print(f"{'Name':<20} {'Jersey':<8} {'Batting Avg':>10}")

    if not players:
        print("(no players)")
        return

    for player in players:
        
        name = player.get('name', '')
        jersey = player.get('jersey', '')
        
        try:
            hits = int(player.get('hits', '') or 0)
        except ValueError:
            hits = 0
            
        try:
            at_bats = int(player.get('atbats', '') or 0)
        except ValueError:
            at_bats = 0
            
        avg = calculate_batting_average(hits, at_bats)
        print(f"{name:<20} {jersey:<8} {avg:>10.3f}")

def add_player(players):
    print("\nAdding new player")
    name = input("Enter player name: ")
    jersey = input("Enter jersey number: ")
    at_bats = get_integer_input("Enter number of at-bats: ")
    hits = get_integer_input("Enter number of hits: ")
    
    new_player = {
        'name': name,
        'jersey': jersey,
        'atbats': str(at_bats),
        'hits': str(hits)
    }
    
    players.append(new_player)
    fieldnames = ['name', 'jersey', 'atbats', 'hits']
    write_csv('players.csv', players, fieldnames)
    print("Player added successfully!")

def edit_player(players):
    if not players:
        print("\nNo players to edit!")
        return
        
    print("\nEditing player")

    for i, player in enumerate(players, 1):
        print(f"{i}: {player['name']}")
        
    while True:
        player_num = get_integer_input("\nEnter the number of the player to edit (0 to cancel): ")
        if player_num == 0:
            return
        if 1 <= player_num <= len(players):
            break
        print(f"Please enter a number between 1 and {len(players)}")
    
    player = players[player_num - 1]
    print(f"\nEditing {player['name']}")
    

    name = input(f"Enter new name ({player['name']}): ") or player['name']
    jersey = input(f"Enter new jersey number ({player['jersey']}): ") or player['jersey']
    
    try:
        current_atbats = int(player['atbats'])
    except ValueError:
        current_atbats = 0
    
    try:
        current_hits = int(player['hits'])
    except ValueError:
        current_hits = 0
        
    at_bats = get_integer_input(f"Enter new number of at-bats ({current_atbats}): ")
    hits = get_integer_input(f"Enter new number of hits ({current_hits}): ")
    

    player['name'] = name
    player['jersey'] = jersey
    player['atbats'] = str(at_bats)
    player['hits'] = str(hits)
    
    fieldnames = ['name', 'jersey', 'atbats', 'hits']
    write_csv('players.csv', players, fieldnames)
    print("Player updated successfully!")

def delete_player(players):
    if not players:
        print("\nNo players to delete!")
        return
        
    print("\nDeleting player")
    for i, player in enumerate(players, 1):
        print(f"{i}: {player['name']}")
        
    while True:
        player_num = get_integer_input("\nEnter the number of the player to delete (0 to cancel): ")
        if player_num == 0:
            return
        if 1 <= player_num <= len(players):
            break
        print(f"Please enter a number between 1 and {len(players)}")
    
    player = players[player_num - 1]
    confirm = input(f"Are you sure you want to delete {player['name']}? (y/n): ").lower()
    
    if confirm == 'y':
        players.pop(player_num - 1)
        fieldnames = ['name', 'jersey', 'atbats', 'hits']
        write_csv('players.csv', players, fieldnames)
        print("Player deleted successfully!")
    else:
        print("Deletion cancelled.")

def get_integer_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid number.")

def display_menu(players):
    display_players(players)
    print("\nMenu Options:")
    print("A - Add player")
    print("E - Edit player")
    print("D - Delete player")
    print("Q - Quit")
    
    while True:
        response = input("\nEnter your choice: ").upper()
        if response in ['A', 'E', 'D', 'Q']:
            return response
        print("Invalid choice. Please enter A, E, D, or Q.")

def main():
    players = []
    
    path = Path('players.csv')
    
    with path.open(mode='r', newline='') as file:
        reader = csv.DictReader(file)
        players = list(reader)
    
    while True:
        choice = display_menu(players)
        
        if choice == 'A':
            add_player(players)
        elif choice == 'E':
            edit_player(players)
        elif choice == 'D':
            delete_player(players)
        elif choice == 'Q':
            break
            
    print("\nThank you for using the Baseball Stats Program!")

if __name__ == "__main__":
    main()