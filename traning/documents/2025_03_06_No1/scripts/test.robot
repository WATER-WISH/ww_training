*** Settings ***
Library    robot_test.Test

*** Test Cases ***        # ヘッダ
ネットワーク機器からlogを取ります
    ${result}=    Create Session Test1
    Log    ${result}

    ${result}=    Create Session Test2
    Log    ${result}