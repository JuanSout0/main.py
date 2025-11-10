from fighter import Fighter
from datetime import date, timedelta
from schedule import Schedule
import random

# ---------------------------
# Peso / utilidades previas
# ---------------------------
weight_classes = {
    "Peso Mosca": (0, 56.7),
    "Peso Gallo": (56.8, 61.2),
    "Peso Pluma": (61.3, 65.8),
    "Peso Ligero": (65.9, 70.3),
    "Peso Wélter": (70.4, 77.1),
    "Peso Mediano": (77.2, 83.9),
    "Peso Semipesado": (84.0, 93.0),
    "Peso Pesado": (93.1, 120.2)
}

def advance_day(days) :
    global calendar, weekly_training_count
    if days <= 0:
        print(f"\nFecha actual: {calendar.get_day_string()}")
        return
    for _ in range(days):
        calendar.current_date += timedelta(days=1) 
    # resetear contadores semanales si es domingo
    if calendar.get_day_of_week() == 7:
        weekly_training_count = 0
        for key in weekly_activity_count:
            weekly_activity_count[key] = 0
    print(f"\nFecha actual: {calendar.get_day_string()}")

def get_weight_class(weight):
    for category, (low, high) in weight_classes.items():
        if low <= weight <= high:
            return category
    return "Desconocida"

# ---------------------------
# Nombres y apellidos por país
# (listas proporcionadas por ti; aquí están todas incluidas)
# ---------------------------
names_by_country = {
    "España": ["Juan","Carlos","Miguel","Alejandro","Pablo","Sergio","David","Fernando","Javier","Luis","Adrián","Manuel","Andrés","Álvaro","Ignacio"],
    "Rusia": ["Islam","Alexei","Dmitri","Sergei","Vladimir","Mikhail","Nikolai","Yuri","Andrei","Pavel","Oleg","Igor","Roman","Anton","Evgeni"],
    "Georgia": ["Goga","Merab","Lasha","Zurab","Giorgi","Beka","Tornike","Shota","Mikheil","Vakhtang","Levan","Jaba","Givi","Revaz","Temur"],
    "Brasil": ["José","Pedro","Carlos","Lucas","Rafael","Gabriel","Thiago","Bruno","Felipe","Daniel","Ricardo","Leandro","Vitor","Anderson","Gustavo"],
    "Australia": ["Jack","Liam","Noah","James","William","Ethan","Lucas","Alexander","Benjamin","Oliver","Daniel","Samuel","Matthew","Jacob","Joshua"],
    "Inglaterra": ["Oliver","George","Harry","Jack","Jacob","Noah","Charlie","Thomas","William","James","Leo","Alfie","Henry","Joshua","Freddie"],
    "Sudáfrica": ["Leroy","Sipho","Thabo","Kabelo","Jaco","Mpho","Siyabonga","Vusi","Ruan","Kyle","Dylan","Bradley","Ethan","Nathan","Chris"],
    "Estados Unidos": ["John","Michael","David","James","Robert","William","Joseph","Daniel","Christopher","Matthew","Anthony","Joshua","Andrew","Ryan","Nicholas"],
    "México": ["Juan","José","Luis","Carlos","Miguel","Fernando","Francisco","Jesús","Alejandro","Pedro","Ricardo","Manuel","Eduardo","Héctor","Jorge"],
    "Japón": ["Hiroshi","Takashi","Kenta","Shinji","Ryu","Yuki","Sho","Takeshi","Daiki","Kenji","Satoshi","Kazuya","Masahiro","Ryota","Koji"],
    "China": ["Wei","Jin","Liang","Hao","Feng","Jun","Tao","Lei","Peng","Qiang","Ming","Chen","Yong","Zhi","Bo"],
    "Francia": ["Lucas","Gabriel","Louis","Hugo","Nathan","Leo","Raphaël","Arthur","Maxime","Clément","Théo","Ethan","Mathis","Alexandre","Paul"],
    "Portugal": ["João","Miguel","Pedro","Diogo","Ricardo","Tiago","Bruno","Carlos","Rui","André","Filipe","José","Hugo","Luís","António"],
    "Argentina": ["Juan","Facundo","Santiago","Matías","Federico","Lucas","Nicolás","Agustín","Martín","Gonzalo","Diego","Tomás","Emiliano","Maximiliano","Julián"],
    "Nigeria": ["Chike","Emeka","Kunle","Tunde","Obinna","Bola","Ifeanyi","Segun","Uche","Chinedu","Olu","Femi","Tobi","Ade","Kola"],
    "Irlanda": ["Conor","Sean","Ryan","James","Patrick","Dylan","Michael","Cian","Liam","Oisin","Eoin","Finn","Shane","Jack","Kyle"],
    "Canadá": ["Liam","Noah","Jackson","Lucas","Benjamin","Ethan","William","Oliver","James","Jacob","Alexander","Logan","Matthew","Ryan","Nathan"],
    "Holanda": ["Daan","Luuk","Sem","Thijs","Finn","Tijn","Lars","Sven","Mats","Bram","Jens","Max","Stijn","Teun","Koen"],
    "Italia": ["Lorenzo","Leonardo","Francesco","Matteo","Alessandro","Andrea","Tommaso","Davide","Gabriele","Riccardo","Giovanni","Simone","Edoardo","Filippo","Michele"],
    "Alemania": ["Lukas","Finn","Leon","Paul","Jonas","Ben","Felix","Maximilian","Luis","Tim","Jan","Tom","Noah","David","Philipp"],
    "República Checa": ["Jan","Jakub","Tomáš","Lukáš","Petr","Michal","Martin","David","Josef","Vojtěch","Adam","Ondřej","Daniel","Filip","Marek"],
    "Polonia": ["Jakub","Kacper","Szymon","Mateusz","Filip","Wojciech","Jan","Michał","Piotr","Tomasz","Marcin","Adrian","Kamil","Patryk","Grzegorz"],
    # Añade más países o ajusta si quieres
}

