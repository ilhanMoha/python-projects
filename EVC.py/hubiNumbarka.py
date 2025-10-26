
numbarkaas='252612611666'

def hubi_numbarka(numbar):
    if len(numbar) not in [9,10]:
        print('Loo Diraha Ma ahan Mid Jira')
        return False

    if numbar == numbarkaas[3:] or numbar == f'0{numbarkaas[3:]}':
        print('Diraha iyo Loodiraha Iskumid Manoqon Karan')
        return False

    if not numbar.startswith('61') and not numbar.startswith('061'):
        print('waa qalad')
        return False

    if not numbar.isdigit():
        print('wall waa qalad!')
        return False
    return True

    # if len(numbar) == 9 or len(numbar) == 10:
    #     if numbar != numbarkaas[3:] and numbar != f'0{numbarkaas[3:]}':
    #         if numbar.startswith('61') or numbar.startswith('061'):
    #             pass
    #         else:
    #             print('Loo Diraha Ma ahan Mid Jira')
    #             return False
    #     else:
    #         print('Diraha iyo Loodiraha Iskumid Manoqon Karan')