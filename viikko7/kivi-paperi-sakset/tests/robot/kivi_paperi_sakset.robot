*** Settings ***
Library           Browser
Library           Process
Suite Setup       Käynnistä sovellus
Suite Teardown    Sulje sovellus

*** Variables ***
${URL}    http://127.0.0.1:8000

*** Test Cases ***
Kaksi ihmistä voi pelata tasapelin
    Valitse pelimuoto    a
    Valitse siirto    ekan    k
    Valitse siirto    tokan    k
    Pelaa kierros
    Tasapelit ovat    1
    Pisteet ovat    0    0

Ensimmäinen pelaaja voi voittaa toisen
    Valitse pelimuoto    a
    Valitse siirto    ekan    k
    Valitse siirto    tokan    s
    Pelaa kierros
    Pisteet ovat    1    0

Toinen pelaaja voi voittaa ensimmäisen
    Valitse pelimuoto    a
    Valitse siirto    ekan    s
    Valitse siirto    tokan    k
    Pelaa kierros
    Pisteet ovat    0    1

Peli päättyy ensimmäisen pelaajan viidenteen voittoon
    Valitse pelimuoto    a
    FOR    ${kierros}    IN RANGE    5
        Valitse siirto    ekan    k
        Valitse siirto    tokan    s
        Pelaa kierros
    END
    Pisteet ovat    5    0
    Get Text    css=.voittaja    contains    Pelaaja 1
    Click    css=.uusi-peli button
    Pisteet ovat    0    0

Peli päättyy toisen pelaajan viidenteen voittoon
    Valitse pelimuoto    a
    FOR    ${kierros}    IN RANGE    5
        Valitse siirto    ekan    s
        Valitse siirto    tokan    k
        Pelaa kierros
    END
    Pisteet ovat    0    5
    Get Text    css=.voittaja    contains    Pelaaja 2

Uusi peli nollaa pisteet kesken pelin
    Valitse pelimuoto    a
    FOR    ${kierros}    IN RANGE    2
        Valitse siirto    ekan    k
        Valitse siirto    tokan    s
        Pelaa kierros
    END
    Pisteet ovat    2    0
    Click    css=.uusi-peli button
    Pisteet ovat    0    0
    Valitse siirto    ekan    k
    Valitse siirto    tokan    s
    Pelaa kierros
    Pisteet ovat    1    0

Ihminen voi pelata tavallista tekoälyä vastaan
    Valitse pelimuoto    b
    Valitse siirto    ekan    s
    Pelaa kierros
    Pisteet ovat    1    0
    Tekoälyn viimeisin siirto on    paperi

Ihminen voi pelata parannettua tekoälyä vastaan
    Valitse pelimuoto    c
    Valitse siirto    ekan    p
    Pelaa kierros
    Pisteet ovat    1    0
    Tekoälyn viimeisin siirto on    kivi

*** Keywords ***
Käynnistä sovellus
    Start Process    uv    run    python    src/web.py    cwd=${CURDIR}/../..    alias=sovellus    stdout=DEVNULL    stderr=DEVNULL
    New Browser    chromium    headless=True
    New Page    about:blank
    Wait Until Keyword Succeeds    20 s    1 s    Go To    ${URL}

Sulje sovellus
    Close Browser
    Terminate Process    sovellus

Valitse pelimuoto
    [Arguments]    ${pelimuoto}
    Go To    ${URL}
    Click    css=button[name="pelimuoto"][value="${pelimuoto}"]

Valitse siirto
    [Arguments]    ${pelaaja}    ${siirto}
    Click    css=label[for="${pelaaja}-${siirto}"]

Pelaa kierros
    Click    css=button.pelaa

Tasapelit ovat
    [Arguments]    ${maara}
    Get Text    css=.tasapelit strong    ==    ${maara}

Pisteet ovat
    [Arguments]    ${ekan_pisteet}    ${tokan_pisteet}
    Get Text    css=.pisteet > div:nth-child(1) strong    ==    ${ekan_pisteet}
    Get Text    css=.pisteet > div:nth-of-type(2) strong    ==    ${tokan_pisteet}

Tekoälyn viimeisin siirto on
    [Arguments]    ${siirto}
    Get Text    css=.tulos    contains    Tekoälyn valitsema siirto: ${siirto}