surnames_by_country = {
    "España": ["García","Martínez","López","Sánchez","Pérez","Gómez","Rodríguez","Fernández","Jiménez","Ruiz","Hernández","Díaz","Morales","Álvarez","Romero"],
    "Rusia": ["Makhachev","Emelianenko","Khabibov","Petrov","Ivanov","Sokolov","Vasiliev","Novikov","Smirnov","Morozov","Orlov","Fedorov","Alexeev","Yakovlev","Stepanov"],
    "Georgia": ["Topuria","Gogoladze","Beridze","Iashvili","Kvaratskhelia","Chikhradze","Gochiashvili","Tsiklauri","Mikadze","Zhorzholiani","Jorbenadze","Kapanadze","Zurabishvili","Danelia","Tsereteli"],
    "Brasil": ["Silva","Santos","Oliveira","Costa","Pereira","Rodrigues","Martins","Gomes","Ribeiro","Ferreira","Barbosa","Alves","Nascimento","Moreira","Lima"],
    "Australia": ["Smith","Brown","Jones","Williams","Taylor","Johnson","White","Martin","Clark","Lewis","Walker","Robinson","Hill","Allen","Young"],
    "Inglaterra": ["Smith","Jones","Taylor","Brown","Williams","Wilson","Evans","Thomas","Roberts","Johnson","Walker","Wright","Robinson","Green","Hall"],
    "Sudáfrica": ["Smith","van der Merwe","Botha","Mokoena","Naidoo","Nkosi","van Heerden","Pieterse","Fourie","Du Plessis","Van Wyk","Kruger","Smit","van Zyl","Vermeulen"],
    "Estados Unidos": ["Johnson","Williams","Brown","Jones","Miller","Davis","Garcia","Rodriguez","Wilson","Martinez","Anderson","Taylor","Thomas","Harris","Clark"],
    "México": ["Hernández","González","Pérez","Martínez","Gómez","Rodríguez","López","Sánchez","Ramírez","Torres","Flores","Rivera","Gutiérrez","Díaz","Vargas"],
    "Japón": ["Tanaka","Suzuki","Kobayashi","Yamamoto","Nakamura","Takahashi","Yamaguchi","Matsumoto","Fujimoto","Ishikawa","Shimizu","Okada","Hasegawa","Inoue","Kondo"],
    "China": ["Li","Wang","Zhang","Liu","Chen","Yang","Zhao","Huang","Zhou","Xu","Sun","Ma","Hu","Guo","Lin"],
    "Francia": ["Dubois","Moreau","Lefevre","Garcia","Martinez","Bernard","Robert","Petit","Richard","Durand","Blanc","Roux","Faure","Garnier","Chevalier"],
    "Portugal": ["Silva","Santos","Ferreira","Pereira","Costa","Oliveira","Martins","Gomes","Rodrigues","Alves","Lopes","Soares","Nunes","Carvalho","Mendes"],
    "Argentina": ["González","Rodríguez","López","Pérez","Martínez","Gómez","Fernández","Sánchez","Romero","Díaz","Morales","Ruiz","Flores","Ortega","Vega"],
    "Nigeria": ["Okafor","Oluwole","Ibrahim","Abiola","Adebayo","Chukwu","Obinna","Emeka","Eze","Olu","Uche","Ade","Kehinde","Nwankwo","Afolabi"],
    "Irlanda": ["O'Connor","Murphy","Kelly","Ryan","O'Sullivan","Walsh","Doyle","Higgins","Byrne","McCarthy","O'Brien","Moore","Casey","Lynch","Fitzgerald"],
    "Canadá": ["Smith","Brown","Wilson","Johnson","Taylor","Martin","White","Anderson","Clark","Walker","Young","Hall","King","Wright","Mitchell"],
    "Holanda": ["De Jong","Jansen","Bakker","Van Dijk","Visser","Smit","Meijer","Mulder","Brouwer","Van den Berg","Bos","Kuipers","Vos","Veenstra","Kramer"],
    "Italia": ["Rossi","Russo","Ferrari","Esposito","Bianchi","Romano","Gallo","Conti","De Luca","Costa","Fontana","Greco","Mariani","Lombardi","Martini"],
    "Alemania": ["Müller","Schmidt","Schneider","Fischer","Weber","Meyer","Wagner","Becker","Hoffmann","Schulz","Koch","Bauer","Richter","Klein","Wolf"],
    "República Checa": ["Novák","Svoboda","Dvořák","Novotný","Černý","Procházka","Kučera","Veselý","Horák","Růžička","Beneš","Jelínek","Pokorný","Fiala","Sedláček"],
    "Polonia": ["Nowak","Kowalski","Wiśniewski","Wójcik","Kowalczyk","Kamiński","Lewandowski","Zieliński","Szymański","Woźniak","Dąbrowski","Kozłowski","Jankowski","Mazur","Kwiatkowski"]
}

