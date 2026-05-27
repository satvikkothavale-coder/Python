print("Welcome to Minecraft. Your goal is to beat the ender-dragon.")
cheater_checker = 0
left_or_right = str(input("Type left or right\n"))
if left_or_right == 'left':
    print('''New advancement unlocked:
                    Getting wood.
                    You have also made a pickaxe, sword, crafting table, and gotten food (mutton)''')
    one_two_three = int(input("Pick 1, 2, or 3\n"))
    if one_two_three == 1:
        cheater_checker += 1
        print('''Advancement unlocked: Stone Age
                        You have also made a stone pickaxe, stone sword, a furnace, coal, and gotten food (chicken)''')
        o_t_t_f = int(input("Pick a number, 1, 2, 3, or 4:\n"))
        if o_t_t_f == 3:
            cheater_checker += 1
            print('''Advancement unlocked: Acquired hardware
                            You have also gotten an iron pickaxe, iron sword, iron spear, and food(steak)''')
            five = int(input("Pick a number, 1, 2, 3, 4, or 5:\n"))
            if five == 2:
                cheater_checker += 1
                print('''Advancement unlocked: Diamonds!
                                You have also gotten a diamond pickaxe, diamond sword, and diamond armour''')
                six = int(input("Pick a number, 1, 2, 3, 4, 5 or 6:\n"))
                if six == 6:
                    cheater_checker += 1
                    print("You are in the nether. Watch out for dangerous mobs!!")
                    seven = int(input("Pick a number, 1, 2, 3, 4, 5, 6, or 7:\n"))
                    if seven == 4:
                        cheater_checker += 1
                        print('''Advancement unlocked: Getting netherite
                                        You have also gotten a netherite sword, netherite pickaxe, and full netherite armour.''')
                        eight = int(input("Pick a number, 1, 2, 3, 4, 5, 6, 7, or 8:\n"))
                        if eight == 7:
                            cheater_checker += 1
                            print("You found a stronghold!!")
                            nine = int(input("Pick a number, 1, 2, 3, 4, 5, 6, 7, 8, or 9:\n"))
                            if nine == 1:
                                cheater_checker += 1
                                print('You are in the end!')
                                ten = int(input("Pick a number, 1, 2, 3, 4, 5, 6, 7, 8, 0, or 10\n"))
                                if ten == 10:
                                    cheater_checker += 1
                                    print('You beat the ender dragon (and the game)!!')
                                    if cheater_checker >= 8:
                                        print(
                                            "AI: I think you cheated. I'm going to report you to the owner of this game.")
                                else:
                                    print("You got slain by the ender dragon")
                            else:
                                print('You got slain by a witch')
                        else:
                            print("You got slain by a Phantom")
                    else:
                        print('You got shot by a ghast')
                else:
                    print("You got slain by Drowned")
            else:
                print('You got shot by a skeleton')
        else:
            print('You got slain by a zombie.')
    else:
        print('You got blown up by a creeper')
else:
    print("You fell from a high place.")