import random

def find():
    item_list = ['Меч', 'Шлем', 'Кирка', 'Мусор', 'Ветка']
    final_item = random.choice(item_list)
    return final_item



inventory = []

while True:
    
    print('Тут типа игра да? короч если хоч играть - найди сначала лук крутой себе. для поиска введи "1", для выхода - "2"')
    user_answer = int(input('\n> '))
    try:
        if user_answer == 1:
            inventory.append(find())
            print(f'Поздравляю, ты нашел: {inventory[-1]}\nТеперь в твоем инвенторе: {', '.join(inventory)}')
        elif user_answer == 2:
            break
            
            
        
    except ValueError:
        print('хуйню написал')
    

# Игрок находит предмет из списка с определенным шансом
# и может использовать любой из них в процессе игры.
# Он пропадает из инвенторя
