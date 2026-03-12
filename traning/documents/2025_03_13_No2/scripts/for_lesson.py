def no_1(_a: int):
    for i in range(_a):
        print(i)

def no_2(_a: int):
    value_list: list = [1, 2, 3]
    print(f"初期：{value_list}")
    print(f"インデックス1の参照：{value_list[1]}")
    print(f"インデックス0の参照：{value_list[0]}")

    value_list[0] = _a
    print(f"編集後：{value_list}")

def no_3(_a: int):
    value_tuple: tuple = (4, 5, 6)
    print(f"初期：{value_tuple}")
    print(f"インデックス1の参照：{value_tuple[1]}")
    print(f"インデックス0の参照：{value_tuple[0]}")

def no_4():
    value_list: list = [1, 2, 3]
    for data in value_list:
        print(data)

def no_5():
    value_list: list = [1, 2, 3]
    for i in range(len(value_list)):
        print(i)

if __name__ == '__main__':
    pass
