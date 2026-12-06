# Jesse Martir

#Function showing the goal of the game and move commands
def show_instructions():
   # print a main menu and the commands
   print("Personal Training Text Based Game")
   print("Collect all 6 items to win the game, if not you run a 10-mile warm-up!")
   print("Move commands: go South, go North, go East, go West")
   print("Add to Inventory: get 'item name'")

def main():
    # player status
    def player_status():
        print('---------------------------')
        print('You are in the', current_room)
        print('Inventory:', inventory)
        if current_room != 'Lobby' and rooms[current_room]['item'] not in inventory:
            print('You see your', rooms[current_room]['item'] + '.')
        print('---------------------------')

    # A dictionary for the Personal Training Text Game
    # A dictionary linking a room to another room
    # A dictionary linking one item to each room except Start room (Lobby)
    # and room with the personal training (Workout room)
    rooms = {
            'Lobby': {'South': 'Break room', 'North': 'Locker room', 'East': 'Storage room'},
            'Break room': {'North': 'Lobby', 'East': 'Studio room', 'item': 'Pre-workout supplement'},
            'Studio room': {'West': 'Break room', 'item': 'Water bottle'},
            'Locker room': {'South': 'Lobby', 'item': 'Squat shoes'},
            'Storage room': {'North': 'Equipment room', 'West': 'Lobby', 'East': 'Office room', 'item': 'Resistance band'},
            'Equipment room': {'South': 'Storage room', 'item': 'Lifting belt'},
            'Office room': {'West': 'Storage room', 'North': 'Workout room', 'item': 'Headphones'},
            'Workout room': {'South': 'Office room', 'item': 'Personal trainer'} #villain
        }


    directions = ['North', 'East', 'South', 'West']
    items = ['Pre-workout supplement', 'Water bottle', 'Squat shoes', 'Resistance band', 'Lifting belt', 'Headphones']

    # define an inventory, start of inventory is empty
    inventory =[]

    # start player in Lobby
    current_room = 'Lobby'

    # show player instructions
    show_instructions()

    # main game loop to move between rooms
    while True:
        player_status()
        move_command = input('Enter your move: ').split()
        if move_command[0] == 'go':
            if len(move_command) != 2:
                print('Invalid command!')
            elif move_command[1] in rooms[current_room]:
                current_room = rooms[current_room][move_command[1]]
                if current_room == 'Workout room':
                    print("You see your Personal trainer in the Workout room! Go run a 10-mile warm-up! Game Over!")
                    break
            elif move_command[1] not in directions:
                print('Invalid command!')
            elif move_command[1] not in rooms[current_room]:
                print("Can't go that way!")
            else:
                print('Invalid command!')
        elif move_command[0] == 'get':
            if len(move_command) == 1:
                print('Invalid command!')
            elif move_command[1] in rooms[current_room]['item'] and rooms[current_room]['item'] not in inventory:
                inventory.append(rooms[current_room]['item'])
                print(rooms[current_room]['item'], 'received!')
                if len(inventory) == 6:
                    print('You found all 6 items! You win!')
                    break
            elif move_command[1] not in rooms[current_room]['item']:
                if move_command[1] in items:
                    print("Can't get", move_command[1] + '!')
                else:
                    print('Invalid command!')
            else:
                print('Invalid command!')
        else:
            print('Invalid command!')


main()
