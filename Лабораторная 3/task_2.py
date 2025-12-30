# TODO Напишите функцию find_common_participants


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой


def find_common_participants(group1, group2, sep=','):

    set1 = set(group1.split(sep))
    set2 = set(group2.split(sep))

    common_participants = set1.intersection(set2)

    return sorted(list(common_participants))