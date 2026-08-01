import matplotlib.pyplot as plt

def plot_temperature(df):
    plt.plot(
        df["altitude"],
        df["temperature"]
    )
    plt.title("Altitude x Temperatura")
    plt.xlabel("Altitude (m)")
    plt.ylabel("Temperatura (K)")
    plt.grid(True)
    plt.savefig("results/temperature.png")
    plt.show()

def plot_pressure(df):
    plt.semilogy(
        df["altitude"],
        df["pressure"]  
    )
    
    plt.title("Altitude x Pressão")
    plt.xlabel("Altitude (m)")          
    plt.ylabel("Pressão (Pa)")           
    plt.grid(True)
    plt.savefig("results/pressure.png")
    plt.show()

def plot_density(df):
    plt.semilogy(
        df["altitude"],
        df["density"]  
    )
    
    plt.title("Altitude x Densidade")
    plt.xlabel("Altitude (m)")          
    plt.ylabel("Densidade (kg/m³)")           
    plt.grid(True)
    plt.savefig("results/density.png")
    plt.show()

def plot_sound_speed(df):
    plt.plot(
        df["altitude"],
        df["sound_speed"]  
    )
    
    plt.title("Altitude x Vel. do Som")
    plt.xlabel("Altitude (m)")          
    plt.ylabel("Velocidade do Som (m/s)")           
    plt.grid(True)
    plt.savefig("results/sound_speed.png")
    plt.show()

def plot_graphs(df):
    plot_sound_speed(df)
    plot_density(df)
    plot_pressure(df)
    plot_temperature(df)