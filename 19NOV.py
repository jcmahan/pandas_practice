from pathlib import Path

with open('example.txt','w') as file:
    file.write('Hello.\n')
    file.write('Welcome!\n')
    file.write('This is for the Python intermediate class.')

print(Path('example.txt').resolve())

    # r = used when you want to read an existing file
    # w  = used when you want to write to a file or replace existing content 
    # a = append; add new content to the end

with open('example.txt', 'r') as file: 
    content = file.read()
    print(content)

with open('example.txt', 'r') as file:
    first_line = file.readline()
    print(f'First line is: {first_line}')

with open('example.txt', 'r') as file:
    all_text = file.readlines()
    print(f'entire file of example.txt is {all_text}')
    print(f'Is this the third in the list? {all_text[2]}')

with open('example.txt', 'r') as file:
    first_five_characters = file.read(5)
    second_five_characters = file.read(5)
    print(f'first five chars: {first_five_characters}')
    print(f'second five chars: {second_five_characters}')

    # tell - tells us the current position of the cursor within a file
    # seek - moves the cursor back to the beginning 

with open('example.txt', 'r') as file: 
    current_position = file.read(5)
    cursor_point = file.tell()
    print(f'current position is: {current_position}')
    print(f'The cursor is at: {cursor_point}')
    reset_cursor = file.seek(0)
    cursor_point = file.tell()
    print(f'The cursor is at: {cursor_point}')

with open('example.txt', 'w') as file: 
    file.write('Hello, world!')

with open('example.txt', 'r') as file: 
    content = file.read()
    print(content)

with open('example.txt', 'a') as file: 
    file.write('\nWelcome!\n')
    file.write('This is for the Python intermediate class.')

with open('example.txt', 'r') as file: 
    new_content = file.read()
    print(f'The updated file is: \n{new_content}')

list = ['\nfirst line', '\nsecond line', '\nthird line']
with open('example.txt', 'a') as file: 
    file.writelines(list)
with open('example.txt', 'r') as file: 
    updated_content = file.read()
    print(updated_content)

with open('example.txt', 'r') as file: 
    content = file.read()
with open('destination.txt', 'w') as destination: 
    destination.write(content)
with open('destination.txt', 'r') as file: 
    destination_txt = file.read()
    print(destination_txt)