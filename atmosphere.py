import constants as ct
import math 

def calculate_geo_height(alt):
    if 0 <= alt <= 11500:
        geo_height =  (ct.EARTH_RADIUS*alt)/(ct.EARTH_RADIUS+alt)
        return geo_height
    else:
        return None
    
def calculate_temperature(geo_height):
    geo_temp = ct.SEA_LEVEL_TEMPERATURE + (ct.THERMAL_GRADIENT*geo_height)
    return geo_temp

def calculate_pressure(geo_temp):
    geo_presure = ct.SEA_LEVEL_PRESSURE*(geo_temp/ct.SEA_LEVEL_TEMPERATURE)**(-(ct.GRAVITY/(ct.THERMAL_GRADIENT*ct.GAS_CONSTANT)))
    return geo_presure

def calculate_density(geo_presure, geo_temp):
    geo_density = geo_presure/(ct.GAS_CONSTANT*geo_temp)
    return geo_density

def calculate_speed_of_sound(geo_temp):
    calc = ct.GAMMA*ct.GAS_CONSTANT*geo_temp
    sound_speed = math.sqrt(calc)
    return sound_speed

def calculate_geo_properties(alt):
    if 0 <= alt <= 11500:
        geo_height = calculate_geo_height(alt)
        geo_temp = calculate_temperature(geo_height)
        geo_pressure = calculate_pressure(geo_temp)
        geo_density = calculate_density(geo_pressure, geo_temp)
        sound_speed = calculate_speed_of_sound(geo_temp)
    else:
        return None

    return {
        "altitude": geo_height,
        "pressure": geo_pressure,
        "temperature": geo_temp,
        "density": geo_density,
        "sound_speed": sound_speed
    }