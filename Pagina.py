

from dash import dash, Output,Input,dcc, html
import dash_bootstrap_components as dbc
import time
import pandas as pd
import math


app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP
    ]
)


body_menu = html.Div([
    html.Br(),html.Br(),
    dbc.Row(
        [
            dbc.Col(width=1),
            dbc.Col(dbc.Card(
                dbc.CardBody([

                    dbc.Row([
                        dbc.Col([
                            dbc.Card([
                                dbc.CardHeader(html.H4("Mensaje", className="ltP1_navbar")),
                                dbc.CardBody(
                                    html.Div(
                                        [
                                            dbc.Input(placeholder="Ingresar mensaje ...", type="text",id="txt-input",disabled = False),
                                            dbc.FormText("Escriba el mensaje que desea calcular con el método Huffman."),
                                            html.Hr(),
                                            dbc.Row([
                                                dbc.Col([
                                                    dbc.Button("Calcular", id='btnOk', outline=True, disabled = False, color="success", className="me-1"),
                                                ]),
                                                dbc.Col([
                                                    dbc.Button("Reiniciar", id='btnR', outline=True, disabled=True, color="danger", className="me-1"),
                                                ]),
                                            ])
                                        ]
                                    )
                                )
                            ],color='white')
                        ],width=6),
                        dbc.Col(width=3),
                        dbc.Col([
                            dbc.Card([
                                dbc.CardHeader(html.H4("Probabilidades", className="ltP1_navbar"),),
                                dbc.CardBody(
                                    [
                                        dbc.Spinner(html.Div(id="prob"),color="light",),
                                    ]   
                                )
                            ],color='info')
                        ])
                    ]),
                    html.Hr(),
                    dbc.Row(
                        [
                            dbc.Card([
                                dbc.CardHeader(html.H4("Resultados HUFFMAN", className="ltP1_navbar"),),
                                dbc.CardBody(
                                    [
                                        html.Br(),
                                        dbc.Spinner(html.Div(id="data"),color="light"),
                                        html.Br()
                                    ]   
                                )
                            ],color='secondary')
                        ]
                    ),
                    dbc.Row()
                    


                ]),color='dark'),
            ),
            dbc.Col(width=1),
        ]
    ),
    html.Br(),html.Br()
])


navbar = html.Div(
    dbc.Navbar(
        dbc.Container([
            dbc.Row(
                [
                    dbc.Col(
                        html.A([
                            dbc.Row([
                                dbc.Col(
                                    html.Img(src='/assets/UD/Logo.png',height='85px')
                                ),
                            ],
                            align='center',justify='start'),
                        ],
                        href="https://www.udistrital.edu.co/inicio"),
                        width=4
                    ),
                    dbc.Col(width=1),
                    dbc.Col(
                        html.H2("CODIFICACIÓN HUFFMAN",className='ltP1_navbar'),
                        width=7
                    )
                ],
                justify='start',
                align='center'
            )
            
        ],className="navbar_class")
    )
)

content = html.Div(body_menu, className="body")

info = html.Div(
    dbc.Row(
        dbc.Row(
            [   
                dbc.Col(width=1),
                dbc.Col(
                    [
                        html.Br(),
                        html.P("Trabajo realizado por:",className='ltP1_info'),
                        html.Hr(className='ltP1_info'),
                        dbc.Row(
                            [
                                dbc.Col(
                                    [
                                        html.P("Jhonattan González Ulloa",className='ltP2_info'),
                                        html.P("Leider Alfonso Cordero",className='ltP2_info'),
                                        html.P("Michael Daniel Coy Barrera",className='ltP2_info'),
                                    ]
                                ),
                                dbc.Col(
                                    [
                                        html.P("cód. 20232373034",className='ltP2_info'),
                                        html.P("cód. 20232373013",className='ltP2_info'),
                                        html.P("cód. 20232373015",className='ltP2_info'),
                                    ]
                                ),
                            ],
                            align='start'
                        ),
                        html.Br()
                    ],
                ),
                dbc.Col(width=1),
                dbc.Col(
                    [
                        html.Br(),
                        html.P("Teoría de la Información",className='ltP1_info'),
                        html.Hr(className='ltP1_info'),
                        html.P("Hermes Javier Eslava",className='ltP2_info'),
                        html.Hr(className='ltP1_info'),
                        html.P("Ingeniería en Telecomunicaciones",className='ltP2_info'),
                        html.Br()
                    ],
                ),
                dbc.Col(width=1),
            ]
        )
    ),
    className='info_tab'
)

