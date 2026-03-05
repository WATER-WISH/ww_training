# if文の基礎
def value_counter(_target:int=0, _current:int=None) -> bool|None:
    if _current is None:
        return None

    if _target <= _current:
        return True

    return False



if __name__ == "__main__":
    # if文の基礎
    print(value_counter(_target=6,_current=3))
