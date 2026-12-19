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

Peli jatkuu ensimmäisen pelaajan tuloksessa 3-2
    Valitse pelimuoto    a
    Pelaa kierrokset    eka    toka    eka    toka    eka
    Pisteet ovat    3    2
    Get Text    css=.siirtolomake button.pelaa    ==    Pelaa kierros

Peli päättyy ensimmäisen pelaajan tuloksessa 3-1
    Valitse pelimuoto    a
    Pelaa kierrokset    eka    toka    eka    eka
    Pisteet ovat    3    1
    Get Text    css=.voittaja    contains    Pelaaja 1

Peli jatkuu toisen pelaajan tuloksessa 2-3
    Valitse pelimuoto    a
    Pelaa kierrokset    toka    eka    toka    eka    toka
    Pisteet ovat    2    3
    Get Text    css=.siirtolomake button.pelaa    ==    Pelaa kierros

Peli päättyy toisen pelaajan tuloksessa 1-3
    Valitse pelimuoto    a
    Pelaa kierrokset    toka    eka    toka    toka
    Pisteet ovat    1    3
    Get Text    css=.voittaja    contains    Pelaaja 2

Peli jatkuu ensimmäisen pelaajan tuloksessa 4-3
    Valitse pelimuoto    a
    Pelaa kierrokset    eka    toka    eka    toka    eka    toka    eka
    Pisteet ovat    4    3
    Get Text    css=.siirtolomake button.pelaa    ==    Pelaa kierros

Peli päättyy ensimmäisen pelaajan tuloksessa 5-3
    Valitse pelimuoto    a
    Pelaa kierrokset    eka    toka    eka    toka    eka    toka    eka    eka
    Pisteet ovat    5    3
    Get Text    css=.voittaja    contains    Pelaaja 1

Peli jatkuu toisen pelaajan tuloksessa 3-4
    Valitse pelimuoto    a
    Pelaa kierrokset    toka    eka    toka    eka    toka    eka    toka
    Pisteet ovat    3    4
    Get Text    css=.siirtolomake button.pelaa    ==    Pelaa kierros

Peli päättyy toisen pelaajan tuloksessa 3-5
    Valitse pelimuoto    a
    Pelaa kierrokset    toka    eka    toka    eka    toka    eka    toka    toka
    Pisteet ovat    3    5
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

Pelaa kierrokset
    [Arguments]    @{voittajat}
    FOR    ${voittaja}    IN    @{voittajat}
        IF    $voittaja == "eka"
            Valitse siirto    ekan    k
            Valitse siirto    tokan    s
        ELSE
            Valitse siirto    ekan    s
            Valitse siirto    tokan    k
        END
        Pelaa kierros
    END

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