app.layout = dbc.Container([
    html.Div([
        dcc.Location(id="url",pathname="/PG"),
        navbar,
        content,
        info
    ],className="body",
    )
],fluid=True
)


Probabilidades  =   html.Div()
Proceso         =   html.Div()

def calcular(palabra):
    global Probabilidades
    global Proceso
    letras_dic = dict()  
    contador = 0 
    value = []
    values=[]
    key = []
    longitud= int(len(palabra))
    for letra in palabra: 
            if letra in letras_dic: 
                if letras_dic[letra] == 1: 
                    contador += 1 
                letras_dic[letra] += 1 
            else:
                letras_dic[letra] = 1 
    vector_ordenado = dict(sorted(letras_dic.items(), key=lambda x: x[1], reverse=True))
    i=0
         
    datas=[]
    for key, value in vector_ordenado.items():
        values= float(value)/(longitud)
        datas.append([i,key,'',round(values,5),0])
        i+=1

    tamaño = len(datas)
    P=[]
    for i in range(tamaño):
        letra = datas[i][1]
        valor = int(float(datas[i][3])*100)
        P.append(html.H5([letra+" : "+str(valor)+" %"],className="letterP1"))
 
    Probabilidades  =   dbc.Row(P,justify='center',align='center')

    ## Calcular las probabilidades de huffman
            ## Calcular la cantidad de iteraciones
 
    iteracion = tamaño - 2
    flag=True
    count=0
    huffman=[]
    huffman.append(datas)
    count-=1
    values=0
    for c in range(iteracion):
                
                values=float(huffman[c][count][3])+float(huffman[c][count-1][3])
                
                t=tamaño-c-1
                corrimiento=0
                datasNew=[]
                for z in range(t):
                    if float(huffman[c][z][3]) <= values :
                        datasNew.append([tamaño+c,"",'',round(values,5),huffman[c][count-1][0]])
                        values=0
                        corrimiento+=1
                    else :
                        datasNew.append(huffman[c][z-corrimiento])
                
                huffman.append(datasNew)         

    probabs_df=[]

   
    for d in range(len(huffman[0])):
        counter = 0
        probabs_df.append([])
        for b in range(len(huffman)):
            if d>=(len(huffman[b])):
                probabs_df[d].append('')
            else:
                probabs_df[d].append(huffman[b][d][3])
            

    df = pd.DataFrame(probabs_df)

    table = dbc.Table.from_dataframe(df, striped=True, bordered=True, hover=True)

    probabs = dbc.Card([
                                dbc.CardHeader(html.H4("Tabla de Huffman de probabilidades:", className="ltP1_navbar"),),
                                dbc.CardBody(
                                    [
                                        table
                                    ]   
                                )
                            ],color="success", outline=True)
    ## Asignacion BITS


    count=-1
    b0='0'
    b1='1'
    huffman[count][-1][2]=b1
    huffman[count][-2][2]=b0

    for d in range(len(huffman)):#2 count-3
        for b in range(len(huffman[count])):#4
            if (count*-1)<len(huffman):
                if  huffman[count][b][4] == huffman[count-1][-2][0]:
                    huffman[count-1][-2][2] = huffman[count][b][2] + b0
                    huffman[count-1][-1][2] = huffman[count][b][2] + b1
        count-=1        
    print("")
    print(huffman)  


    tabla_data=[]
    Mensaje=0
    Probabilidad=0
    Codigo=0
    Longitud=0
    Entropia=0

    for h in range(len(huffman[0])):
        P=round(huffman[0][h][3],5)
        T=len(huffman[0][h][2])
        L=round(P*(T),5)
        H=round(P*math.log2(1/P),5)
        
        

        Mensaje=huffman[0][h][1]
        Probabilidad=P
        Codigo=huffman[0][h][2]
        Longitud=L
        Entropia=H
        lista=[Mensaje,Probabilidad,Codigo,Longitud,Entropia]
        tabla_data.append(lista)
    MSJ=[]
    PRB=[]
    COD=[]
    LNG=[]
    ENT=[]
    for i in range(len(tabla_data)):
        
            MSJ.append(tabla_data[i][0])
            PRB.append(tabla_data[i][1])
            COD.append(tabla_data[i][2])
            LNG.append(tabla_data[i][3])
            ENT.append(tabla_data[i][4])
        
    dataList=[MSJ,PRB,COD,LNG,ENT]   
        
    print(tabla_data)
    Keylist=["Mensaje","Probabilidad","Codigo","Longitud","Entropia"]
    
    dict_from_list = dict(zip(Keylist, dataList))
    print(dict_from_list)
    
    
    L_Total = round(sum(dataList[3]),4)
    H_Total = round(sum(dataList[4]),4)

    Eficiencia=round((H_Total/L_Total),4)

    Eficiencia = Eficiencia * 100

    MSG_COD = ''
    for i in palabra:
        for z in range(len(huffman[0])):
            if huffman[0][z][1]==i:
                MSG_COD = MSG_COD+huffman[0][z][2]
        
    

    df = pd.DataFrame(probabs_df)
    table = dbc.Table.from_dataframe(df, striped=True, bordered=True, hover=True)
    probabs = dbc.Card([dbc.CardHeader(html.H4("Tabla de Huffman de probabilidades", className="ltP1_navbar"),),dbc.CardBody([table])],color="success", outline=True)
    
    
    df2 = pd.DataFrame(dict_from_list)
    table = dbc.Table.from_dataframe(df2, striped=True, bordered=True, hover=True)
    huff_table = dbc.Card([dbc.CardHeader(html.H4("Tabla de Huffman", className="ltP1_navbar"),),dbc.CardBody([table])],color="success", outline=True)


    
    Proceso = html.Div([
        probabs,
        html.Br(),
        huff_table,
        html.Br(),
        dbc.Row([
            dbc.Col(width=1),
            dbc.Col([
                dbc.Card([dbc.CardHeader(html.H4("Longitud Promedio", className="ltP1_navbar"),),dbc.CardBody(html.H6(L_Total,className='letterP1'))],class_name='cardcolor')
            ]),
            dbc.Col(width=1),
            dbc.Col([
                dbc.Card([dbc.CardHeader(html.H4("Entropia Total", className="ltP1_navbar"),),dbc.CardBody(html.H6(H_Total,className='letterP1'))],class_name='cardcolor')
            ]),
            dbc.Col(width=1),
            dbc.Col([
                 dbc.Card([dbc.CardHeader(html.H4("Eficiencia de Codificación", className="ltP1_navbar"),),dbc.CardBody(html.H6([str(Eficiencia)+" %"],className='letterP1'))],class_name='cardcolor2')
            ]),
            dbc.Col(width=1)
        ]),
        html.Br(),
        dbc.Row([
            dbc.Col(width=2),
            dbc.Col([
                dbc.Card([dbc.CardHeader(html.H4("Mensaje Codificado", className="ltP1_navbar"),),dbc.CardBody(html.H6(MSG_COD,className='letterP1'))],class_name='cardcolor')
            ]),
            dbc.Col(width=2),
            
        ])
    ])
         