# ---------------------------
# Variables y estados del juego
# ---------------------------
start_date = date(2025, 1, 1)
calendar = Schedule(start_date=start_date)
print(f"El juego empieza el día: {calendar.get_day_string()}")

fighter = None
weekly_training_count = 0
money = 1000
weekly_income = 0
weekly_expenses = 0
fans = 0                    # ahora rango amplio permitido
popularity = 0              # ahora rango amplio permitido
morale = 50
coach_focus = 10
has_promoter = None         # será dict cuando firmes
weekly_activity_count = {"Entrenamiento": 0, "Evento Popularidad": 0, "Evento Finanzas": 0,
                         "Sesión Medios": 0, "Actividad Fans": 0, "Día Libre": 0}
monthly_activity_count = {"Sparring Especial": 0}
biweekly_activity_count = {"Viaje Promocional": 0}

# Estado de pelea
current_offer_list = []     # ofertas disponibles (lista de dicts)
scheduled_fight = None      # dict con keys: opponent, fight_date, place, accepted
last_fight_date = None

# ---------------------------
# Utilidades: obtener estadísticas del jugador (inteligente)
# ---------------------------
display_stats = [
    "Punch Power","Punch Speed","Kick Power","Kick Speed","Accuracy","Defense",
    "Foot Movement","Head Movement","Clinch Striking","Offense","Defense Grappling",
    "Takedown Offense","Takedown Defense","Submission Offense","Submission Defense",
    "Ground Control","Ground Escapes","Clinch Control","Stamina","Health",
    "Chin","Recovery","Cut Resistance","Body Health","Leg Health"
]

# Mapeo display -> posibles nombres de atributo en Fighter
_display_to_attrs = {}
for s in display_stats:
    key_camel = ''.join(word.capitalize() if i>0 else word.lower() for i, word in enumerate(s.split()))
    camel = key_camel[0].lower() + key_camel[1:] if len(key_camel)>0 else key_camel
    snake = s.lower().replace(" ", "_")
    compact = ''.join(s.lower().split())
    # ejemplos: "Punch Power" -> "punchPower", "punch_power", "punchpower"
    _display_to_attrs[s] = [camel, snake, compact]

def get_player_stats_dict(f):
    stats = {}
    for disp in display_stats:
        val = None
        for attr in _display_to_attrs[disp]:
            if hasattr(f, attr):
                try:
                    val = int(getattr(f, attr))
                    break
                except:
                    pass
        if val is None:
            # intentar buscar versión sin mayúsculas (atributos en clase pueden variar); fallback
            try:
                val = int(getattr(f, disp.replace(" ", "_").lower()))
            except:
                val = random.randint(40, 70)
        stats[disp] = max(1, val)
    return stats

