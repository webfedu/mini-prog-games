import random

cicles = 10000
pesants = 100
trys = int(pesants/2)

prob_rand = 0
prob_strat = 0


numbers_in_boxes = list(range(0, pesants))
random.shuffle(numbers_in_boxes)


def rand_choise():
    good = 0
    for _ in range(cicles):
        for pesant in range(pesants):
            nums_for_open =  list(range(0, pesants))
            random.shuffle(nums_for_open)
            nums_for_open = nums_for_open[:trys]
            for num_for_open in nums_for_open:
                if pesant == numbers[num_for_open]:
                    good += 1
                    break
    return good



def put_first(nums, value):
    if value in nums:
        nums.remove(value)   # Remove the first occurrence.
    else:
        nums.pop()           # Remove the last element.

    nums.insert(0, value)    # Move the value to the beginning.
    return nums

def rand_choise_num():
    good = 0
    for _ in range(cicles):
        for pesant in range(pesants):
            nums_for_open =  list(range(0, pesants))
            random.shuffle(nums_for_open)
            nums_for_open = nums_for_open[:trys]
            nums_for_open = put_first(nums_for_open, pesant)
            for num_for_open in nums_for_open:
                if pesant == numbers[num_for_open]:
                    good += 1
                    break
    return good


def strat_choise():
    win_pes_all = 0
    win_round = 0
    for _ in range(cicles):
        win_pes = 0
        for pesant in range(pesants):
            num_for_open = pesant
            for t in range(trys):
                num = numbers[num_for_open]
                if num == pesant:
                    win_pes_all += 1
                    win_pes += 1
                    break
                else:
                    num_for_open = num
                
        
        if win_pes == pesants:
            win_round += 1





def strategy_num_cicles():
    pesant_win = 0
    for pesant in range(pesants):
        num_for_open = pesant
        new_number = numbers_in_boxes[num_for_open]
        if new_number == pesant:
            pesant_win += 1
            break
        else:
            num_for_open = new_number





good_rand = rand_choise()
good_rand_num = rand_choise_num()
good_strat = strat_choise()
print(good_rand)
print(good_rand_num)
print(good_strat)



