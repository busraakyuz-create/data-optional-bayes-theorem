weather = [
    "Sunny",
    "Sunny",
    "Rainy",
    "Sunny",
    "Rainy",
    "Cloudy",
    "Cloudy",
    "Sunny",
    "Rainy",
    "Cloudy"
]

play = [
    "Yes",
    "No",
    "Yes",
    "Yes",
    "No",
    "Yes",
    "Yes",
    "No",
    "Yes",
    "Yes"
]
total = len(play)

p_play_yes = play.count("Yes") / total
p_play_no = play.count("No") / total

print("P(Play=Yes) =", p_play_yes)
print("P(Play=No) =", p_play_no)
weather_target = "Sunny"

yes_indices = [
    i for i, p in enumerate(play)
    if p == "Yes"
]

sunny_given_yes = sum(
    weather[i] == weather_target
    for i in yes_indices
)

p_weather_given_yes = (
    sunny_given_yes
    / len(yes_indices)
)

print(
    f"P({weather_target}|Play=Yes)=",
    p_weather_given_yes
)
p_weather = (
    weather.count(weather_target)
    / total
)

print(
    f"P({weather_target})=",
    p_weather
)
posterior = (
    p_weather_given_yes
    * p_play_yes
) / p_weather

print(
    f"P(Play=Yes|{weather_target})=",
    posterior
)