# ---------------------------
# Generación de rivales y ofertas
# ---------------------------
def generate_opponent_similar(player_stats, weight_class=None):
    country = random.choice(list(names_by_country.keys()))
    name = random.choice(names_by_country[country])
    surname = random.choice(surnames_by_country[country])
    full_name = f"{name} {surname}"
    # stats ±10% (display keys)
    stats = {}
    for stat, value in player_stats.items():
        # variar entre -10% y +10%
        modifier = random.uniform(0.9, 1.1)
        stats[stat] = max(1, int(value * modifier))
    base_pay = random.randint(200, 2000)  # base pay en $
    bonuses = {"KO": random.randint(50, 500), "Sumisión": random.randint(25, 300), "Pelea de la Noche": random.randint(100, 1000)}
    # record: peleas entre 3 y 25, victorias acorde al nivel
    fights = random.randint(3, 25)
    win_pct = random.uniform(0.35, 0.80)
    wins = int(fights * win_pct)
    losses = fights - wins
    # altura/alcance/weight: generar coherente con categoría si se pasa; si no usar rangos
    if weight_class:
        low, high = weight_classes.get(weight_class, (60, 90))
        w = random.uniform(low, min(high, low + 10))
    else:
        w = random.uniform(55, 100)
    height = round(random.uniform(1.65, 1.95), 2)
    reach = round(height + random.uniform(-0.05, 0.15), 2)
    return {
        "name": full_name,
        "country": country,
        "stats": stats,
        "base_pay": base_pay,
        "bonuses": bonuses,
        "wins": wins,
        "losses": losses,
        "height": height,
        "reach": reach,
        "weight": round(w, 1)
    }

def create_offers():
    global current_offer_list
    current_offer_list = []
    if fighter is None:
        print("Crea tu luchador primero para recibir ofertas.")
        return
    player_stats = get_player_stats_dict(fighter)
    # generar 3 ofertas con fechas (mínimo 14 días en adelante)
    for i in range(3):
        opp = generate_opponent_similar(player_stats, weight_class=getattr(fighter, "weight_class", None))
        min_days = 14
        max_days = 75
        # si tu promotora tiene mejor reputación, peleas más pronto y mayor paga
        promoter_bonus = 1.0
        if has_promoter and isinstance(has_promoter, dict):
            rep = has_promoter.get("reputation", 50)
            promoter_bonus += (rep - 50) / 200.0
            max_days = max(21, 60 - int((rep-50)/2))
        days_until = random.randint(min_days, max_days)
        fight_date = calendar.current_date + timedelta(days=days_until)
        place = random.choice(["Arena Central", "Pabellón Municipal", "Coliseo", "Estadio Local"])
        # ajustar pago por promotora
        opp["base_pay"] = int(opp["base_pay"] * promoter_bonus)
        offer = {
            "opponent": opp,
            "fight_date": fight_date,
            "place": place,
            "payout": opp["base_pay"],
            "bonuses": opp["bonuses"],
            "days_until": days_until
        }
        current_offer_list.append(offer)
    print("Se han generado 3 ofertas de pelea (ver 'Ofertas de pelea' en el menú).")

# ---------------------------
# Mostrar ofertas y aceptar
# ---------------------------
def show_offers():
    if not current_offer_list:
        print("No hay ofertas actuales. Genera nuevas ofertas con 'Generar ofertas'.")
        return
    print("\n--- Ofertas de pelea disponibles ---")
    for i, offer in enumerate(current_offer_list, 1):
        opp = offer["opponent"]
        print(f"\nOferta {i}: vs {opp['name']} ({opp['country']})")
        print(f"  Fecha: {offer['fight_date'].strftime('%A, %d %B %Y')}, Lugar: {offer['place']}")
        print(f"  Peso estimado: {opp['weight']} kg, Altura: {opp['height']} m, Envergadura: {opp['reach']} m")
        print(f"  Record: {opp['wins']}–{opp['losses']}")
        # imprimir resumen de stats (promedio y 3 stats clave)
        svals = list(opp["stats"].items())
        top3 = sorted(svals, key=lambda x: x[1], reverse=True)[:5]
        print("  Stats (muestra): " + ", ".join([f"{k}:{v}" for k, v in top3[:5]]))
        print(f"  Pago base: ${offer['payout']}, Bonuses: {offer['bonuses']}")
    print("\nElige una oferta para ver más o aceptarla (número), o 0 para volver.")

def accept_offer_menu():
    global scheduled_fight, current_offer_list
    if not current_offer_list:
        print("No hay ofertas para aceptar.")
        return
    show_offers()
    try:
        choice = int(input("Número de oferta a aceptar (0 volver): "))
    except ValueError:
        print("Debes introducir un número válido.")
        return
    if choice == 0:
        return
    if 1 <= choice <= len(current_offer_list):
        offer = current_offer_list[choice-1]
        # comprobar fecha mínima: el jugador debe tener mínimo 7 días antes o decidir camp
        min_days_needed = 7
        days_until = (offer["fight_date"] - calendar.current_date).days
        print(f"Días hasta la pelea: {days_until}")
        confirm = input("Aceptar oferta y programar la pelea? (s/n): ").lower()
        if confirm != "s":
            print("Oferta no aceptada.")
            return
        # programar pelea
        scheduled_fight = {
            "opponent": offer["opponent"],
            "fight_date": offer["fight_date"],
            "place": offer["place"],
            "payout": offer["payout"],
            "bonuses": offer["bonuses"],
            "accepted_on": calendar.current_date
        }
        # eliminar la oferta aceptada
        current_offer_list.pop(choice-1)
        print(f"Pelea programada vs {scheduled_fight['opponent']['name']} el {scheduled_fight['fight_date'].strftime('%A, %d %B %Y')}")
    else:
        print("Opción inválida.")

