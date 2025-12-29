async def task_1(i: int):
    if i == 0:
        return

    if i > 5:
        await task_2(i // 2)
    else:
        await task_2(i - 1)


async def task_2(i: int):
    if i == 0:
        return

    if i % 2 == 0:
        await task_1(i // 2)
    else:
        await task_2(i - 1)


async def coroutines_execution_order(i: int = 42) -> int:
    # Отследите порядок исполнения корутин при i = 42 и верните число, соответствующее ему.
    #
    # Когда поток управления входит в task_1 добавьте к результату цифру 1, а когда он входит в task_2,
    # добавьте цифру 2.
    #
    # Пример:
    # i = 7
    # return 12212
    ###await task_1(i)
    out = ""
    cur = 1  # 1 = task_1, 2 = task_2

    while True:
        if cur == 1:
            out += "1"
            if i == 0:
                break
            i = i // 2 if i > 5 else i - 1
            cur = 2
        else:
            out += "2"
            if i == 0:
                break
            if i % 2 == 0:
                i //= 2
                cur = 1
            else:
                i -= 1
                cur = 2

    return int(out)