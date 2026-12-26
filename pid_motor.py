"""Simulacao de controle PID de velocidade de motor DC.
Estudo preparatorio para Engenharia Mecatronica (UNICID, fev/2027).
"""

# Ganhos do controlador (experimente mudar!)
KP, KI, KD = 2.0, 0.8, 0.05
VELOCIDADE_ALVO = 100.0   # rpm
DT = 0.01                 # passo de simulacao (s)
TEMPO_TOTAL = 5.0         # s

# Modelo simplificado do motor: sistema de 1a ordem
TAU = 0.4      # constante de tempo (s)
GANHO = 6.0    # rpm por unidade de tensao aplicada

velocidade = 0.0
integral = 0.0
erro_anterior = 0.0
pico = 0.0

print("tempo(s)  velocidade(rpm)")
passos = int(TEMPO_TOTAL / DT)
for i in range(passos + 1):
    t = i * DT
    erro = VELOCIDADE_ALVO - velocidade
    integral += erro * DT
    derivada = (erro - erro_anterior) / DT
    erro_anterior = erro

    tensao = KP * erro + KI * integral + KD * derivada
    tensao = max(-24.0, min(24.0, tensao))  # saturacao da fonte

    # Dinamica do motor
    velocidade += (GANHO * tensao - velocidade) / TAU * DT
    pico = max(pico, velocidade)

    if i % 25 == 0:
        barra = "#" * int(velocidade / 2)
        print(f"{t:5.2f}    {velocidade:7.1f}  {barra}")

overshoot = max(0.0, (pico - VELOCIDADE_ALVO) / VELOCIDADE_ALVO * 100)
print(f"\nVelocidade final: {velocidade:.1f} rpm (alvo {VELOCIDADE_ALVO:.0f})")
print(f"Overshoot: {overshoot:.1f}%")