# ---------------------------
# Training camp, cortar peso y preparar
# ---------------------------
def fight_camp(days=14, do_weight_cut=True):
    if fighter is None:
        print("Crea un luchador primero.")
        return
    print(f"\nIniciando fight camp de {days} días.")
    # se permite hacer solo si hay una pelea programada
    if not scheduled_fight:
        print("No hay pelea programada.")
        return
    # simulamos actividades diarias del camp: cada día avanza, reduce semana de actividad contadores, etc.
    for d in range(days):
        # permitir máximo 2 entrenamientos por semana y otras actividades si quieres — aquí solo avanzamos
        advance_day(1)
    # Weight cut simplificado: si se corta peso, ajustar peso ligeramente hacia límite de categoría
    if do_weight_cut:
        opponent_w = scheduled_fight["opponent"]["weight"]
        player_w_before = getattr(fighter, "weight", None)
        # intentar igualar peso del oponente si necesario
        if player_w_before is not None:
            # simular corte: restar entre 0.5 y 4 kg
            cut = round(random.uniform(0.5, 4.0), 1)
            fighter.weight = max(52.0, round(player_w_before - cut, 1))
            print(f"Corte de peso realizado: -{cut} kg (peso actual: {fighter.weight} kg)")
    print("Campamento finalizado.")

# ---------------------------
# Simulación de pelea
# ---------------------------
def simulate_fight():
    global fans, popularity, money, morale, scheduled_fight, last_fight_date
    if not scheduled_fight:
        print("No hay pelea programada.")
        return
    # extraer
    opp = scheduled_fight["opponent"]
    fight_date = scheduled_fight["fight_date"]
    if calendar.current_date < fight_date:
        print("La pelea aún no ha llegado. Avanza días hasta la fecha o cambia la fecha.")
        return
    print(f"\nLlegó el día de la pelea: {fight_date.strftime('%A, %d %B %Y')}")
    # obtener stats dict del jugador y del rival
    player_stats = get_player_stats_dict(fighter)
    opp_stats = opp["stats"]
    # sumar totales
    player_total = sum(player_stats.values()) * (1 + (morale - 50)/100.0)
    opp_total = sum(opp_stats.values()) * random.uniform(0.9, 1.1)
    win_prob = player_total / (player_total + opp_total)
    roll = random.random()
    # resultado
    if roll < win_prob:
        # victoria
        methods = ["KO", "Sumisión", "Decisión Unánime", "Decisión Dividida"]
        # pesos: KO y decision unánime más probables si player es claramente mejor
        diff = player_total - opp_total
        if diff > 100:
            weights = [40, 20, 30, 10]
        elif diff > 20:
            weights = [30, 20, 40, 10]
        else:
            weights = [20, 15, 50, 15]
        method = random.choices(methods, weights=weights)[0]
        print(f"Victoria por {method} contra {opp['name']}")
        # morale
        morale += random.randint(10, 20)
        if morale > 100: morale = 100
        # fans and popularity gains
        if method == "KO":
            gf = random.randint(50, 200)
            gp = random.randint(25, 100)
        elif method == "Sumisión":
            gf = random.randint(25, 150)
            gp = random.randint(15, 75)
        elif method == "Decisión Unánime":
            gf = random.randint(12, 75)
            gp = random.randint(5, 50)
        else:  # dividida
            gf = random.randint(5, 35)
            gp = random.randint(2, 25)
        # adjust by promoter scale
        promoter_scale = 1.0
        if has_promoter and isinstance(has_promoter, dict):
            promoter_scale += (has_promoter.get("reputation", 50)-50)/100.0
        gf = int(gf * promoter_scale)
        gp = int(gp * promoter_scale)
        fans += gf
        popularity += gp
        money += scheduled_fight.get("payout", 0)
        print(f"Ganaste {gf} fans y {gp} de popularidad. Pago: ${scheduled_fight.get('payout',0)}")
        # schedule next offer window: 1-30 días
        next_offer_after = random.randint(1, 30)
    else:
        # derrota
        methods = ["KO","Sumisión","Decisión Unánime","Decisión Dividida"]
        method = random.choice(methods)
        print(f"Derrota por {method} contra {opp['name']}")
        morale -= random.randint(15, 30)
        if morale < 0: morale = 0
        # fans/popularity loss
        if method == "KO":
            lf = random.randint(20, 100)
            lp = random.randint(10, 50)
        elif method == "Sumisión":
            lf = random.randint(10, 80)
            lp = random.randint(8, 40)
        elif method == "Decisión Unánime":
            lf = random.randint(5, 40)
            lp = random.randint(3, 30)
        else:
            lf = random.randint(2, 25)
            lp = random.randint(1, 20)
        # scale
        promoter_scale = 1.0
        if has_promoter and isinstance(has_promoter, dict):
            promoter_scale += (has_promoter.get("reputation", 50)-50)/100.0
        lf = int(lf * promoter_scale)
        lp = int(lp * promoter_scale)
        fans = max(0, fans - lf)
        popularity = max(0, popularity - lp)
        print(f"Perdiste {lf} fans y {lp} de popularidad.")
        # schedule next offer: 30-75 días
        next_offer_after = random.randint(30, 75)
    # marcar last fight date y limpiar scheduled_fight
    last_fight_date = calendar.current_date
    scheduled_fight = None
    # generar próxima oferta automática después de next_offer_after días (no inmediata, queda para generar)
    # guardamos una "cola" simple: programar que al avanzar days se habilite botón para generar ofertas
    # implementamos creando una oferta pendiente con fecha mínima
    # aquí simplemente informamos al jugador
    print(f"La próxima oferta se podrá ofrecer en aproximadamente {next_offer_after} días según el resultado.")
    return next_offer_after

