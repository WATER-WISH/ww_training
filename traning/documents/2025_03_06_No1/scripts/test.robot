*** Settings ***
Library    robot.py

*** Test Cases ***        # ヘッダ
test
    ${result}=    Create Session Test
    Log    ${result}