loading_spinner = html.Div(
    [
        dbc.Button("Load", id="loading-button", n_clicks=0),
        dbc.Spinner(html.Div(id="loading-output")),
    ]
)




@app.callback(
    [
        Output("txt-input", "disabled"),
        Output("btnOk", "n_clicks"), 
        Output("btnOk", "disabled"),
        Output("btnR", "n_clicks"), 
        Output("btnR", "disabled"),
        Output("prob", "children"),
        Output("data", "children")
    ],
    [
        Input("btnOk", "n_clicks"),
        Input("btnR", "n_clicks"),
        Input("txt-input", "value")
    ]
)
def on(nOk,nR,value):
    time.sleep(1)
    global Probabilidades
    global Proceso

    print(nOk)
    print(nR)
    print(value)
    if nOk is not None:
        nOk = None
        calcular(value)
        return(True,None,True,None,False,Probabilidades,Proceso)
    elif nR is not None:
        nR = None
        Probabilidades  =   html.Div()
        Proceso         =   html.Div()
        return(False,None,False,None,True,Probabilidades,Proceso)
    else:
        Probabilidades  =   html.Div()
        Proceso         =   html.Div()
        return(False,None,False,None,True,Probabilidades,Proceso)
    #if n is None:
    #    return "Not clicked."
    #else:
    #    return f"Clicked {n} times."



## Run 
if __name__ == "__main__":
    app.run_server(port=7818)