# ---------------------------
# Menú específico de peleas
# ---------------------------
def fights_menu():
    while True:
        print("\n--- Gestión de Peleas ---")
        print(f"\nFecha actual: {calendar.get_day_string()}")
        print("1) Generar 3 ofertas de pelea")
        print("2) Ver ofertas disponibles")
        print("3) Aceptar una oferta / programar pelea")
        print("4) Ver pelea programada")
        print("5) Iniciar campamento de entrenamiento para pelea programada")
        print("6) Avanzar días hasta la pelea (simular paso del tiempo)")
        print("7) Simular pelea ahora (si la fecha coincide)")
        print("8) Volver al menú principal")
        choice = input("Elige una opción: ")
        if choice == "1":
            create_offers()
        elif choice == "2":
            show_offers()
        elif choice == "3":
            accept_offer_menu()
        elif choice == "4":
            if scheduled_fight:
                opp = scheduled_fight["opponent"]
                print(f"Pelea programada vs {opp['name']} el {scheduled_fight['fight_date'].strftime('%A, %d %B %Y')} en {scheduled_fight['place']}")
            else:
                print("No hay pelea programada.")
        elif choice == "5":
            if not scheduled_fight:
                print("No hay pelea programada.")
            else:
                try:
                    days = int(input("Días de camp (recomendado 14): ") or 14)
                except ValueError:
                    days = 14
                fight_camp(days=days, do_weight_cut=True)
        elif choice == "6":
            if not scheduled_fight:
                print("No hay pelea programada.")
            else:
                # avanzar hasta la fecha de la pelea (o preguntar cuantos días)
                target = scheduled_fight["fight_date"]
                diff = (target - calendar.current_date).days
                if diff <= 0:
                    print("La fecha ya ha llegado o pasado.")
                else:
                    print(f"Faltan {diff} días para la pelea.")
                    advance = input(f"¿Avanzar {diff} días hasta la pelea? (s/n): ").lower()
                    if advance == "s":
                        advance_day(diff)
        elif choice == "7":
            simulate_fight()
        elif choice == "8":
            break
        else:
            print("Opción inválida")

# ---------------------------
# Resto de tu código original (finanzas, actividades, entrenamiento, menú)
# He mantenido tus funciones previas e integré las nuevas arriba.
# ---------------------------

# Funciones financieras existentes
def add_income(amount, source=""):
    global money, weekly_income
    money += amount
    weekly_income += amount
    print(f"Ingreso: ${amount} ({source}). Total: ${money}")

def add_expense(amount, reason=""):
    global money, weekly_expenses
    money -= amount
    weekly_expenses += amount
    print(f"Gasto: ${amount} ({reason}). Total: ${money}")

def show_weekly_balance():
    global weekly_income, weekly_expenses, weekly_activity_count
    print("\n--- Balance Semanal ---")
    print(f"Ingresos: ${weekly_income}")
    print(f"Gastos: ${weekly_expenses}")
    print(f"Balance neto: ${weekly_income - weekly_expenses}")
    weekly_income = 0
    weekly_expenses = 0
    for key in weekly_activity_count:
        weekly_activity_count[key] = 0

