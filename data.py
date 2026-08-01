import pandas as pd
import atmosphere as at

def simulation(altitude_step):
    results = []

    for altitude in range(0, 11501, altitude_step):
        geo_result = at.calculate_geo_properties(altitude)
        results.append(geo_result)

    df = pd.DataFrame(results)

    return df