*** Settings ***
Library    Process
*** Test Cases ***
Health Endpoint Returns OK
    ${result}=    Run Process    curl    -fsS    http://127.0.0.1:8000/health    stdout=PIPE    stderr=PIPE
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    "ok"