# Crear luchador básico (con selección de 3 stats y firma con promotora)
def create_fighter_basic():
    global fighter, has_promoter
    name = input("Nombre: ") or "Fighter"
    surname = input("Apellido: ") or "Desconocido"
    nationality = input("Nacionalidad: ") or "Desconocida"
    weight = float(input("Peso (kg): ") or 70)
    height = float(input("Altura (m): ") or 1.75)
    reach = float(input("Envergadura (m): ") or 1.75)
    weight_class = get_weight_class(weight)
    fighter = Fighter(name + " " + surname, nationality, weight, height, reach)
    fighter.weight_class = weight_class

    print("\nSelecciona 3 estadísticas a potenciar inicialmente (elige por número):")
    for i, stat in enumerate(display_stats, 1):
        print(f"{i}) {stat}")
    chosen_indices = set()
    while len(chosen_indices) < 3:
        try:
            choice = int(input(f"Opción {len(chosen_indices)+1}: "))
            if 1 <= choice <= len(display_stats):
                chosen_indices.add(choice-1)
            else:
                print("Número inválido.")
        except ValueError:
            print("Debes ingresar un número válido.")
    # Asignar stats a objeto Fighter: intentamos usar atributos existentes; si no existe, creamos dict .stats
    # Preferimos dejar la implementación mínima: si Fighter tiene atributos, los rellenamos; si no, guardamos en fighter.stats
    if not hasattr(fighter, "stats"):
        fighter.stats = {}
    for i, stat in enumerate(display_stats):
        if i in chosen_indices:
            val = random.randint(70, 85)
        else:
            val = random.randint(50, 70)
        # tratar de escribir en atributo si existe alguna forma
        written = False
        for attr in _display_to_attrs[stat]:
            if hasattr(fighter, attr):
                try:
                    setattr(fighter, attr, val)
                    written = True
                    break
                except:
                    pass
        if not written:
            fighter.stats[stat] = val
    print("¡Estadísticas asignadas!")

    promoters = [
        {"name": "Ribeira Fighting Club", "reputation": 30, "income_bonus": 0.5},
        {"name": "Climent Club SdC", "reputation": 50, "income_bonus": 1.0},
        {"name": "Climent Club", "reputation": 70, "income_bonus": 1.5}
    ]
    print("\nOfertas de promotoras locales disponibles:")
    for i, p in enumerate(promoters, 1):
        print(f"{i}) {p['name']} (Reputación: {p['reputation']}, Bonus ingresos: x{p['income_bonus']})")
    while True:
        try:
            choice = int(input("Elige una promotora: "))
            if 1 <= choice <= len(promoters):
                has_promoter = promoters[choice-1]
                print(f"Has firmado con {has_promoter['name']}!")
                break
            else:
                print("Opción inválida.")
        except ValueError:
            print("Debes ingresar un número válido.")
    print("¡Luchador creado!")
    print(f"Categoría de peso: {weight_class}")
    advance_day(0)

# Mostrar luchador (usa fighter.show_stats si existe)
def show_fighter():
    global fans, popularity, money, morale
    if fighter is None:
        print("No hay luchador creado aún.")
        return
    try:
        fighter.show_stats()
    except:
        # si no existe, intentar mostrar .stats
        if hasattr(fighter, "stats"):
            print("\n--- ESTADÍSTICAS ---")
            for k, v in fighter.stats.items():
                print(f"{k}: {v}")
    print(f"\n--- ESTADO DEL JUGADOR ---")
    print(f"Dinero: ${money}, Fans: {fans}, Popularidad: {popularity}, Moral: {morale}%")

# Entrenamiento (mantengo tu lógica)
def training():
    global weekly_training_count
    if fighter is None:
        print("No hay luchador creado aún.")
        return
    if weekly_training_count >= 2:
        print("Ya has entrenado 2 veces esta semana.")
        return
    print("\nSelecciona la estadística a entrenar:")
    for i, stat in enumerate(display_stats, 1):
        print(f"{i}) {stat}")
    try:
        choice = int(input("Opción: "))
        if 1 <= choice <= len(display_stats):
            selected_stat = display_stats[choice-1]
            # aplicar método train si existe
            try:
                increase = fighter.train(selected_stat, coach_focus)
            except:
                # fallback: si fighter.stats existe, modificar
                if hasattr(fighter, "stats"):
                    inc_roll = random.randint(0,3)
                    old = fighter.stats.get(selected_stat, 50)
                    fighter.stats[selected_stat] = min(99999999, old + inc_roll)
                    increase = inc_roll
                else:
                    increase = 0
            print(f"{selected_stat} mejoró en {increase} puntos")
            weekly_training_count += 1
            weekly_activity_count["Entrenamiento"] += 1
            advance_day(1)
        else:
            print("Opción inválida")
    except ValueError:
        print("Debes ingresar un número válido")

