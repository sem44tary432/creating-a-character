from jinja2 import Environment, FileSystemLoader, select_autoescape
import random
import os


def main():
    cound_card = int(input("Сколько карточек хотите создать? "))
    os.makedirs("characters", exist_ok=True)
    for number in range(cound_card):
        env = Environment(
            loader=FileSystemLoader('.'),
            autoescape=select_autoescape(['html'])
        )
        template = env.get_template('template.html')

        character_name = input("Введите имя персонажа: ")
        character_races = [
            "Орк",
            "Человек",
            "Эльф",
            "Гном"
        ]
        character_classes = [
            "Маг",
            "Убийца",
            "Бард",
            "Воин",
            "Лучник"
        ]

        classes_bases = {
            "Маг": {
                "skills": ['Стрела ледяного огня', 'Снятие проклятия', 'Огненный взрыв', 'Обледенение', 'Ледяное копье', 'Конус холода', 'Прилив сил', 'Морозный доспех'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": 15,
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image":  "../images/wizard.png"
            },
            "Убийца": {
                "skills": ['Отравление', 'Взлом замка', 'Подлый трюк', 'Исчезновение', 'Ложный выпад', 'Внезапный удар', 'Ошеломление', 'Спринт'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": 15,
                "temper": random.randint(1,3),
                "image": "../images/assasin.png"
            },
            "Бард": {
                "skills": ['Аккорды ветра', 'Аккорды воды', 'Исцеление', 'Соната жизни', 'Пауза', 'Плач сирен', 'Песнь ветра', 'Реквием'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": 15,
                "image": "../images/bard.png"
            },
            "Воин": {
                "skills": ['Блок щитом', 'Казнь', 'Рывок', 'Боевой крик', 'Вихрь', 'Парирование', 'Мощный удар', 'Глубокие раны'],
                "strength": 15,
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image": "../images/warrior.png"
            },
            "Лучник": {
                "skills": ['Верный выстрел', 'Чародейский выстрел', 'Стенающая стрела', 'Стрелы ветра', 'Призыв питомца', 'Глаз зверя', 'Осветительная ракета', 'Приручение животного'],
                "strength": random.randint(1,3),
                "agility": 15,
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image": "../images/archer.png"
            }
        }
        character_race = int(input("1-Орк, 2-Человек, 3-Эльф, 4-Гном: "))
        character_class = int(input("1-Маг, 2-Убийца, 3-Бард, 4-Воин, 5-Лучник: "))
        character_class = character_classes[character_class-1]
        skill_sample = random.sample(classes_bases[character_class]["skills"],3)
        rendered_page = template.render(
            name = character_name,
            race = character_races[character_race-1],
            character_class = character_class,
            strength = classes_bases[character_class]["strength"],
            agility = classes_bases[character_class]["agility"],
            intelligence = classes_bases[character_class]["intelligence"],
            luck = classes_bases[character_class]["luck"],
            temper = classes_bases[character_class]["temper"],
            image = classes_bases[character_class]['image'],
            first_skill = skill_sample[0],
            second_skill = skill_sample[1],
            third_skill = skill_sample[2]
        )

        with open(f'characters/index{number}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)


if __name__ == '__main__':
    main()
