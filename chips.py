def set_up_chip_values():
    chip_values = {}
    while True:
        color = input('Enter chip color (or type "done" to finish): ')
        if color.lower() == 'done':
            break
        while True:
            try:
                value = float(input(f"Enter the value of each {color} chip: $"))
                if value < 0:
                    print('Please enter a non-negative value.')
                    continue
                break
            except ValueError:
                print('Invalid input. Please enter a valid number.')
        chip_values[color] = value
    return chip_values
def calculate_chip_value(chip_values):
    total = 0 
    for color, value in chip_values.items():
        while True:
            try:
                count = int(input(f'Enter the number of {color} chips: '))
                if count < 0:
                    print('Please enter a non-negative integer.')
                    continue
                break
            except ValueError:
                print('Invalid input. Please enter a valid integer.')
        total += count * value
    return total