# Actividades (mantengo tu estructura y efectos)
def increase_popularity(amount):
    global popularity
    popularity += int(amount)
    print(f"Popularidad aumentada en {amount}. Total: {popularity}")

def earn_money(amount):
    add_income(amount, "Evento")

def gain_fans(amount):
    global fans
    fans += int(amount)
    print(f"Has ganado {amount} fans. Total: {fans}")

def adjust_morale(result_type):
    global morale
    if result_type == "victory":
        morale += random.randint(10, 20)
    elif result_type == "defeat":
        morale -= random.randint(15, 30)
    elif result_type == "negative":
        morale -= random.randint(5, 15)
    if morale > 100: morale = 100
    if morale < 0: morale = 0
    print(f"Moral ajustada ({result_type}): {morale}%")

activities = {
    "Entrenamiento": {"max_weekly": 2, "days": 1},
    "Evento Popularidad": {"max_weekly": 1, "days": 3, "effect": lambda: increase_popularity(5)},
    "Evento Finanzas": {"max_weekly": 1, "days": 3, "requires_promoter": True, "effect": lambda: add_income(200, "Evento Finanzas")},
    "Sesión Medios / Entrevistas": {"max_weekly": 1, "days": 2, "effect": lambda: increase_popularity(3)},
    "Actividad Fans": {"max_weekly": 1, "days": 2, "effect": lambda: gain_fans(50)},
    "Sparring Especial": {"max_monthly": 1, "days": 1},
    "Viaje Promocional": {"max_biweekly": 1, "days": 5, "requires_promoter": True, "effect": lambda: increase_popularity(7)},
    "Día Libre": {"days": 1}
}

def perform_activity(activity_name):
    global weekly_activity_count, monthly_activity_count, biweekly_activity_count, has_promoter
    if activity_name not in activities:
        print("Actividad inválida")
        return
    act = activities[activity_name]
    if "max_weekly" in act and weekly_activity_count.get(activity_name, 0) >= act["max_weekly"]:
        print(f"Ya has realizado {activity_name} el máximo permitido esta semana.")
        return
    if "max_monthly" in act and monthly_activity_count.get(activity_name, 0) >= act["max_monthly"]:
        print(f"Ya has realizado {activity_name} el máximo permitido este mes.")
        return
    if "max_biweekly" in act and biweekly_activity_count.get(activity_name, 0) >= act["max_biweekly"]:
        print(f"Ya has realizado {activity_name} el máximo permitido cada 2 semanas.")
        return
    if act.get("requires_promoter") and not has_promoter:
        print(f"Necesitas tener promotora para realizar {activity_name}.")
        return
    if "effect" in act:
        act["effect"]()
    advance_day(act["days"])
    if "max_weekly" in act:
        weekly_activity_count[activity_name] = weekly_activity_count.get(activity_name, 0) + 1
    if "max_monthly" in act:
        monthly_activity_count[activity_name] = monthly_activity_count.get(activity_name, 0) + 1
    if "max_biweekly" in act:
        biweekly_activity_count[activity_name] = biweekly_activity_count.get(activity_name, 0) + 1

def activities_menu():
    print("\n--- Actividades ---")
    print(f"\nFecha actual: {calendar.get_day_string()}")
    for i, act in enumerate(activities.keys(), 1):
        print(f"{i}) {act}")
    print(f"{len(activities)+1}) Ver balance semanal")
    choice = input("Elige una actividad: ")
    try:
        choice = int(choice)
        if 1 <= choice <= len(activities):
            perform_activity(list(activities.keys())[choice-1])
        elif choice == len(activities)+1:
            show_weekly_balance()
        else:
            print("Opción inválida")
    except ValueError:
        print("Debes ingresar un número válido")

# ---------------------------
# Menú principal integrando gestión de peleas
# ---------------------------
def main_menu():
    while True:
        print(f"\nFecha actual: {calendar.get_day_string()}")
        print("\n--- MMA Simulator ---")
        print("1) Crear luchador y firmar por una promotora")
        print("2) Mostrar luchador")
        print("3) Entrenar luchador")
        print("4) Actividades Semanales")
        print("5) Gestión de Peleas (ofertas / camp / simular)")
        print("6) Salir")
        choice = input("Elige una opción: ")
        if choice == "1":
            create_fighter_basic()
        elif choice == "2":
            show_fighter()
        elif choice == "3":
            training()
        elif choice == "4":
            activities_menu()
        elif choice == "5":
            fights_menu()
        elif choice == "6":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main_menu()
