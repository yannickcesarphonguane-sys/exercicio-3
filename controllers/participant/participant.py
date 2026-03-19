"""Sample Webots controller for the square path benchmark."""

from controller import Robot

robot = Robot()

# Get pointer to each wheel of our robot.
leftWheel = robot.getDevice('left wheel')
rightWheel = robot.getDevice('right wheel')
rightWheelSensor = robot.getPositionSensor('right wheel sensor')
rightWheelSensor.enable(16)

# Parâmetros do robô
diametro_roda = 0.195
distancia_entre_rodas = 0.33
lado_quadrado = 2

# Cálculo do ângulo para linha reta
angulo_linha_recta = 2 * lado_quadrado / diametro_roda

# Cálculo do ângulo para viragem (90 graus)
percurso_roda_viragem = (3.141592 * distancia_entre_rodas) / 4
angulo_viragem = percurso_roda_viragem / (diametro_roda / 2)

robot.step(16)

# Repeat the following 4 times (once for each side).
for i in range(0, 4):

    # Valor inicial da roda
    valor_inicial_roda_direita = rightWheelSensor.getValue()

    # Andar em frente
    leftWheel.setPosition(1000)
    rightWheel.setPosition(1000)

    # Malha fechada - linha reta
    valor_atual = rightWheelSensor.getValue()
    while valor_atual - valor_inicial_roda_direita < angulo_linha_recta:
        valor_atual = rightWheelSensor.getValue()
        robot.step(16)

    # Virar à direita
    leftWheel.setPosition(1000)
    rightWheel.setPosition(-1000)

    # Malha fechada - viragem
    valor_inicial_viragem = rightWheelSensor.getValue()
    while valor_inicial_viragem - rightWheelSensor.getValue() < angulo_viragem:
        robot.step(16)

# Stop the robot when path is completed
leftWheel.setVelocity(0)
rightWheel.setVelocity(0)