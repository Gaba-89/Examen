#Algoritmo genético para funciones en 3d
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
#import plotly.io as pio
#pio.renderers.default='browser'

random.seed(0) #semilla para hacer pruebas
'''
def cruzamiento(padre1x, padre2x, padre1y, padre2y):
    
    point1 = 2
    point2 = 4
    
    hijo1x = padre1x[:point1] + padre2x[point1:point2] + padre1x[point2:]
    hijo2x = padre2x[:point1] + padre1x[point1:point2] + padre2x[point2:]
    
    hijo1y = padre1y[:point1] + padre2y[point1:point2] + padre1y[point2:]
    hijo2y = padre2y[:point1] + padre1y[point1:point2] + padre2y[point2:]
    
    return hijo1x, hijo2x, hijo1y, hijo2y
#'''

'''
def cruzamiento(padre1x, padre2x, padre1y, padre2y):
    
    point1 = 3
    
    hijo1x = padre1x[:point1] + padre2x[point1:]
    hijo2x = padre2x[:point1] + padre1x[point1:]
    
    hijo1y = padre1y[:point1] + padre2y[point1:]
    hijo2y = padre2y[:point1] + padre1y[point1:]
    
    return hijo1x, hijo2x, hijo1y, hijo2y
#'''

#'''
def cruzamiento(padre1x, padre2x, padre1y, padre2y):
    hijo1x=''
    hijo2x=''
    hijo1y=''
    hijo2y=''
    
    secuencia = []
    for i in range(Num_cromo*2):
        secuencia.append(random.randint(0, 1))
    
    j=0
    
    
    for i in range(len(secuencia)//2):
        if secuencia[i] == 1:
            hijo1x = hijo1x + padre1x[j]
            hijo2x = hijo2x + padre2x[j]
        else:
            hijo1x = hijo1x + padre2x[j]
            hijo2x = hijo2x + padre1x[j]
        j+=1
        
    j=0
    for i in range(len(secuencia)//2):
        if secuencia[i + len(secuencia)//2] == 1:
            hijo1y = hijo1y + padre1y[j]
            hijo2y = hijo2y + padre2y[j]
        else:
            hijo1y = hijo1y + padre2y[j]
            hijo2y = hijo2y + padre1y[j]
        j+=1


    return hijo1x, hijo2x, hijo1y, hijo2y
#'''

def Elitismo(pob,new_pob):

    family_three = pd.concat([pob, new_pob]).reset_index(drop=True)
    family_three = family_three.sort_values(by='eval',ascending=True).reset_index(drop=True)
    family_three = family_three.drop(family_three.index[len(pob):len(family_three)+1])
    best_bin = [family_three['binx'].tolist(), family_three['biny'].tolist()]
    
    return best_bin, family_three


def rank(binx, biny):
    new_pob = []
    i = 0
    while(len(binx) > i):
        hijo1x, hijo2x, hijo1y, hijo2y =  cruzamiento(binx[i],binx[i+1], biny[i],biny[i+1])
        new_pob.append((hijo1x,hijo1y))
        new_pob.append((hijo2x,hijo2y))
        i+= 2 
    return new_pob


def tournament(binx, biny):
    new_pob = []
    i = 0
    while(len(binx) > i):
        hijo1x, hijo2x, hijo1y, hijo2y =  cruzamiento(binx[i],binx[len(binx)-1-i], biny[i],biny[len(binx)-1-i])
        new_pob.append((hijo1x,hijo1y))
        new_pob.append((hijo2x,hijo2y))
        i+= 2 
        
    return new_pob

def fitness(xy):
    x = xy[0]
    y = xy[1]
    
    a = 20
    b = 0.2
    c = 2*np.pi
    return -a*np.exp(-b * np.sqrt((0.5 * ( x**2 + y**2)))) + a + np.exp(1) - np.exp( (0.5 * (np.cos(c*x) + np.cos(c*y))) )

def Normalize(xlist, min_value, max_value, x_min, x_max):
    a=[]
    for i in xlist:
        a.append(((i[0] - x_min) / (x_max - x_min) * (max_value - min_value) + min_value , (i[1] - x_min) / (x_max - x_min) * (max_value - min_value) + min_value))
    return a

def f(x, y):
    a = 20
    b = 0.2
    c = 2*np.pi
    return -a*np.exp(-b * np.sqrt((0.5 * ( x**2 + y**2)))) + a + np.exp(1) - np.exp( (0.5 * (np.cos(c*x) + np.cos(c*y))) )

def Graph_1(val_xy, val_z):
    val_z = []
    val_x = [i[0] for i in val_xy]
    val_y = [i[1] for i in val_xy]
    for i in range(0,len(val_x)):
        val_z.append(f(val_x[i], val_y[i])) 
    res = 800
    x = np.linspace(-15, 30, res)
    y = np.linspace(-15, 30, res)
    X, Y = np.meshgrid(x, y)
    Z = f(X, Y)
    
    points = go.Scatter3d(
        x=val_x, y=val_y, z=val_z,
        mode='markers',
        marker = dict(size=5, color='red', opacity=0.9, symbol='circle'),
        name='Puntos evaluados'
    )
    
    surf = go.Surface(
        x=X, y=Y, z=Z,
        colorscale='Viridis',
        showscale = True,
        cmin= Z.min(), cmax= Z.max(),
        contours={
            "z": {"show": True, "usecolormap": True, "project": {"z":True}}
        },
        lighting = dict(ambient=0.5, diffuse=0.8, roughness=0.5, specular=0.5, fresnel=0.2),
        lightposition = dict(x=100, y=200, z=0),
        hovertemplate = "x= %{x:.2f}<br>y= %{y:.2f}<br>z= %{z:.3f}<extra></extra>"
        )  

    fig = go.Figure(data=[surf, points])

    fig.update_layout(
        title="Funcion Ackley 3D",
        scene = dict(
            xaxis_title = 'x',
            yaxis_title = 'y',
            zaxis_title = 'f(x,y)',
            aspectmode = 'auto',
            camera = dict(eye=dict(x=1.6, y=1.2, z=0.9))
        ),
        margin = dict(l=0, r=0, b=0, t=50),
        width=900, height=700
    )

    fig.show()


def Data_Sort(bin):
    dec_list = []
    eval_list = []
    for i in range(len(bin)):
        dec = (int(bin[i][0],2), int(bin[i][1],2))
        dec_list.append(dec)
    
    new_data = Normalize(dec_list, x_min, x_max, bin_max, bin_min)
    for j in range(len(new_data)):
        eval_list.append(fitness(new_data[j]))

    Graph_1(new_data, eval_list)

    pob = pd.DataFrame(bin, columns=['binx', 'biny'])
    pob['decx', 'decy'] = new_data
    pob['eval'] = eval_list
    pob = pob.sort_values(by=['eval'], ascending=True).reset_index(drop=True)  

    return pob


Num_cromo = 10
Tam_muestra = 50 
Generaciones = 15

bin_list = []
dec_list = []
eval_list = []
x_min = -15
x_max = 30
y_min = -15
y_max = 30

bin_max = (2 ** Num_cromo) - 1
bin_min = 0

for i in range(Tam_muestra):
    
    binario = (random.choices([0, 1], k= Num_cromo), random.choices([0, 1], k= Num_cromo))
    bin = ((''.join(map(str, binario[0]))), (''.join(map(str, binario[1]))))
    dec = (int(bin[0],2), int(bin[1],2))
    dec_list.append(dec)
    bin_list.append(bin) 
    

new_data = Normalize(dec_list, x_min, x_max, bin_max, bin_min)

for j in range(len(new_data)):
    eval_list.append(fitness(new_data[j]))

#Graph_1(eval_list,new_data)

best_point = []
prom_point = []

pob = pd.DataFrame(bin_list, columns=['binx', 'biny'])
pob['decx', 'decy'] = new_data
pob['eval'] = eval_list


pob = pob.sort_values(by=['eval'], ascending=True).reset_index(drop=True)
best_point.append(max(pob['eval']))
prom_point.append(np.mean(pob['eval']))

for k in range(Generaciones-1):    
    new_bin = rank(pob[['binx', 'biny'][0]], pob[['binx', 'biny'][1]])#cruce
    new_bin = Data_Sort(new_bin)
    new_bin,pob = Elitismo(pob,new_bin)
    best_point.append(pob['eval'][0])
    prom_point.append(np.mean(pob['eval']))
    
plt.plot(best_point, marker='o')
plt.plot(prom_point, marker='x')
plt.show()
