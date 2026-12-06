class Refugo:
    def __init__(self, peso, causa, operador, macchina, etapa=None):
        self.peso = peso
        self.causa = causa
        self.operador = operador
        self.macchina = macchina
        self.etapa = etapa 

CODICI_SCARTO = {101: "Involucri/Estensibile", 102: "Rotture di bobine in spostamento", 104: "Tagli",
                201: "Cordoni", 202: "Fragilita", 203: "Errore di colore", 204: "Materiale incollato", 
                205: "Difetti di spesore", 206: "Presenza di impurita", 207: "Larghezza sbagliata/Materiale Spolmonato", 
                208: "Materiale Bagnato", 301: "Perdite stampa", 302: "Stampa macchiata", 
                401: "Guasto/settaggio alla saldatrici", 402: "Scarto per prove/lavorazione", 403: "Difetto di saldatura", 
                404: "Pulizia macchina", 405: "Lunghezza sbagliata", 406: "Campionature", 407: "Inceppamenti"}

ETAPAS = {1: "Imballaggio", 2: "Estrusione", 3: "Stampaggio",  4: "Saldatura"}

exemplo_estrusao = Refugo(12.5, causa=104, operador=35, macchina="MB1700", etapa=ETAPAS[104 // 100])
exemplo_saldatura = Refugo(14, causa=407, operador=46, macchina="800BA", etapa=ETAPAS[407 // 100])
print(exemplo_estrusao.causa, exemplo_saldatura.causa, exemplo_saldatura.etapa)