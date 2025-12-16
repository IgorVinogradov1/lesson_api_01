import requests


def main():
    places = ['Лондон', 'svo', 'Череповец']
    for place in places:
        payload = {'n': '', 'T': '', 'q': '', 'M': ''}
        url = f'https://ru.wttr.in/{place}'
        response = requests.get(url, params=payload)
        response.raise_for_status()
        print(response.text)

if __name__ == '__main__':
    main()