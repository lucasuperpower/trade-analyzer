trades = [
    {"entry": "100.5", "exit": "102.0", "qty": 2},
    {"entry": "101.0", "exit": None, "qty": 1},
    {"entry": "99.8", "exit": "98.2", "qty": 3},
    {"entry": "abc", "exit": "100.0", "qty": 1},
    {"entry": "100.0", "exit": "101.5", "qty": 0},
    {"entry": "97.5", "exit": "99.0", "qty": 2}
]
PnL_cumulativo = 0

lista_nuova = []
win = 0
loss = 0
win_rate = 0
eqity = []
lista_pnl = []
max_pnl_cumulativo = 0
diff_max_e_cumulativo = 0
max_dravdown = 0
profitto = 0
perdita = 0


for i in trades:

    entrata = i["entry"]
    uscita = i["exit"]
    quantita = i["qty"]

    try:
        entrata_float = float(entrata)
        uscita_float = float(uscita)

    except (ValueError, TypeError):
        continue

    if quantita <= 0:
        continue

    PnL = (uscita_float - entrata_float) * quantita
    lista_pnl.append(PnL)

    PnL_cumulativo = PnL_cumulativo + PnL
    eqity.append(PnL_cumulativo)
    if PnL_cumulativo >max_pnl_cumulativo:
        max_pnl_cumulativo = PnL_cumulativo
    diff_max_e_cumulativo = max_pnl_cumulativo - PnL_cumulativo
    if diff_max_e_cumulativo > max_dravdown:
        max_dravdown = diff_max_e_cumulativo
    
    



    if PnL >= 0:
        win +=1
        profitto = profitto +PnL
        lista_nuova.append({"entry":entrata_float, 
                            "exit" : uscita_float,
                            "qty" : quantita,
                            "PnL": PnL,
                            "PnL_cumulativo" : PnL_cumulativo,
                            "trade": "gain"
                            })
    else:
        loss +=1
        perdita = perdita +PnL
        lista_nuova.append({"entry":entrata_float, 
                            "exit" : uscita_float,
                            "qty" : quantita,
                            "PnL": PnL,
                            "PnL_cumulativo" : PnL_cumulativo,
                            "trade": "loss"
                            })
        

if perdita != 0:
    profit_factor = profitto/abs(perdita)
else:
    profit_factor = None

win_rate = (win/(win+loss))*100
trade_validi = win + loss
media_pnl = sum(lista_pnl)/trade_validi

risultato = {"lista_nuova": lista_nuova,
             "loss":loss,
             "win_rate": win_rate,
             "max_drowdown" : max_dravdown,
             "profitto": profitto, 
             "perdita": perdita,
              "profit_factor": profit_factor, 
              "trade_validi": trade_validi,
              "media_pnl": media_pnl
             }
    

print (risultato)

    
    
