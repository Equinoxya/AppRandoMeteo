import requests
def main():
    data = get_daily_weather(get_data(get_info()))
    print_daily_weather(data)
    print_daily_bilan(data)
def get_info():
    print("Bienvenu dans l'application météo de RandoTop ! ")
    desination = input("Où désirez vous allez ? : ").capitalize().strip()
    latitude = input("Indiquez la latitude : ")
    longitude = input("Indiquez la longitude : ")
    if latitude.isdigit() and longitude.isdigit() and not desination == "":
        url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max&models=meteofrance_seamless&timezone=auto'
        print("Récupération des données ...")
        print(f'Prévisions disponibles sur 7 jours pour {desination} :')
        return url
    else:
        get_info()
def get_data(url):
    try:
        r = requests.get(url)
        status = r.status_code
        if status != 200:
            raise Exception("Statut différent")
        else:
            data = r.json()
            return data
    except:
        print("Une erreur est survenue")
        exit()
def get_daily_weather(prompt):
    days = prompt['daily']['time']
    temperatures = prompt['daily']['temperature_2m_max']
    precipitations = prompt['daily']['precipitation_sum']
    winds = prompt['daily']['wind_speed_10m_max']
    favorable = False
    daily_weather = []
    for index, (day, temp, precip, wind) in enumerate(zip(days, temperatures, precipitations, winds), 1):
        if temp != None and precip != None and wind != None:
            if 5 <= temp <= 32 and precip < 5 and wind < 50:
                favorable = "Temps favorable"
            else:
                favorable = "Temps défavorable"
            daily_weather.append({
                "Jour": f"Jour {index}",
                "Date" : day,
                "Température": temp,
                "Précipitation": precip,
                "Vent": wind,
                "Favorable" : favorable
            })
    return daily_weather
def print_daily_weather(daily_weather):
    for weather in daily_weather:
        print(f"{weather['Jour']} - {weather['Date']} - Tmax : {weather['Température']}°C - Pluie: {weather['Précipitation']} mm - Vent : {weather['Vent']} km/h - {weather['Favorable']} \n")
def print_daily_bilan(daily_weather):
    fav = 0
    for weather in daily_weather:
        t_max = max({weather['Température']})
        p_max = sum({weather['Précipitation']})
        if weather['Favorable'] == "Temps favorable":
            fav += 1
    print('Bilan de la semaine')
    print(f'Jour favorable : {fav}/ 7')
    print(f'La température la plus haute : {t_max} °C')
    print(f'Précipitation totale : {p_max} mm')
    print("-" * 20)
    choice = input("Voulez vous saisir une autre destination ? (Oui/Non) ").capitalize().strip()
    if choice == "Non":
        exit()
    else:
        main()
main()
