import requests
def main():
    lat_long = get_latitude_longitude()
    data_lat_long = get_data(lat_long)
    data = get_data(get_info(data_lat_long))
    weather = get_daily_weather(data)
    maxweather = get_max_weather(weather)
    print_daily_weather(weather)
    print_daily_bilan(weather, maxweather)
def get_latitude_longitude():
    desination = input("Où désirez vous allez ? : ").capitalize().strip()
    url = f'https://geocoding-api.open-meteo.com/v1/search?name={desination}&count=10&language=fr&format=json&countryCode=FR'
    return url
def get_info(prompt):
    print("Bienvenu dans l'application météo de RandoTop ! ")
    latitude = prompt['results'][0]['latitude']
    longitude = prompt['results'][0]['longitude']
    try:
        float(longitude)
        float(latitude)
        url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max&models=meteofrance_seamless&timezone=auto'
        print("Récupération des données ...")
        return url
    except:
        print("Coordonnées invalides")
        return get_info()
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
def get_max_weather(daily_weather):
    temperatures = [j['Température'] for j in daily_weather]
    precipitations = [j['Précipitation'] for j in daily_weather]
    jours_favorables = sum(1 for j in daily_weather if j['Favorable'])
    return {
        "jours_favorables": jours_favorables,
        "t_moy": round(sum(temperatures) / len(temperatures), 1),
        "p_total": sum(precipitations)
    }
def print_daily_weather(daily_weather):
    for weather in daily_weather:
        print(f"{weather['Jour']} - {weather['Date']} - Tmax : {weather['Température']}°C - Pluie: {weather['Précipitation']} mm - Vent : {weather['Vent']} km/h - {weather['Favorable']} \n")
def print_daily_bilan(daily_weather, get_bilan):
    fav = 0
    for weather in daily_weather:
        if weather['Favorable'] == "Temps favorable":
            fav += 1
    print('Bilan de la semaine')
    print(f'Jour favorable : {fav} / 4')
    print(f'Température moyenne : {get_bilan["t_moy"]} °C')
    print(f'Précipitations totales : {get_bilan["p_total"]} mm')
    if fav >= 3:
        print("C'est une excellente semaine pour la randonnée")
    else:
        print("Conseil : Evitez la randonnée cette semaine !")
    print("-" * 20)
    choice = input("Voulez vous saisir une autre destination ? (Oui/Non) ").capitalize().strip()
    if choice == "Non":
        exit()
    else:
        main()
main()
