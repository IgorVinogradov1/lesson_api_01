import requests


def main():
    place = input('Укажи местоположение: ')
    url_template = 'https://ru.wttr.in/{}?nTqM&'
    url = url_template.format(place)
    response = requests.get(url)
    response.raise_for_status()
    print(response.text)

if __name__ == '__main__':
    main()