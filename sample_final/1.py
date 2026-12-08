name = input('File name: ')

try:
    with open(name + '.txt', encoding='utf-8') as file:
        lines = file.readlines()
except FileNotFoundError:
    print('File not found.')
else:
    count = 0
    with open(name + '_avg.txt', 'w', encoding='utf-8') as out:
        for line in lines:
            fields = line.split()
            if not fields:
                continue
            student = fields[0]
            grades = [float(x) for x in fields[1:]]
            average = sum(grades) / len(grades)
            out.write(f'{student}: {average:.2f}\n')
            count += 1
    print(f'Saved {count} students to {name}_avg.txt.')
